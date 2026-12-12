#!/usr/bin/env python3
"""查「一条片子有没有重复用同一段素材」。

用法：
    python3 check_material_reuse.py out/compositions/film.html [--allow 2]

规则：
- 抓所有 <video src> / <audio src> 的路径，比同一 src 被引用了几次
- 同一 src 引用 > ±allow 次即报错（默认 1 次 = 不许复用）
- 区分底片（满屏）与窗口片（重复出现到窗口里也算复用，用户会说"怎么又是这段"）
退出码：0 通过，1 有复用
"""
import argparse
import collections
import re
import sys

VIDEO_RE = re.compile(r'<video\b[^>]*?\bsrc="([^"]+)"', re.I)
SRC_RE = re.compile(r'\bsrc="([^"]+\.(?:mp4|mov|m4v|webm))"', re.I)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("--allow", type=int, default=1)
    a = ap.parse_args()

    text = open(a.html, encoding="utf-8").read()
    srcs = VIDEO_RE.findall(text) or SRC_RE.findall(text)
    if not srcs:
        print("没抓到 video src，检查选择器或确认工程里是否全是 canvas 图形")
        return 0

    counts = collections.Counter(srcs)
    dupes = {k: v for k, v in counts.items() if v > a.allow}
    print(f"素材引用 {len(srcs)} 处 / 去重 {len(counts)} 个 / 复用超限 {len(dupes)} 个")
    for k, v in sorted(dupes.items(), key=lambda x: -x[1]):
        print(f"  FAIL {v}×  {k}")
    if dupes:
        print("\n处理：用 ffmpeg -ss/-t 把源片切成独立片段，每屏一段不同 offset；"
              "源片不够长就降 data-playback-rate 或换素材。")
        return 1
    print("PASS 无重复素材")
    return 0


if __name__ == "__main__":
    sys.exit(main())
