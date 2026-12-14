#!/usr/bin/env bash
# 重建 15 屏参数科普片的整条声轨（E2 科普档）。
# 依赖：.venv（edge-tts + numpy）、ffmpeg/ffprobe、仓库根的 scripts/normalize_lufs.py 与 build_audio_bed.py
set -euo pipefail
cd "$(dirname "$0")/.."

PY=.venv/bin/python
[ -x "$PY" ] || PY=python3

$PY scripts/gen_voice.py

VOICE_ARGS=$(python3 - <<'PY'
import json
from pathlib import Path
root = Path('.')
cues = json.loads(Path('cues.json').read_text(encoding='utf-8'))
args = []
for sc in cues['screens']:
    n = int(sc['id'][1:])
    f = f"assets/audio/voice_norm/s{n:02d}.wav"
    args.append(f"{f}@{sc['vo']}")
print(' '.join(args))
PY
)

$PY ../../../scripts/normalize_lufs.py \
  assets/audio/voice/s01.wav assets/audio/voice/s02.wav assets/audio/voice/s03.wav \
  assets/audio/voice/s04.wav assets/audio/voice/s05.wav assets/audio/voice/s06.wav \
  assets/audio/voice/s07.wav assets/audio/voice/s08.wav assets/audio/voice/s09.wav \
  assets/audio/voice/s10.wav assets/audio/voice/s11.wav assets/audio/voice/s12.wav \
  assets/audio/voice/s13.wav assets/audio/voice/s14.wav assets/audio/voice/s15.wav \
  --outdir assets/audio/voice_norm --target -16

$PY scripts/make_bgm.py
$PY ../../../scripts/build_audio_bed.py \
  --voice $VOICE_ARGS \
  --bgm assets/audio/bgm_raw.wav --total "$($PY -c "import json;print(json.load(open('cues.json'))['total'])")" \
  --outdir assets/audio/bed --bgm-lufs -28 --duck 4.5 --threshold 0.06 --attack 6 --release 260

$PY scripts/make_sfx.py
ffmpeg -hide_banner -v error -y \
  -i assets/audio/bed/preview_mix.wav -i assets/audio/sfx.wav \
  -filter_complex "[1:a]volume=-4dB[s];[0:a][s]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.891:attack=3:release=40:level=false,loudnorm=I=-16:TP=-1.5:LRA=7[out]" \
  -map "[out]" -ar 48000 -ac 2 -c:a pcm_s16le assets/audio/master.wav
echo "built assets/audio/master.wav"