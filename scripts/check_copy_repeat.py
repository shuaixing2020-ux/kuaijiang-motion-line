#!/usr/bin/env python3
"""文案重复自检：整集不许用同一套句式说三遍。

用法:
    python3 check_copy_repeat.py 文案表.md
    python3 check_copy_repeat.py 文案表.md --column 旁白
    python3 check_copy_repeat.py 文案表.md --json

检查项（ERROR 让脚本以 1 退出，WARN 只提示）:
    1 序号模板：第 N 刀 / 第 N 个 / 第 N 步 …… 全片最多 1 次
    2 口水词：砍一刀 / 封神 / 王炸 / 赋能 / 范式 …… 出现 ≥2 次 ERROR，1 次 WARN
    3 AI 句式：「不是 A，是 B」「不止这些」全片 ≤1 次
    4 四字连续重复：同一 4-gram 出现 ≥4 次 ERROR
    5 五字连续重复：同一 5-gram 出现 ≥3 次 ERROR
    6 每屏首句雷同：同一开头 2 字出现在 ≥4 屏 WARN

规则来自 references/copy-viral-playbook.md 第 5 节。只查中文，英文与数字不计入 n-gram。
"""
import argparse
import json
import os
import re
import sys

# 口水词：一次算浪费，两次算套路
CLICHE = [
    "砍一刀", "砍下一刀", "封神", "王炸", "吊打", "杀疯了", "遥遥领先",
    "直接起飞", "不讲武德", "猝不及防", "炸裂", "麻了", "逆天", "碾压",
    "赋能", "范式", "底座", "一文看懂", "划重点", "保姆级", "硬核",
]

# AI 句式：2026 年观众最快识别的模板，全片最多 1 次
AI_TPL = [
    re.compile(r"不是[^，。；！？]{1,14}[，,]\s*是"),
    re.compile(r"不止(这些|于此|这么)"),
]

ORDINAL_TPL = re.compile(r"第\s*[一二三四五六七八九十两0-9]+\s*(刀|个|点|步|招|条|把)")

COLUMN_HINTS = ("旁白", "口播", "屏幕文字", "屏幕", "文案", "narration", "text", "voice")


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_sep(parts):
    return bool(parts) and all(re.fullmatch(r":?-{1,}:?", p.replace(" ", "")) for p in parts)


def parse_tables(path):
    """返回 [(header, rows)]，按文档里出现的顺序。"""
    tables, cur = [], []
    for line in open(path, encoding="utf-8"):
        if line.strip().startswith("|"):
            parts = cells(line)
            if is_sep(parts):
                continue
            cur.append(parts)
        else:
            if cur:
                tables.append((cur[0], cur[1:]))
                cur = []
    if cur:
        tables.append((cur[0], cur[1:]))
    return tables


def pick_table(tables, column=None):
    """优先 --column 指定的表，其次找表头含旁白/屏幕文字提示列的表，最后取行数最多的表。"""
    if not tables:
        return None
    if column:
        for head, rows in tables:
            if column in head:
                return head, rows, head.index(column)
    for hint in COLUMN_HINTS:
        for head, rows in tables:
            for i, h in enumerate(head):
                if hint in h:
                    return head, rows, i
    head, rows = max(tables, key=lambda t: len(t[1]))
    return head, rows, None


def read_lines(path, column=None):
    """返回 (待查文案行, 全部文案行)。待查行优先取旁白列。"""
    tables = parse_tables(path)
    if not tables:
        lines = [l.strip() for l in open(path, encoding="utf-8") if l.strip()]
        return lines, lines

    picked = pick_table(tables, column)
    head, rows, idx = picked
    if idx is None:
        speech = [c for r in rows for c in r if c]
    else:
        speech = [r[idx] for r in rows if idx < len(r) and r[idx]]
    allcells = [c for _, rs in tables for r in rs for c in r if c]
    return speech, allcells


def cjk_runs(s):
    return re.findall(r"[\u4e00-\u9fff]+", s)


def ngram_counter(lines, n):
    counter = {}
    for line in lines:
        for run in cjk_runs(line):
            for i in range(len(run) - n + 1):
                g = run[i:i + n]
                counter[g] = counter.get(g, 0) + 1
    return counter


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--column", default=None, help="指定列名（默认自动找旁白/屏幕文字列）")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if not os.path.exists(args.path):
        print(f"找不到文件: {args.path}")
        return 1

    speech, allcells = read_lines(args.path, args.column)
    text = "\n".join(allcells)

    errors, warns = [], []

    hits = ORDINAL_TPL.findall(text)
    if len(hits) > 1:
        errors.append(f"序号模板用了 {len(hits)} 次（全片最多 1 次）: {ORDINAL_TPL.findall(text)}")

    for w in CLICHE:
        c = text.count(w)
        if c >= 2:
            errors.append(f"口水词「{w}」出现 {c} 次")
        elif c == 1:
            warns.append(f"口水词「{w}」出现 1 次，能换就换")

    ai_hits = [m.group(0) for pat in AI_TPL for m in pat.finditer(text)]
    if len(ai_hits) > 1:
        errors.append(f"AI 句式用了 {len(ai_hits)} 次（全片最多 1 次）: {ai_hits}")
    elif len(ai_hits) == 1:
        warns.append(f"AI 句式「{ai_hits[0]}」出现 1 次，判词可换「A 和 B 是两件事」写法")

    for g, c in sorted(ngram_counter(speech, 4).items(), key=lambda x: -x[1]):
        if c >= 4:
            errors.append(f"四字重复「{g}」出现 {c} 次")
    for g, c in sorted(ngram_counter(speech, 5).items(), key=lambda x: -x[1]):
        if c >= 3:
            errors.append(f"五字重复「{g}」出现 {c} 次")

    openers = {}
    for line in speech:
        run = re.sub(r"[^\u4e00-\u9fff]", "", line)
        if len(run) >= 4:
            openers[run[:2]] = openers.get(run[:2], 0) + 1
    for k, c in openers.items():
        if c >= 4:
            warns.append(f"开头两字「{k}」在 {c} 屏重复出现")

    if args.json:
        print(json.dumps({"errors": errors, "warnings": warns, "lines": len(speech)}, ensure_ascii=False, indent=2))
    else:
        print(f"文案行 {len(speech)} 行")
        for w in warns:
            print("  WARN", w)
        for e in errors:
            print("  FAIL", e)
        print("PASS" if not errors else f"不通过：{len(errors)} 项")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())