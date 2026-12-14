#!/usr/bin/env python3
"""Generate the 12 narration segments with edge-tts and record word boundaries."""
import asyncio
import json
import subprocess
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "audio" / "voice"
VOICE = "zh-CN-XiaoxiaoNeural"
RATE = "+10%"

LINES = {
    "s01": "它只会回你一段话？",
    "s02": "不止这些。",
    "s03": "它把这条视频，做出来了。",
    "s04": "DeepSeek-V4.1-Flash-1214。英伟达和昇腾950DT，联合训练。",
    "s05": "第一刀，终端长任务。Terminal Bench 4.1，61.1。",
    "s06": "第二刀，电脑长任务。OSWorld V2.1，83.3。",
    "s07": "第三刀，研究级长任务。清华65道私有题，65.7。",
    "s08": "五个数字，一张对照表。编码 Agent 用 Claude Code 测；数学是清华 65 道私有题。",
    "s09": "这句提示，加两张截图，换来这条72秒的成片。",
    "s10": "API 调用方式和价格不变，还是 deepseek-flash。",
    "s11": "模型比的不是谁写得快，是谁能把一件事干完。转给那个正在折腾 Agent 的同事。",
    "s12": "你更在意它会写代码，还是敢把电脑交给它？《AI 更新拆解》第 01 期。",
}


async def make(key, text):
    communicate = edge_tts.Communicate(text, VOICE, rate=RATE, boundary="WordBoundary")
    mp3 = OUT / f"{key}.mp3"
    wav = OUT / f"{key}.wav"
    words = []
    with open(mp3, "wb") as f:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                words.append({
                    "text": chunk["text"],
                    "offset": round(chunk["offset"] / 10_000_000, 3),
                    "duration": round(chunk["duration"] / 10_000_000, 3),
                })
    subprocess.run([
        "ffmpeg", "-hide_banner", "-v", "error", "-y", "-i", str(mp3),
        "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(wav),
    ], check=True)
    duration = float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "csv=p=0", str(wav),
    ], text=True).strip())
    return key, {"text": text, "voice": VOICE, "rate": RATE, "duration": round(duration, 3), "words": words}


async def main():
    OUT.mkdir(parents=True, exist_ok=True)
    results = await asyncio.gather(*(make(k, v) for k, v in LINES.items()))
    meta = dict(results)
    (OUT / "voice-meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    for key in sorted(meta):
        m = meta[key]
        print(f"{key} {m['duration']:.3f}s  {m['text']}")
        nums = [w for w in m["words"] if any(ch.isdigit() for ch in w["text"])]
        if nums:
            print("   numbers:", ", ".join(f"{w['text']}@{w['offset']}s" for w in nums))


if __name__ == "__main__":
    asyncio.run(main())
