#!/usr/bin/env python3
"""批量把配音/音效归一到统一响度。

用法:
    python3 normalize_lufs.py 原声/*.wav --outdir 成片音轨 --target -16

做法: 逐文件测 integrated LUFS -> 按差值给增益 -> 只用限幅器兜峰值 -> 统一
48kHz / 双声道 / pcm_s16le。不做「峰值预夹」，否则安静的段会被压得更小。

依赖: ffmpeg / ffprobe
"""
import argparse
import json
import os
import re
import subprocess
import sys


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def integrated_lufs(path):
    r = run(["ffmpeg", "-hide_banner", "-i", path,
             "-af", "ebur128=framelog=quiet", "-f", "null", "-"])
    m = re.findall(r"I:\s+(-?[\d.]+)\s+LUFS", r.stderr)
    if not m:
        raise RuntimeError(f"measure failed: {path}")
    return float(m[-1])


def mean_peak(path):
    r = run(["ffmpeg", "-hide_banner", "-i", path, "-af", "volumedetect", "-f", "null", "-"])
    mean = re.search(r"mean_volume:\s+(-?[\d.]+) dB", r.stderr)
    peak = re.search(r"max_volume:\s+(-?[\d.]+) dB", r.stderr)
    return (float(mean.group(1)) if mean else None,
            float(peak.group(1)) if peak else None)


def normalize(src, dst, target, limit):
    before = integrated_lufs(src)
    gain = target - before
    af = (f"volume={gain:.2f}dB,"
          f"alimiter=limit={limit}:attack=3:release=40:level=false,"
          f"aresample=48000")
    r = run(["ffmpeg", "-hide_banner", "-v", "error", "-y", "-i", src,
             "-af", af, "-ac", "2", "-c:a", "pcm_s16le", dst])
    if r.returncode != 0:
        raise RuntimeError(f"encode failed: {src}\n{r.stderr}")
    after = integrated_lufs(dst)
    mean, peak = mean_peak(dst)
    return {"file": dst, "lufs_before": round(before, 2),
            "gain_db": round(gain, 2), "lufs_after": round(after, 2),
            "mean_db": mean, "peak_db": peak}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--target", type=float, default=-16.0)
    ap.add_argument("--limit", type=float, default=0.891,
                    help="limiter 线性阈值, 0.891 约等于 -1 dBFS")
    ap.add_argument("--info", default="info.json",
                    help="逐段结果写入 outdir 下的该文件名")
    args = ap.parse_args()

    if not os.path.isdir(args.outdir):
        os.makedirs(args.outdir, exist_ok=True)

    rows = []
    for src in args.inputs:
        dst = os.path.join(args.outdir, os.path.basename(src))
        row = normalize(src, dst, args.target, args.limit)
        rows.append(row)
        print(f"{os.path.basename(src)}: {row['lufs_before']} -> {row['lufs_after']} LUFS "
              f"(gain {row['gain_db']:+.2f} dB, mean {row['mean_db']} dB, peak {row['peak_db']} dB)")

    means = [r["mean_db"] for r in rows if r["mean_db"] is not None]
    if means:
        spread = max(means) - min(means)
        print(f"段间 mean RMS 差 {spread:.2f} dB"
              + ("  (>1.5 dB 建议复核语速/情绪是否一致)" if spread > 1.5 else ""))

    with open(os.path.join(args.outdir, args.info), "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
