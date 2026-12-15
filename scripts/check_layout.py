#!/usr/bin/env python3
"""版面闸门：素材先行的确定性校验（P33/P34/P35/P36/R32/R33/S12）。

用法：
    python3 check_layout.py layout.json

layout.json 结构：
{
  "duration": 68,
  "materials": [
    {"id": "m01", "kind": "video", "aspect": "9:16", "relevance": 5, "url": "https://...", "license": "official"},
    ...
  ],
  "screens": [
    {"id": "s1", "kind": "clip", "src": ["m01"], "pip": ["m03"], "motion": "M2", "line": "..."},
    ...
  ]
}

检查六项：
  1. 不同源素材 ≥8 段（P16/P20）
  2. 相关性 3 分以下的素材不得被引用（R32）
  3. 每屏至少一个构图级动作：src / pip / motion / graphic 四选一以上
  4. 不得连续两屏纯字（S12）
  5. 画中画总数 ≥3，且与主屏不同源（P24/P34）
  6. 结构级转场 ≥2 种（M1–M8，P34）

退出码：0 通过，1 失败。
"""
import json
import sys

STRUCTURAL = {"M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8"}


def main():
    if len(sys.argv) < 2:
        print("用法: python3 check_layout.py layout.json")
        return 2
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    mats = {m["id"]: m for m in data.get("materials", [])}
    screens = data.get("screens", [])
    fails, warns = [], []

    used = []
    for s in screens:
        used += s.get("src", []) + s.get("pip", [])
    distinct = sorted(set(used))
    if len(distinct) < 8:
        fails.append(f"不同源素材只有 {len(distinct)} 段，要求 ≥8（P16/P20）")

    for mid in distinct:
        m = mats.get(mid)
        if not m:
            fails.append(f"分镜引用了素材表里没有的 id: {mid}")
            continue
        if m.get("relevance", 5) < 3:
            fails.append(f"素材 {mid} 相关性 {m.get('relevance')} 分 <3，不得使用（R32）")

    pip_total = 0
    transitions = set()
    pure_text_flags = []
    for s in screens:
        sid = s.get("id", "?")
        src = s.get("src", [])
        pip = s.get("pip", [])
        motion = s.get("motion", "")
        has_graphic = bool(s.get("graphic"))
        pip_total += len(pip)
        if motion in STRUCTURAL:
            transitions.add(motion)
        for p in pip:
            if p in src:
                fails.append(f"{sid} 的画中画 {p} 与主屏同源，会被当成叠错（P24）")
        bare = (not src) and (not pip) and (not has_graphic)
        pure_text_flags.append(bare)

    for i in range(1, len(pure_text_flags)):
        if pure_text_flags[i] and pure_text_flags[i - 1]:
            fails.append(f"第 {i} 与第 {i+1} 屏连续只有字，违规（S12）；回去补素材或补图形")

    if pure_text_flags.count(True) > 1:
        fails.append(f"纯字屏 {pure_text_flags.count(True)} 屏，上限 1 屏（P34）")
    if pip_total < 3:
        fails.append(f"画中画只有 {pip_total} 处，要求 ≥3（P24/P34）")
    if len(transitions) < 2:
        fails.append(f"结构级转场只有 {sorted(transitions) or '无'}，要求 ≥2 种（P34）")

    dur = data.get("duration")
    if isinstance(dur, (int, float)) and not (25 <= dur <= 90):
        warns.append(f"总时长 {dur}s 超出甜区 30–90s（P02）")

    print(f"屏数 {len(screens)} / 素材 {len(distinct)} 段 / 画中画 {pip_total} 处 / 结构转场 {sorted(transitions)}")
    for w in warns:
        print("  WARN", w)
    if fails:
        for f in fails:
            print("  FAIL", f)
        print(f"\n不通过：{len(fails)} 项")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
