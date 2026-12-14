#!/usr/bin/env python3
"""Original 120 BPM dark-tech score for the 72s DeepSeek 1214 film.

Pure numpy synthesis, 48 kHz stereo. No external samples.
"""
import json
from pathlib import Path
import math
import wave

import numpy as np

SR = 48000
DUR = json.loads((Path(__file__).resolve().parents[1] / "cues.json").read_text(encoding="utf-8"))["total"]
N = int(DUR * SR)
BEAT = 0.5
BPM = 120
rng = np.random.default_rng(20261214)
mix = np.zeros((N, 2), dtype=np.float32)

# chord tones
CHORDS = {
    "Am": [220.00, 261.63, 329.63, 440.00],
    "F":  [174.61, 220.00, 261.63, 349.23],
    "C":  [261.63, 329.63, 392.00, 523.25],
    "G":  [196.00, 246.94, 293.66, 392.00],
}
PROG = ["Am", "F", "C", "G"]
ROOTS = {"Am": 110.0, "F": 87.31, "C": 130.81, "G": 98.0}


def add(sig, t, gain=1.0, pan=0.0):
    """Add a mono signal to the stereo mix at t seconds (equal-power pan)."""
    if t >= DUR:
        return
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


def add_stereo(left, right, t, gain=1.0):
    if t >= DUR:
        return
    i = int(round(t * SR))
    n = min(len(left), N - i)
    if n <= 0:
        return
    mix[i:i + n, 0] += left[:n] * gain
    mix[i:i + n, 1] += right[:n] * gain


def fft_filter(x, lo=None, hi=None):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1.0 / SR)
    mask = np.ones_like(f)
    if lo is not None:
        mask *= f >= lo
    if hi is not None:
        mask *= f <= hi
    return np.fft.irfft(X * mask, len(x))


def kick(level=1.0):
    n = int(0.40 * SR)
    t = np.arange(n) / SR
    f = 46.0 + (155.0 - 46.0) * np.exp(-t / 0.032)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t / 0.15)
    click = rng.standard_normal(n) * np.exp(-t / 0.004) * 0.28
    return (body + click) * level


def snare(level=1.0):
    n = int(0.26 * SR)
    t = np.arange(n) / SR
    noise = fft_filter(rng.standard_normal(n), 1300, 5200)
    noise = noise / (np.max(np.abs(noise)) + 1e-6)
    body = np.sin(2 * np.pi * (190 * t + 40 * t * t)) * np.exp(-t / 0.055)
    return (noise * 0.52 + body * 0.38) * np.exp(-t / 0.10) * level


def hat(open_=False, level=1.0):
    dur = 0.11 if open_ else 0.045
    n = int(dur * SR)
    t = np.arange(n) / SR
    noise = fft_filter(rng.standard_normal(n), 6500, 14000)
    noise = noise / (np.max(np.abs(noise)) + 1e-6)
    return noise * np.exp(-t / (0.035 if open_ else 0.009)) * level


def bass_note(freq, dur, level=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k in range(1, 7):
        x += np.sin(2 * np.pi * freq * k * t + 0.12 * k) / (k ** 1.25)
    x += 0.8 * np.sin(2 * np.pi * freq * 0.5 * t)
    env = np.minimum(1.0, t / 0.007) * np.exp(-t / (dur * 0.72))
    # release
    env *= np.clip((dur - t) / 0.012, 0, 1)
    return x * env * level


def pluck(freq, dur, level=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * freq * t)
         + 0.35 * np.sin(2 * np.pi * freq * 2 * t)
         + 0.16 * np.sin(2 * np.pi * freq * 3 * t))
    env = np.minimum(1.0, t / 0.004) * np.exp(-t / (dur * 0.30))
    env *= np.clip((dur - t) / 0.008, 0, 1)
    return x * env * level


