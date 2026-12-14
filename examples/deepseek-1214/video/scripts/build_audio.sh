#!/usr/bin/env bash
# Rebuild the full 72s soundtrack from the scripts in this folder.
# Needs: python3, edge-tts (network), numpy, ffmpeg/ffprobe.
set -euo pipefail
cd "$(dirname "$0")/.."

python3 scripts/gen_voice.py

python3 ../../../scripts/normalize_lufs.py \
  assets/audio/voice/s01.wav assets/audio/voice/s02.wav assets/audio/voice/s03.wav \
  assets/audio/voice/s04.wav assets/audio/voice/s05.wav assets/audio/voice/s06.wav \
  assets/audio/voice/s07.wav assets/audio/voice/s08.wav assets/audio/voice/s09.wav \
  assets/audio/voice/s10.wav assets/audio/voice/s11.wav assets/audio/voice/s12.wav \
  --outdir assets/audio/voice_norm --target -16

python3 scripts/make_bgm.py
python3 ../../../scripts/build_audio_bed.py \
  --voice assets/audio/voice_norm/s01.wav@0.15 assets/audio/voice_norm/s02.wav@2.65 \
          assets/audio/voice_norm/s03.wav@4.65 assets/audio/voice_norm/s04.wav@7.65 \
          assets/audio/voice_norm/s05.wav@15.15 assets/audio/voice_norm/s06.wav@21.65 \
          assets/audio/voice_norm/s07.wav@28.15 assets/audio/voice_norm/s08.wav@35.15 \
          assets/audio/voice_norm/s09.wav@43.65 assets/audio/voice_norm/s10.wav@49.65 \
          assets/audio/voice_norm/s11.wav@55.15 assets/audio/voice_norm/s12.wav@63.65 \
  --bgm assets/audio/bgm_raw.wav --total 72 --outdir assets/audio/bed --bgm-lufs -24 --duck 7

python3 scripts/make_sfx.py
ffmpeg -hide_banner -v error -y \
  -i assets/audio/bed/preview_mix.wav -i assets/audio/sfx.wav \
  -filter_complex "[1:a]volume=-4dB[s];[0:a][s]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.891:attack=3:release=40:level=false,loudnorm=I=-16:TP=-1.5:LRA=7[out]" \
  -map "[out]" -ar 48000 -ac 2 -c:a pcm_s16le assets/audio/master.wav
echo "built assets/audio/master.wav"
