#!/usr/bin/env python3
"""把旁白与 BGM 组装成可以进工程的音轨。

用法:
    python3 build_audio_bed.py \
      --voice vo1.wav@0.10 vo2.wav@4.62 vo3.wav@11.55 vo4.wav@26.99 \
              vo5.wav@40.13 vo6.wav@49.58 vo7.wav@59.02 \
      --bgm bgm_raw.wav --total 68 --outdir 成片音轨 \
      --bgm-gain -5.9 --duck 7

输出:
    <outdir>/voice_bed.wav   只有旁白（供别处复用/对稿）
    <outdir>/bgm_ducked.wav  只有 BGM、已按旁白闪避 —— 进工程当独立音轨
    <outdir>/preview_mix.wav 母带试混，导出前先量一遍整片响度

BGM 默认自动对齐到 --total（用 atempo 拉伸，幅度限于 0.85–1.15），
超过这个范围会警告并改为补齐/截断。
"""
import argparse
import os
import re
import subprocess
import sys


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "csv=p=0", path])
    return float(r.stdout.strip())


def lufs(path):
    r = run(["ffmpeg", "-hide_banner", "-i", path,
             "-af", "ebur128=framelog=quiet", "-f", "null", "-"])
    m = re.findall(r"I:\s+(-?[\d.]+)\s+LUFS", r.stderr)
    return float(m[-1]) if m else None


def parse_voice(items):
    out = []
    for it in items:
        if "@" not in it:
            raise SystemExit(f"--voice 需要 path@start 形式: {it}")
        path, start = it.rsplit("@", 1)
        if not os.path.isfile(path):
            raise SystemExit(f"找不到文件: {path}")
        out.append((path, float(start)))
    return sorted(out, key=lambda x: x[1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", nargs="+", required=True, help="path@start(秒)")
    ap.add_argument("--bgm", required=True)
    ap.add_argument("--total", type=float, required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--bgm-gain", type=float, default=-5.9,
                    help="BGM 相对原始电平的增益 dB")
    ap.add_argument("--bgm-lufs", type=float, default=None,
                    help="改用目标 LUFS 自动算增益，给了就忽略 --bgm-gain")
    ap.add_argument("--duck", type=float, default=7.0, help="闪避压缩比")
    ap.add_argument("--threshold", type=float, default=0.05)
    ap.add_argument("--attack", type=int, default=20)
    ap.add_argument("--release", type=int, default=380)
    ap.add_argument("--fade-in", type=float, default=1.6)
    ap.add_argument("--fade-out", type=float, default=3.5)
    ap.add_argument("--outro", type=float, default=2.0, help="片尾留白秒数")
    args = ap.parse_args()

    os.makedirs(args.outdir, exist_ok=True)
    voices = parse_voice(args.voice)
    total = args.total

    for path, start in voices:
        d = duration(path)
        if start + d > total + 0.01:
            print(f"警告: {os.path.basename(path)} 在 {start:.2f}s 起、长 {d:.2f}s，"
                  f"超出片长 {total}s", file=sys.stderr)

    # 1) 旁白床
    inputs, filters = [], []
    for i, (path, start) in enumerate(voices):
        inputs += ["-i", path]
        ms = int(round(start * 1000))
        filters.append(f"[{i}:a]adelay={ms}|{ms}[v{i}]")
    mix_in = "".join(f"[v{i}]" for i in range(len(voices)))
    filters.append(f"{mix_in}amix=inputs={len(voices)}:normalize=0:duration=longest,"
                   f"apad=whole_dur={total}[voice]")
    voice_bed = os.path.join(args.outdir, "voice_bed.wav")
    r = run(["ffmpeg", "-hide_banner", "-v", "error", "-y", *inputs,
             "-filter_complex", ";".join(filters), "-map", "[voice]",
             "-t", str(total), "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", voice_bed])
    if r.returncode != 0:
        raise SystemExit(r.stderr)

    # 2) BGM 对齐片长
    bgm_dur = duration(args.bgm)
    tempo = bgm_dur / total
    tempo_clause = ""
    if 0.85 <= tempo <= 1.15:
        tempo_clause = f"atempo={tempo:.5f},"
        pace = "atempo"
    else:
        pace = "trim/pad"
        print(f"注意: BGM {bgm_dur:.2f}s 与片长 {total}s 差距过大，改用截断/补齐", file=sys.stderr)

    gain = args.bgm_gain
    if args.bgm_lufs is not None:
        cur = lufs(args.bgm)
        gain = args.bgm_lufs - cur
        print(f"BGM 原始 {cur} LUFS -> 目标 {args.bgm_lufs} LUFS，增益 {gain:+.2f} dB")

    fade_out_start = max(0.0, total - args.fade_out)
    bg_chain = (f"[0:a]{tempo_clause}aresample=48000,"
                f"highpass=f=90,"
                f"equalizer=f=2200:t=q:w=0.8:g=-3,"
                f"volume={gain:.2f}dB,"
                f"apad,atrim=0:{total},"
                f"afade=t=in:st=0:d={args.fade_in},"
                f"afade=t=out:st={fade_out_start:.2f}:d={args.fade_out}[bg]")

    bgm_ducked = os.path.join(args.outdir, "bgm_ducked.wav")
    r = run(["ffmpeg", "-hide_banner", "-v", "error", "-y",
             "-i", args.bgm, "-i", voice_bed,
             "-filter_complex",
             f"{bg_chain};"
             f"[bg][1:a]sidechaincompress=threshold={args.threshold}:"
             f"ratio={args.duck}:attack={args.attack}:release={args.release},"
             f"alimiter=limit=0.7:attack=3:release=40:level=false[out]",
             "-map", "[out]", "-t", str(total), "-ar", "48000", "-ac", "2",
             "-c:a", "pcm_s16le", bgm_ducked])
    if r.returncode != 0:
        raise SystemExit(r.stderr)

    # 3) 母带试混
    preview = os.path.join(args.outdir, "preview_mix.wav")
    r = run(["ffmpeg", "-hide_banner", "-v", "error", "-y",
             "-i", voice_bed, "-i", bgm_ducked,
             "-filter_complex",
             "[0:a][1:a]amix=inputs=2:normalize=0:duration=longest,"
             "apad,alimiter=limit=0.891:attack=3:release=40:level=false[out]",
             "-map", "[out]", "-t", str(total), "-ar", "48000", "-ac", "2",
             "-c:a", "pcm_s16le", preview])
    if r.returncode != 0:
        raise SystemExit(r.stderr)

    for f in (voice_bed, bgm_ducked, preview):
        print(f"{os.path.basename(f)}: {duration(f):.2f}s  {lufs(f)} LUFS  ({pace})")
    print("下一步: 把 bgm_ducked.wav 作为独立音轨导入工程（与旁白轨并存），"
          "preview_mix.wav 只用来量整片响度，不要进工程。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
