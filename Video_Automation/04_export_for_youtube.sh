#!/usr/bin/env bash
# تصدير نهائي بمواصفات مناسبة ليوتيوب (1080p، h264، صوت مستوي).
#
# الاستخدام:
#   bash Video_Automation/04_export_for_youtube.sh "output/final.mp4" output/upload.mp4
#
# المتطلبات: ffmpeg
#
# اللي بيحصل: توحيد المقاس لـ 1920×1080 من غير تشويه، ضبط مستوى الصوت،
# و-crf 18 يعني جودة عالية مع حجم معقول. -movflags +faststart بيخلي الفيديو
# يبدأ يتشغّل بسرعة على النت.

set -euo pipefail

IN="${1:-}"
OUT="${2:-output/upload.mp4}"

if [ -z "$IN" ]; then
  echo "الاستخدام: bash Video_Automation/04_export_for_youtube.sh <فيديو> [الخرج]"
  exit 1
fi

mkdir -p "$(dirname "$OUT")"

ffmpeg -y -i "$IN" \
  -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=black,format=yuv420p" \
  -af "loudnorm=I=-14:TP=-1.5:LRA=11" \
  -c:v libx264 -preset slow -crf 18 \
  -c:a aac -b:a 192k -ar 48000 \
  -movflags +faststart \
  "$OUT"

echo "خلص: $OUT"
