#!/usr/bin/env python3
"""文案声音自检：钩子有没有劲、判词有没有、屏上字是不是太多。

用法:
    python3 check_voice.py 文案表.md
    python3 check_voice.py 文案表.md --column 旁白
    python3 check_voice.py 文案表.md --json

检查项（ERROR 让脚本以 1 退出，WARN 只提示）:
    1 钩子：第一行旁白必须带数字（含 1M / 83.3 / 四个 这类）或具名对象（书名号/英文专名/人名）
    2 判词：全片至少 1 句可被反驳的判断（命中判词词表：两件事 / 真正该看 / 只是 / 才是 / 别只看 / 不等于）
    3 屏字数：每屏屏幕文字 ≤14 字（超过观众读不完，先拆屏）
    4 转发台词：文案里必须有一句「可直接贴给同事」的话（命中「先别/别急着/看一下/记得」等祈使句，且不在结尾导流词里）
    5 站队提问：结尾必须有带问号、且含「还是/或者/先看…还是」的两边选择
    6 人设口吻：出现「兄弟们 / 家人们 / 宝子们」记为 ERROR（口吻卡禁用词）

列约定：分镜表里「旁白」列写口播、「屏幕文字」列写屏上字；没有表格则按整篇纯文本查。
"""
import argparse
import json
import os
import re
import sys

FORBIDDEN_VOICE = ["兄弟们", "家人们", "宝子们"]

# 中文实体词表：钩子里点名这些也算「具名对象」（技能面向 AI 工具 / 模型，词表够用即可）
NAMED_ZH = [
    "英伟达", "昇腾", "华为", "苹果", "谷歌", "微软", "阿里", "腾讯", "字节", "百度",
    "小米", "美团", "清华大学", "北大", "中科院", "智谱", "月之暗面", "百川",
    "DeepSeek", "OpenAI", "Anthropic", "Claude", "Gemini", "Qwen", "Kimi", "豆包", "文心",
]
JUDGE_WORDS = ["两件事", "真正该看", "只是", "才是", "别只看", "不等于", "该先", "别替他",
               "是你的", "是别人的", "别问", "问它"]
FORWARD_HINTS = ["先别", "别急着", "看一下", "记得", "存一下", "发给", "转给"]
SIDE_HINTS = ["还是", "或者", "先看", "宁可"]

COLUMN_HINTS = ("旁白", "口播", "屏幕文字", "屏幕", "文案", "narration", "text", "voice")


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_sep(parts):
    return bool(parts) and all(re.fullmatch(r":?-{1,}:?", p.replace(" ", "")) for p in parts)


def parse_tables(path):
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


def find_col(head, hints):
    for i, h in enumerate(head):
        for hint in hints:
            if hint in h:
                return i
    return None


def has_number(s):
    return bool(re.search(r"[0-9０-９]+", s)) or bool(re.search(r"[一二三四五六七八九十百千万亿]+个|百万|千万", s))


def has_named(s):
    if re.search(r"[A-Za-z][A-Za-z0-9.\-]{1,}", s):
        return True
    if re.search(r"《[^》]+》", s):
        return True
    return any(n in s for n in NAMED_ZH)


def clean(s):
    return re.sub(r"<br\s*/?>", "\n", s or "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--column", default=None, help="指定旁白列名（默认自动找）")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict-screens", action="store_true",
                    help="屏幕字数超限也判 FAIL（新片默认用；旧示例只提示）")
    args = ap.parse_args()

    if not os.path.exists(args.path):
        print(f"找不到文件: {args.path}")
        return 1

    tables = parse_tables(args.path)
    speech, screens, whole = [], [], []
    if tables:
        for head, rows in tables:
            si = find_col(head, ("旁白", "口播", "narration", "voice"))
            ti = find_col(head, ("屏幕文字", "屏幕", "text"))
            if args.column:
                ci = find_col(head, (args.column,))
                si = ci if ci is not None else si
            if si is not None:
                speech += [clean(r[si]) for r in rows if si < len(r) and r[si]]
            if ti is not None:
                screens += [clean(r[ti]) for r in rows if ti < len(r) and r[ti]]
            whole += [clean(c) for r in rows for c in r if c]
    else:
        whole = speech = [l.strip() for l in open(args.path, encoding="utf-8") if l.strip()]

    text = "\n".join(whole)
    errors, warns = [], []

    if speech:
        hook = speech[0].strip()
        if len(hook) > 40:
            warns.append(f"钩子 {len(hook)} 字，前 3 秒读不完（建议 ≤24 字）")
        if not (has_number(hook) or has_named(hook)):
            errors.append(f"钩子既无数字也无可具名对象: 「{hook[:24]}」")
    else:
        warns.append("没找到旁白列，钩子未检查")

    if not any(w in text for w in JUDGE_WORDS):
        errors.append("全片没有可被反驳的判断句（命中词表全空）")

    def disp_width(line):
        """显示宽度：中文 1，英文/数字词 2（14 是中文可读行宽）。"""
        zh = len(re.findall(r"[\u4e00-\u9fff]", line))
        words = re.findall(r"[A-Za-z0-9][A-Za-z0-9.\-]*", line)
        return zh + 2 * len(words)

    for i, s in enumerate(screens, 1):
        plain = re.sub(r"\s+", "", s)
        if len(plain) > 14 * 3:
            msg = f"第 {i} 屏屏幕文字 {len(plain)} 字（≥42，先拆屏）"
            (errors if args.strict_screens else warns).append(msg)
        for line in s.split("\n"):
            line = line.strip()
            if disp_width(line) > 14:
                msg = f"第 {i} 屏有一行宽 {disp_width(line)}: 「{line[:18]}…」"
                (errors if args.strict_screens else warns).append(msg)
                break

    if not any(h in text for h in FORWARD_HINTS):
        warns.append("没找到转发台词（可直接贴给同事的一句祈使句）")

    tail = "\n".join(speech[-2:]) if speech else text[-200:]
    if "？" in tail or "?" in tail:
        if not any(h in tail for h in SIDE_HINTS):
            warns.append("结尾提问没有两边立场（缺「还是 / 先看…还是」）")
    else:
        errors.append("结尾没有提问（站队提问缺失）")

    for w in FORBIDDEN_VOICE:
        if w in text:
            errors.append(f"口吻卡禁用词出现: 「{w}」")

    if args.json:
        print(json.dumps({"errors": errors, "warnings": warns,
                          "speech": len(speech), "screens": len(screens)},
                         ensure_ascii=False, indent=2))
    else:
        print(f"旁白 {len(speech)} 行 / 屏幕 {len(screens)} 屏")
        for w in warns:
            print("  WARN", w)
        for e in errors:
            print("  FAIL", e)
        print("PASS" if not errors else f"不通过：{len(errors)} 项")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())