#!/usr/bin/env python3
"""从 cues.json + 旁白实测时长重排时间轴（吸附 0.5s 拍点），并回写 cues.json。

约束：120BPM → 每拍 0.5s；每屏起点必须落在拍点上，且与上一屏不重叠。
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
cues = json.loads((ROOT / "cues.json").read_text(encoding="utf-8"))
meta = json.loads((ROOT / "assets/audio/voice/voice-meta.json").read_text(encoding="utf-8"))

BEAT = 0.5
GAP = 0.22      # 句间停顿
TAIL = 0.34     # 每屏收尾余量
VO_LEAD = 0.12  # 旁白相对屏起点滞后


def snap(x: float) -> float:
    return round(round(x / BEAT) * BEAT, 3)


screens = cues["screens"]
for i, sc in enumerate(screens):
    key = f"v{sc['id'][1:]}"
    d = meta[key]["duration"] if key in meta else meta[f"s{sc['id'][1:]:>02}"]["duration"]
    if i == 0:
        start = 0.0
    else:
        prev = screens[i - 1]
        earliest = prev["t"] + prev["dur"]
        start = max(snap(prev["t"] + prev["dur"] + GAP), snap(earliest))
    sc["t"] = round(start, 3)
    sc["dur"] = round(d + TAIL, 3)
    sc["vo"] = round(start + VO_LEAD, 3)

# 相邻屏严格拼接：dur 直接取到下一屏起点
for i, sc in enumerate(screens[:-1]):
    sc["dur"] = round(screens[i + 1]["t"] - sc["t"], 3)

last = screens[-1]
total = round(snap(last["t"] + last["dur"] + 0.2) + 0.5, 3)
cues["total"] = total

# 特效对齐到拍点与所在屏
for ev in cues.get("explosions", []):
    for sc in screens:
        if ev.get("screen") == sc["id"]:
            ev["t"] = sc["t"]

cues["bgm_drop"] = screens[3]["t"] if len(screens) > 3 else 0.0
for fl in cues.get("flashes", []):
    if isinstance(fl, dict) and fl.get("screen"):
        for sc in screens:
            if fl["screen"] == sc["id"]:
                fl["t"] = sc["t"]

(ROOT / "cues.json").write_text(json.dumps(cues, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"total {total}s / {len(screens)} screens")
for sc in screens:
    print(f"  {sc['id']:>3} t={sc['t']:>6} dur={sc['dur']:>5} vo={sc['vo']:>6}")