def pad(left_freq, right_freq, dur, level=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    outL = np.zeros(n)
    outR = np.zeros(n)
    for det, g in ((-0.0025, 0.55), (0.0, 1.0), (0.0031, 0.55)):
        for k, amp in ((1, 1.0), (2, 0.30), (3, 0.16), (4, 0.08)):
            outL += g * amp * np.sin(2 * np.pi * left_freq * (1 + det) * k * t + k * 0.7)
            outR += g * amp * np.sin(2 * np.pi * right_freq * (1 - det * 0.8) * k * t + k * 0.9)
    env = np.minimum(1.0, t / 0.55) * np.clip((dur - t) / 0.6, 0, 1)
    return outL * env * level, outR * env * level


def riser(start, end, level=1.0):
    dur = end - start
    n = int(dur * SR)
    t = np.arange(n) / SR / dur
    noise = rng.standard_normal(n)
    # moving band approximate: blend low and high noise
    low = fft_filter(noise, 150, 900)
    high = fft_filter(noise, 900, 6000)
    x = low * (1 - t) + high * t
    env = t ** 2.0
    # a rising sine on top
    f = 180 + 900 * t ** 1.6
    sine = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.16
    x = (x / (np.max(np.abs(x)) + 1e-6) + sine) * env
    return x * level


def add_delay(sig, t, gain=1.0, pan=0.0, delay=0.375, feedback=0.28):
    add(sig, t, gain, pan)
    for i in range(1, 5):
        g = gain * (feedback ** i)
        p = -pan if i % 2 else pan
        add(sig, t + delay * i, g, p)


def chord_at(t):
    idx = int(max(0, math.floor((t - 7.5) / 2.0)))
    return PROG[idx % len(PROG)]


# ---------- pads ----------
# intro drone
for name, start, dur, level in [
    ("Am", 0.0, 3.0, 0.32), ("Am", 3.0, 4.5, 0.30),
]:
    notes = CHORDS[name]
    L, R = pad(notes[0] / 2, notes[0] / 2 * 1.003, dur, level)
    add_stereo(L, R, start, 1.0)
# chord pads from drop onward
t = 7.5
while t < 71.5:
    name = chord_at(t)
    notes = CHORDS[name]
    for j, f in enumerate(notes[:3]):
        L, R = pad(f / 2, f / 2 * 1.004, 2.25, 0.20 if t >= 55 else 0.24)
        add_stereo(L, R, t - 0.05, 1.0)
    t += 2.0

# ---------- drums ----------
# intro soft kicks / ticking
for t in [0.0, 2.5, 4.5, 5.5, 6.5, 7.0]:
    add(kick(0.55), t, 0.70)
for t in np.arange(2.5, 7.5, 0.25):
    add(hat(False, 0.30), float(t), 0.35, pan=-0.35 if int(t * 4) % 2 else 0.35)
# snare roll into drop
for i, t in enumerate(np.arange(6.25, 7.5, 0.0625)):
    add(snare(0.45 + 0.55 * i / 20), float(t), 0.35 + 0.30 * i / 20)

# main drums / sections
def full_drums(start, end, snare_gain=0.55, hat_16=False):
    t = start
    while t < end - 0.01:
        add(kick(1.0), t, 0.88)
        t += BEAT
    t = start + 0.5
    while t < end - 0.01:
        if abs(t - round(t, 1)) < 1e-6:  # every 1s -> backbeat
            add(snare(1.0), t, snare_gain, pan=0.05)
        t += 1.0
    t = start
    while t < end - 0.01:
        add(hat(False, 0.42), t, 0.56, pan=0.25 if int(round(t * 8)) % 2 else -0.25)
        add(hat(False, 0.22), t + 0.25, 0.45, pan=-0.20 if int(round(t * 8)) % 2 else 0.20)
        if hat_16:
            add(hat(False, 0.20), t + 0.125, 0.30, pan=0.1)
            add(hat(False, 0.20), t + 0.375, 0.30, pan=-0.1)
        t += BEAT

full_drums(7.5, 35.0, snare_gain=0.60, hat_16=True)
# card section: sparse pulse
for t in np.arange(35.0, 43.5, 1.0):
    add(kick(0.75), float(t), 0.65)
    add(hat(True, 0.25), float(t) + 0.25, 0.35, pan=0.15)
    add(hat(False, 0.22), float(t) + 0.5, 0.30, pan=-0.15)
# build into S9
for i, t in enumerate(np.arange(42.5, 43.5, 0.0625)):
    add(snare(0.45 + 0.55 * i / 16), float(t), 0.34 + 0.30 * i / 16)
full_drums(43.5, 55.0, snare_gain=0.58, hat_16=True)
# quote section: half-time, intimate
for t in np.arange(55.0, 63.5, 1.0):
    add(kick(0.70), float(t), 0.60)
    add(hat(False, 0.22), float(t) + 0.25, 0.28, pan=0.15)
    add(hat(True, 0.22), float(t) + 0.5, 0.34, pan=-0.12)
for i, t in enumerate(np.arange(62.5, 63.5, 0.0625)):
    add(snare(0.40 + 0.60 * i / 16), float(t), 0.30 + 0.30 * i / 16)
full_drums(63.5, 71.0, snare_gain=0.60, hat_16=True)
# final hits
for t in [71.0]:
    add(kick(1.0), t, 0.9)
    add(snare(1.0), t, 0.3)

# ---------- bass ----------
pattern = [1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1]
def bass_section(start, end, gain=0.58, skip=False):
    step = 0.125
    t = start
    i = 0
    while t < end - 0.01:
        if not skip and pattern[i % 16]:
            name = chord_at(t)
            f = ROOTS[name]
            if i % 16 in (5, 13):
                f *= 1.5
            if i % 16 in (8,):
                f *= 2.0
            add(bass_note(f, 0.115, 1.0), t, gain * (1.15 if i % 16 in (0, 8) else 0.8))
        t += step
        i += 1

bass_section(7.5, 35.0, 0.58)
bass_section(35.0, 43.5, 0.34)
bass_section(43.5, 55.0, 0.56)
bass_section(55.0, 63.5, 0.34)
bass_section(63.5, 71.5, 0.58)

# ---------- arp ----------
arp_patterns = {
    "Am": [0, 1, 2, 3, 2, 1, 2, 3, 0, 1, 2, 1, 3, 2, 1, 0],
    "F":  [0, 2, 1, 3, 2, 1, 0, 2, 3, 1, 2, 0, 1, 3, 2, 1],
    "C":  [0, 1, 3, 2, 1, 2, 3, 0, 1, 3, 2, 1, 0, 2, 1, 3],
    "G":  [0, 2, 3, 1, 2, 0, 1, 3, 2, 1, 3, 0, 2, 1, 0, 3],
}
def arp_section(start, end, gain=0.28, skip=False):
    step = 0.125
    t = start
    i = 0
    while t < end - 0.01:
        if not skip:
            name = chord_at(t)
            notes = CHORDS[name]
            f = notes[arp_patterns[name][i % 16]] * 2
            sig = pluck(f, 0.18, 1.0)
            add_delay(sig, t, gain, pan=0.15 * (1 if i % 2 else -1), delay=0.375, feedback=0.22)
        t += step
        i += 1

arp_section(7.5, 35.0, 0.28)
arp_section(35.0, 43.5, 0.10)
arp_section(43.5, 55.0, 0.26)
arp_section(55.0, 63.5, 0.10)
arp_section(63.5, 71.5, 0.28)

# ---------- risers ----------
for st, en in [(6.1, 7.5), (42.4, 43.5), (62.3, 63.5)]:
    add(riser(st, en, 0.85), st, 0.45)

# ---------- final fade ----------
fade_in = int(1.3 * SR)
mix[:fade_in] *= np.linspace(0.0, 1.0, fade_in, dtype=np.float32)[:, None]
fade_start = int(70.0 * SR)
fade_n = N - fade_start
mix[fade_start:] *= np.linspace(1.0, 0.0, fade_n, dtype=np.float32)[:, None]

# gentle safety normalization: peak target -2.0 dBFS
peak = float(np.max(np.abs(mix)))
if peak > 0:
    mix *= (10 ** (-2.0 / 20)) / peak

out = Path(__file__).resolve().parents[1] / "assets" / "audio" / "bgm_raw.wav"
out.parent.mkdir(parents=True, exist_ok=True)
with wave.open(str(out), "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((np.clip(mix, -1, 1) * 32767).astype("<i2").tobytes())
print(f"wrote {out}  peak={peak:.3f}  dur={DUR}s")
