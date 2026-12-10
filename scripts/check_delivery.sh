#!/usr/bin/env bash
# 成片体检：黑场、响度、语音窗口、抽帧。
#
# 用法:
#   bash check_delivery.sh final.mp4 --duration 68 [--expect 1080x1920] [--at 1,20,45,67]
#
# 输出全部是靠 ffmpeg 量出来的硬数据，不含"看起来还行"。
set -u

FILE=""
DURATION=""
EXPECT=""
POINTS=""
BLACK_DUR="0.5"
SHOTDIR="${TMPDIR:-/tmp}/delivery-shots"

while [ $# -gt 0 ]; do
  case "$1" in
    --duration) DURATION="$2"; shift 2 ;;
    --expect)   EXPECT="$2"; shift 2 ;;
    --at)       POINTS="$2"; shift 2 ;;
    --shots)    SHOTDIR="$2"; shift 2 ;;
    --black-dur) BLACK_DUR="$2"; shift 2 ;;
    *)          FILE="$1"; shift ;;
  esac
done

if [ -z "$FILE" ] || [ ! -f "$FILE" ]; then
  echo "用法: bash check_delivery.sh <mp4> --duration <秒> [--expect 1080x1920] [--at 1,20,45,67]" >&2
  exit 2
fi
command -v ffmpeg >/dev/null || { echo "缺少 ffmpeg" >&2; exit 3; }
command -v ffprobe >/dev/null || { echo "缺少 ffprobe" >&2; exit 3; }

echo "== 文件 =="
ls -l "$FILE"
echo -n "sha256: "; shasum -a 256 "$FILE" 2>/dev/null | awk '{print $1}'

echo
echo "== 容器 / 流 =="
ffprobe -v error -show_entries format=duration,size,format_name \
  -show_entries stream=index,codec_name,codec_type,width,height,r_frame_rate,sample_rate,channels \
  -of default=nw=1 "$FILE"

if [ -n "$EXPECT" ]; then
  W="${EXPECT%x*}"; H="${EXPECT#*x}"
  got=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$FILE" | head -1)
  if [ "$got" = "$W,$H" ]; then echo "分辨率: OK ($got)"; else echo "分辨率: 不符 (期望 $W,$H 实得 $got)"; fi
fi

if [ -n "$DURATION" ]; then
  got=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$FILE")
  python3 - "$got" "$DURATION" <<'PY'
import sys
got, want = float(sys.argv[1]), float(sys.argv[2])
d = abs(got - want)
print(f"时长: 实际 {got:.3f}s / 期望 {want:.3f}s / 差 {d:.3f}s " + ("OK" if d <= 0.1 else "超出容差"))
PY
fi

echo
echo "== 暗场 (blackdetect d=$BLACK_DUR pix_th=0.10) =="
black=$(ffmpeg -hide_banner -i "$FILE" -vf "blackdetect=d=$BLACK_DUR:pix_th=0.10" -an -f null - 2>&1 \
        | grep -E "black_start" || true)
if [ -z "$black" ]; then
  echo "无暗场"
else
  echo "$black"
  mkdir -p "$SHOTDIR"
  echo "-- 逐条抽中帧判性质（淡入淡出 / 刻意的空镜 都不算缺陷；只有完全没有画面内容的才算）--"
  echo "$black" | grep -oE "black_start:[0-9.]+ black_end:[0-9.]+" | while read -r line; do
    s=$(echo "$line" | sed -n 's/black_start:\([0-9.]*\).*/\1/p')
    e=$(echo "$line" | sed -n 's/.*black_end:\([0-9.]*\).*/\1/p')
    m=$(python3 -c "print(round(($s+$e)/2,2))")
    ffmpeg -hide_banner -v error -ss "$m" -i "$FILE" -frames:v 1 -vf scale=270:-1 \
      "$SHOTDIR/dark_$m.jpg" -y && echo "  $m s -> $SHOTDIR/dark_$m.jpg"
  done
  echo "^^ 深色底风格（#05070f 一类）在淡入淡出时一定会被扫到，看中帧再决定改不改"
fi

echo
echo "== 响度 =="
ffmpeg -hide_banner -i "$FILE" -af ebur128=peak=true -f null - 2>&1 \
  | grep -E "^    I:|^    LRA:|^    Peak:" | tail -3

echo
echo "== 语音窗口 (silencedetect, 有 BGM 时阈值需调高) =="
ffmpeg -hide_banner -i "$FILE" -af "highpass=f=300,silencedetect=noise=-34dB:d=0.35" -f null - 2>&1 \
  | grep -E "silence_(start|end)" | tail -30

if [ -n "$POINTS" ]; then
  echo
  echo "== 抽帧 -> $SHOTDIR =="
  mkdir -p "$SHOTDIR"
  IFS=',' read -ra arr <<< "$POINTS"
  for t in "${arr[@]}"; do
    ffmpeg -hide_banner -v error -ss "$t" -i "$FILE" -frames:v 1 \
      -vf scale=360:-1 "$SHOTDIR/f$t.jpg" && echo "  $SHOTDIR/f$t.jpg"
  done
  python3 - "$SHOTDIR" "${arr[@]}" <<'PY'
import os, sys
try:
    from PIL import Image
except ImportError:
    sys.exit(0)
d, names = sys.argv[1], sys.argv[2:]
ims = [Image.open(os.path.join(d, f"f{n}.jpg")) for n in names]
w, h = ims[0].size
sheet = Image.new("RGB", (w * min(4, len(ims)), h * ((len(ims) + 3) // 4)), "black")
for i, im in enumerate(ims):
    sheet.paste(im, ((i % 4) * w, (i // 4) * h))
out = os.path.join(d, "sheet.jpg")
sheet.save(out, quality=88)
print("  联系表:", out)
PY
fi

echo
echo "== 逐窗电平（BGM 与旁白关系） =="
echo "在空隙窗（只有 BGM）与说话窗各测一次 mean_volume，空隙应约 -26 dB、说话时应比它低 6 dB 以上的人声掩盖"
