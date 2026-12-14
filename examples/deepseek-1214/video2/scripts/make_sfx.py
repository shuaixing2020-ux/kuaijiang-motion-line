#!/usr/bin/env python3
"""Synthesize SFX for the 72s film: five impact booms, one stamp, one final sub."""
import json
import math
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
Cues = json.loads((ROOT / "cues.json").read_text(encoding="utf-8"))
SR = 48000
DUR = json.loads((Path(__file__).resolve().parents[1] / "cues.json").read_text(encoding="utf-8"))["total"]
N = int(DUR * SR)
rng = np.random.default_rng(1214)
mix = np.zeros((N, 2), dtype=np.float32)


def add(sig, t, gain=1.0, pan=0.0):
    i = int(round(t * SR))
    if i < 0:
        sig = sig[-i:]
        i = 0
    n = min(len(sig), N - i)
    if n <= 0:
        return
    x = sig[:n].astype(np.float32) * gain
    a = (pan + 1.0) * math.pi / 4.0
    mix[i:i + n, 0] += x * math.cos(a)
    mix[i:i + n, 1] += x * math.sin(a)


def boom(strength=1.0, shatter=0.0):
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    f = 38 + 95 * np.exp(-t / 0.06)
    ph = 2 * np.pi * np.cumsum(f) / SR
    sub = np.sin(ph) * np.exp(-t / 0.32) * 1.0
    mid = np.sin(2 * np.pi * 72 * t) * np.exp(-t / 0.09) * 0.25
    # noise thump
    noise = rng.standard_normal(n) * np.exp(-t / 0.045)
    X = np.fft.rfft(noise)
    fr = np.fft.rfftfreq(n, 1.0 / SR)
    X *= (fr > 120) & (fr < 2500)
    noise = np.fft.irfft(X, n)
    noise = noise / (np.max(np.abs(noise)) + 1e-6)
    x = (sub + mid + noise * 0.42) * strength
    if shatter > 0:
        sh = rng.standard_normal(n)
        X = np.fft.rfft(sh)
        X *= (fr > 2800) & (fr < 13000)
        sh = np.fft.irfft(X, n)
        sh = sh / (np.max(np.abs(sh)) + 1e-6)
        x += sh * np.exp(-t / 0.28) * shatter * 0.65
    return x


def tick(level=1.0):
    n = int(0.15 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 2100 * t) * np.exp(-t / 0.018) * 0.5
    x += rng.standard_normal(n) * np.exp(-t / 0.008) * 0.15
    return x * level


def stamp():
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    low = np.sin(2 * np.pi * (55 + 60 * np.exp(-t / 0.03)) * t) * np.exp(-t / 0.08)
    noise = rng.standard_normal(n) * np.exp(-t / 0.03)
    return low * 0.75 + noise * 0.25


def shimmer():
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in [880, 1320, 1760, 2640, 3520]:
        x += np.sin(2 * np.pi * f * t + f * 0.001) * (1.0 / (1 + f / 900))
    return x * np.exp(-t / 0.30) * 0.18


# hook impact
add(boom(0.62, 0.0), 0.0, 0.95)
# stamp at S3 "做出来了"
add(stamp(), 4.5, 0.55)
# big reveal at S4
add(boom(1.0, 0.65), 7.5, 1.0)
add(shimmer(), 7.5, 0.8, pan=0.15)
# number landings
add(boom(0.55, 0.0), 19.0, 0.85)
add(tick(0.7), 19.0, 0.5, pan=0.25)
add(boom(0.52, 0.0), 25.5, 0.85)
add(tick(0.65), 25.5, 0.45, pan=-0.25)
add(boom(0.72, 0.18), 32.5, 0.95)
add(tick(0.8), 32.5, 0.55, pan=0.2)
# final soft sub
add(boom(0.35, 0.0), 70.8, 0.85)

peak = float(np.max(np.abs(mix)))
if peak > 0:
    mix *= (10 ** (-1.5 / 20)) / peak
out = ROOT / "assets" / "audio" / "sfx.wav"
with wave.open(str(out), "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((np.clip(mix, -1, 1) * 32767).astype("<i2").tobytes())
print(f"wrote {out}  peak={peak:.3f}")
