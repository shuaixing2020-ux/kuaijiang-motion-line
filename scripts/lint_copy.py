#!/usr/bin/env python3
"""文案自检：把视频号规则落成可执行的闸门。

用法:
    python3 lint_copy.py 文案表.md
    python3 lint_copy.py 文案表.md --json
    python3 lint_copy.py 口播稿.txt --duration 68 --aigc
    python3 lint_copy.py 文案表.md --column 旁白

检查项（ERROR 会让脚本以 1 退出，WARN 只提示）:
    红线词 / 客套开头 / 钩子长度 / 时长甜区 / 可存物有无与位置
    / 具名转发理由 / 评论钩子 / 系列锚 / AI 生成标注

文案表默认读取表头含「旁白 / 口播 / narration」的列；B/C 纯动效片没有旁白列时，
用 --column 屏幕文字 指定屏幕文字列。

规则来自 assets/copy-rules.json，可用 --rules 换一份。
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_RULES = os.path.join(HERE, "..", "assets", "copy-rules.json")


def load_rules(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def read_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def _cells(line):
    return [p.strip() for p in line.strip().strip("|").split("|")]


def _is_sep(cells):
    return bool(cells) and all(re.fullmatch(r":?-{1,}:?", c.replace(" ", "")) for c in cells)


def _table_blocks(raw):
    """按空行/非表格行切出连续表格块。"""
    blocks, cur = [], []
    for ln in raw.splitlines():
        if ln.count("|") >= 2:
            cur.append(ln)
        elif cur:
            blocks.append(cur)
            cur = []
    if cur:
        blocks.append(cur)
    return blocks


def _column_from_table(block, keywords):
    rows = [ln for ln in block if ln.strip()]
    if len(rows) < 2:
        return None
    header = _cells(rows[0])
    col = None
    for i, name in enumerate(header):
        lowered = name.lower()
        if any(k.lower() in lowered for k in keywords):
            col = i
            break
    if col is None:
        return None
    cells = []
    for row in rows[1:]:
        parts = _cells(row)
        if _is_sep(parts):
            continue
        if len(parts) > col and parts[col]:
            cells.append(parts[col])
    return "\n".join(cells) if cells else None


def narration_of(raw, column=None):
    """从 markdown 文案表里抽出目标列；抽不出就当普通文本。

    优先找表头含指定列名（默认「旁白 / 口播 / narration」）的表格；没有旁白列时，
    再找「屏幕文字」列（B/C 模式）。最后才回退到旧版「取最后一列」的启发式。
    """
    blocks = _table_blocks(raw)
    wanted = [column] if column else ["旁白", "口播", "narration"]
    for block in blocks:
        found = _column_from_table(block, wanted)
        if found:
            return found

    if column is None:
        for block in blocks:
            found = _column_from_table(
                block, ["屏幕文字", "屏幕文案", "屏幕", "台词", "字幕"]
            )
            if found:
                return found

    # 旧版启发式：只有一张表且没表头时，取最后一列
    rows = [ln for ln in raw.splitlines() if ln.count("|") >= 3]
    if len(rows) >= 3:
        cells = []
        for ln in rows:
            parts = _cells(ln)
            if _is_sep(parts):
                continue
            if len(parts) >= 3 and not set(parts[0]) <= set("-: "):
                cells.append(parts[-1])
        if cells:
            return "\n".join(c for c in cells if c)
    return raw


def sentences(text):
    out = [s.strip() for s in re.split(r"[。！？\n]+", text) if s.strip()]
    return out


def find_phrases(text, phrases):
    hits = []
    for p in phrases:
        for m in re.finditer(re.escape(p), text):
            hits.append((p, m.start()))
    return hits


def check(args):
    rules = load_rules(args.rules)
    raw = read_text(args.file)
    body = narration_of(raw, args.column)
    sents = sentences(body)
    chars = len(re.sub(r"\s", "", body))
    est = chars / 4.2
    if args.duration:
        est = args.duration

    findings = []

    def add(level, code, msg):
        findings.append({"level": level, "code": code, "msg": msg})

    # 1 红线词
    for phrase, pos in find_phrases(body, rules.get("redline_phrases", [])):
        add("ERROR", "redline", "命中红线词「%s」（第 %d 字附近）" % (phrase, pos))

    # 2 客套开头
    first = sents[0] if sents else ""
    hook = rules.get("hook", {})
    for bad in hook.get("ban_openers", []):
        if first.lower().startswith(bad.lower()):
            add("ERROR", "hook_opener", "第一句是客套「%s」，前 3 秒会被划走" % bad)
            break
    if len(first) > hook.get("max_chars", 24):
        add("WARN", "hook_len", "首句 %d 字，超过 %d 字，钩子会拖" % (len(first), hook["max_chars"]))
    if not first:
        add("ERROR", "hook_missing", "没读到第一句")

    # 3 时长与长片锚点
    lo, hi = rules["duration"]["sweet_spot_sec"]
    if est < lo:
        add("INFO", "duration", "估算 %.0fs，短于 %ds 甜区下沿" % (est, lo))
    if est > hi:
        need = max(1, int(est // 25))
        add("WARN", "duration_long", "估算 %.0fs，长片需 ≥%d 个可存物（每 20–30s 一个）" % (est, need))

    # 4 可存物
    sc = rules["required_elements"]["saveable_card"]
    forms = sc["forms"]
    hits = [(f, body.find(f)) for f in forms if body.find(f) >= 0]
    if not hits:
        add("WARN", "saveable_missing", "没找到可收藏卡片（清单/判据/对照表/三步法）——收藏权重最高")
    else:
        pos = min(p for _, p in hits) / max(1, len(body))
        r0, r1 = sc["position_ratio"]
        if not (r0 <= pos <= r1):
            add("INFO", "saveable_pos", "可存物出现在全片 %.0f%% 处，建议落在 %d%%–%d%%" % (pos * 100, r0 * 100, r1 * 100))

    # 5 转发理由
    sr = rules["required_elements"]["share_reason"]
    named = re.search(r"(转给|发给|分享给)[^。！？\n]{2,20}", body)
    if not named:
        add("WARN", "share_missing", "没有具名转发理由，转发权重吃亏")
    banned_cta = [b for b in sr.get("ban", []) if b in body]
    if banned_cta and not named:
        add("ERROR", "cta_banned", "只有无效 CTA（%s），没有「转给谁」" % "、".join(banned_cta))

    # 6 评论钩子（看末尾两行：字幕片常把一个提问拆成两屏）
    cp = rules["required_elements"]["comment_prompt"]
    lines = [ln.strip() for ln in re.split(r"[\n]+", body) if ln.strip()]
    tail = " ".join(lines[-2:]) if lines else ""
    has_q = ("？" in tail) or ("?" in tail)
    if not has_q or len(tail) < cp["min_chars"]:
        add("WARN", "comment_prompt", "结尾提问不足 %d 字或不带问号，逼不出 8 字以上观点" % cp["min_chars"])
    for b in cp.get("ban", []):
        # 只有当整行就是这句废话时才判负，避免「AI 来了」误伤「来了」
        if any(ln.strip("。！？,. ") == b for ln in lines):
            add("WARN", "comment_ban", "出现无效提问「%s」" % b)

    # 7 系列锚
    sa = rules["required_elements"]["series_anchor"]
    if not re.search(r"第\s*\d+\s*期|下一个|下一条|上期|系列", body) and sa.get("required"):
        add("WARN", "series_anchor", "没有系列编号/下一条预告，回头再看权重吃亏")

    # 8 AI 生成标注
    label = rules["aigc_label"]
    trigger = any(k in raw for k in label["required_when"]) or args.aigc
    if trigger and label["text"] not in raw:
        add("ERROR", "aigc_label", "含数字人/AI 画面但缺「%s」标注（前 5 秒必须有）" % label["text"])

    # 9 反模式
    for pat in rules.get("anti_patterns", []):
        key = pat.split("：")[-1].split("、")[0]
        if key and len(key) >= 3 and key in body:
            add("WARN", "anti_pattern", "疑似反模式：%s" % pat)

    return findings, {"chars": chars, "est_sec": round(est, 1), "sentences": len(sents)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--rules", default=DEFAULT_RULES)
    ap.add_argument("--duration", type=float, default=0, help="已知成片时长（秒），跳过字数估算")
    ap.add_argument("--aigc", action="store_true", help="强制要求 AI 生成标注")
    ap.add_argument("--column", default=None, help="文案表里要读取的列名（如 旁白 / 屏幕文字）")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    findings, meta = check(args)
    errors = [f for f in findings if f["level"] == "ERROR"]
    warns = [f for f in findings if f["level"] == "WARN"]

    if args.json:
        print(json.dumps({"meta": meta, "findings": findings}, ensure_ascii=False, indent=2))
    else:
        print("== 文案自检：%s ==" % os.path.basename(args.file))
        print("字数 %d · 估算 %.1fs · 句数 %d" % (meta["chars"], meta["est_sec"], meta["sentences"]))
        if not findings:
            print("✔ 全过（红线 0 / 警告 0）")
        for f in findings:
            mark = {"ERROR": "✘", "WARN": "!", "INFO": "·"}[f["level"]]
            print("%s [%s] %s" % (mark, f["code"], f["msg"]))
        print("—— 红线 %d 条，警告 %d 条" % (len(errors), len(warns)))

    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
