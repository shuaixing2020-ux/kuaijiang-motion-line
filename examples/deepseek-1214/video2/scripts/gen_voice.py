#!/usr/bin/env python3
"""Generate the 15 narration segments (E2 科普档) with edge-tts and record word boundaries."""
import asyncio
import json
import subprocess
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "audio" / "voice"
VOICE = "zh-CN-XiaoxiaoNeural"
RATE = "+3%"          # E2 科普档；S11/S15 梗段临时 +8%

LINES = {
    "s01": "763B 的参数，干活的只有 8B。",
    "s02": "今天下午的 1214，三个端一起换。",
    "s03": "40 层，20 读、20 写；384 个专家，每个 token 只点 6 个。",
    "s04": "所以越大越便宜：预填充 8B，解码 16B。",
    "s05": "上下文 100 万 token，缓存一个 token 只占 890 字节。",
    "s06": "长任务：Terminal Bench 4.1，61.1。",
    "s07": "电脑操作：OSWorld V2.1，83.3。",
    "s08": "五个数字，一张对照表，截图存走。",
    "s09": "训练名单上多了个名字：昇腾 950DT。",
    "s10": "以前国产卡跑推理，这次进训练，第一次写进官方说明。",
    "s11": "网友立刻改口：以前叫梁子，现在叫梁圣。",
    "s12": "别替他加戏：联合训练不等于对半分。",
    "s13": "给权限、挂上 Agent 框架，它自己开浏览器、投简历、改 PPT。",
    "s14": "调用名还是 deepseek-flash，价格没动。",
    "s15": "照这个势头，得叫梁武峰——文的那一横，改成一撇。",
}


RATES = {"s11": "+8%", "s15": "+8%"}


async def make(key, text):
    rate = RATES.get(key, RATE)
    communicate = edge_tts.Communicate(text, VOICE, rate=rate, boundary="WordBoundary")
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
    return key, {"text": text, "voice": VOICE, "rate": rate, "duration": round(duration, 3), "words": words}


async def main():
    OUT.mkdir(parents=True, exist_ok=True)
    results = await asyncio.gather(*(make(k, v) for k, v in LINES.items()))
    meta = dict(results)
    (OUT / "voice-meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    total = 0.0
    for key in sorted(meta):
        m = meta[key]
        print(f"{key} {m['duration']:.3f}s {m['rate']:>4}  {m['text']}")
        total += m['duration']
    print(f"speech total {total:.3f}s")


if __name__ == "__main__":
    asyncio.run(main())
