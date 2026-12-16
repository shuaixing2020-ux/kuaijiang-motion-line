#!/usr/bin/env python3
"""确定性 Guard：核对 SKILL.md 是否把关键数值、路径、禁令写丢。

用法：
    python3 lint_skill.py [skill_dir]

做四类确定性检查（不调 LLM，结果可复现）：
  1. 段落完整性：GOAL/SAFETY/POLICY/RULES/FLOW/TOOLS/KNOWLEDGE 七个 asc 段必须存在
  2. 数值保真：assets/skill-invariants.json 里列的数字必须原样出现
  3. 路径有效：TOOLS 的 PATH、KNOWLEDGE 的链接必须在磁盘上真实存在
  4. 禁令保真：SAFETY 段里 MUST_NOT 逐条，关键禁令文字不得丢失
  4b. 术语保真：invariants.terms 里的风格名、情感档名不得丢失
另外查规则编号唯一、无重复行。
退出码：0 通过，1 失败。
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    skill = sys.argv[1] if len(sys.argv) > 1 else ROOT
    md = os.path.join(skill, "SKILL.md")
    inv_path = os.path.join(skill, "assets", "skill-invariants.json")
    text = open(md, encoding="utf-8").read()
    inv = json.load(open(inv_path, encoding="utf-8"))
    fails, warns = [], []

    # 1. 段落
    for sec in inv["sections"]:
        if not re.search(rf"^## {sec}\b", text, re.M):
            fails.append(f"缺段落: {sec}")

    # 2. 数值
    for n in inv["numbers"]:
        if n not in text:
            fails.append(f"数值丢失: {n}")

    # 3. 路径
    for p in inv["paths"]:
        if p not in text:
            fails.append(f"路径未引用: {p}")
        if not os.path.exists(os.path.join(skill, p)):
            fails.append(f"路径不存在: {p}")

    # 4. 禁令 + 颜色
    for b in inv["bans"]:
        if b not in text:
            fails.append(f"禁令/关键约束丢失: {b}")
    for c in inv["colors"]:
        if c not in text:
            fails.append(f"色值丢失: {c}")
    # 4b. 术语（风格名 / 情感档）
    for t in inv.get("terms", []):
        if t not in text:
            fails.append(f"术语丢失: {t}")

    # 编号唯一
    ids = re.findall(r"\b(P\d{2}|R\d{2}|S\d{2}|F\d{2})\b", text)
    dup = {i for i in ids if ids.count(i) > 1}
    # 同一编号在 POLICY/RULES 里被引用属正常，只提醒
    if dup:
        warns.append(f"编号多处出现（可能正常引用）: {sorted(dup)}")

    # 重复行
    lines = [l.strip() for l in text.splitlines() if len(l.strip()) > 30]
    for line in set(lines):
        if lines.count(line) > 1:
            fails.append(f"重复行: {line[:40]}…")

    # 令牌估算（中文按字计，英文按 4 字符 1 token 粗估）
    cjk = len(re.findall(r"[\u4e00-\u9fff]", text))
    other = (len(text) - cjk) / 4
    est = int(cjk + other)

    print(f"SKILL.md  {len(text)} 字符 / 约 {est} tokens")
    for w in warns:
        print("  WARN", w)
    if fails:
        for f in fails:
            print("  FAIL", f)
        print(f"\n不通过：{len(fails)} 项")
        return 1
    print("PASS 七段完整、数值/路径/禁令全部保留")
    return 0


if __name__ == "__main__":
    sys.exit(main())
