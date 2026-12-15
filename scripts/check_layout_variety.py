#!/usr/bin/env python3
"""版式多样性自检：12 屏里不许一张脸用到底。

用法:
    python3 check_layout_variety.py 分镜表.md
    python3 check_layout_variety.py 分镜表.md --column 版式
    python3 check_layout_variety.py 分镜表.md --json

检查项（ERROR 让脚本以 1 退出，WARN 只提示）:
    1 版式种类：命中 L1–L5 至少 4 种
    2 连续同版：不得连续 3 屏同一个版式
    3 批注语义：若表里有「批注」列，每屏都要有 N01–N08，且一集至少覆盖 4 种
    4 主批注不重复：同一个 N 编号不得在 ≥4 屏当主角（WARN）
    5 板式命名：出现 L1–L5 以外的写法（如「大标题」「卡片」）WARN，提示统一编号

版式表见 references/annotated-style.md 第 3 节。
"""
import argparse
import json
import os
import re
import sys

LAYOUTS = {"L1": "居中判词", "L2": "数字出血", "L3": "证据台面", "L4": "账单对账", "L5": "竖排金句"}
NOTES = ["N01", "N02", "N03", "N04", "N05", "N06", "N07", "N08"]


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


def pick(tables, name):
    for head, rows in tables:
        for i, h in enumerate(head):
            if name in h:
                return head, rows, i
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--column", default="版式")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if not os.path.exists(args.path):
        print(f"找不到文件: {args.path}")
        return 1

    tables = parse_tables(args.path)
    if not tables:
        print("没有表格：分镜表需要「版式」列才能核对")
        return 1

    hit = pick(tables, args.column)
    if not hit:
        print(f"WARN 没有「{args.column}」列：升级到批注体的分镜表请加一列，值写 L1–L5；本表按未接入处理")
        print("PASS（未接入版式列，未检查）")
        return 0
    head, rows, li = hit

    seq, unknown = [], []
    for r in rows:
        if li >= len(r):
            continue
        v = r[li]
        m = re.search(r"L[1-5]", v)
        if m:
            seq.append(m.group(0))
        elif v:
            unknown.append(v[:12])

    errors, warns = [], []

    used = sorted(set(seq))
    if len(used) < 4:
        errors.append(f"只用了 {len(used)} 种版式（{ '、'.join(used) or '无' }），至少 4 种")

    run, prev = 1, None
    for x in seq:
        if x == prev:
            run += 1
            if run >= 3:
                errors.append(f"连续 {run} 屏都是 {x}（{LAYOUTS.get(x,'')}）")
                break
        else:
            run, prev = 1, x

    nhit = pick(tables, "批注")
    if nhit:
        nhead, nrows, ni = nhit
        notes = []
        for r in nrows:
            if ni < len(r):
                m = re.findall(r"N0[1-8]", r[ni])
                if m:
                    notes.append(m[0])
                elif r[ni]:
                    warns.append(f"批注格没有编号: 「{r[ni][:12]}」")
        if len(set(notes)) < 4:
            errors.append(f"批注语义只覆盖 {len(set(notes))} 种，至少 4 种")
        for n in NOTES:
            c = notes.count(n)
            if c >= 4:
                warns.append(f"{n} 当了 {c} 屏主角，换一个语义轮换")

    if unknown:
        warns.append(f"版式写法不统一（应写 L1–L5）: {unknown[:3]}")

    if args.json:
        print(json.dumps({"errors": errors, "warnings": warns, "seq": seq,
                          "used": used}, ensure_ascii=False, indent=2))
    else:
        print(f"版式序列 {' → '.join(seq)}")
        print(f"用到 {len(used)} 种: {'、'.join(f'{k} {LAYOUTS[k]}' for k in used)}")
        for w in warns:
            print("  WARN", w)
        for e in errors:
            print("  FAIL", e)
        print("PASS" if not errors else f"不通过：{len(errors)} 项")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())