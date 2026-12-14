#!/usr/bin/env bash
# سحب الصوت من فيديو كملف wav جاهز للتفريغ (16 كيلو، مونو).
#
# الاستخدام:
#   bash Audio/04_extract_audio.sh "فيديو.mp4" Audio/output/audio.wav
#
# 16 كيلو مونو هو اللي موديلات التفريغ محتاجاه، وبيخلي الملف أصغر وأسرع.

set -euo pipefail

IN="${1:-}"
OUT="${2:-Audio/output/audio.wav}"

if [ -z "$IN" ]; then
  echo "الاستخدام: bash Audio/04_extract_audio.sh <فيديو> [ملف_الخرج]"
  exit 1
fi

mkdir -p "$(dirname "$OUT")"

ffmpeg -y -i "$IN" -vn -ac 1 -ar 16000 "$OUT"
echo "خلص: $OUT"
