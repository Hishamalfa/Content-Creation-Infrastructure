#!/usr/bin/env bash
# تجميع صور متتالية مع ملف صوت في فيديو واحد.
#
# الاستخدام:
#   bash Video_Automation/02_images_to_video.sh "صور/" "تعليق.wav" output/video.mp4 4
#   (الرقم الأخير هو عدد الثواني لكل صورة، افتراضي 4)
#
# المتطلبات:
#   - ffmpeg
#   - الصور لازم تكون بأسماء مرقّمة: 001.png, 002.png, 003.png ... والترتيب هو ترتيب العرض
#
# الفيديو بيطلع 1080×1920 (ريلز). لو عايز يوتيوب غيّر المقاس في السطر اللي تحت.

set -euo pipefail

DIR="${1:-}"
AUDIO="${2:-}"
OUT="${3:-output/video.mp4}"
PER_IMAGE="${4:-4}"

if [ -z "$DIR" ] || [ -z "$AUDIO" ]; then
  echo "الاستخدام: bash Video_Automation/02_images_to_video.sh <مجلد_الصور> <ملف_الصوت> [الخرج] [ثواني_لكل_صورة]"
  exit 1
fi

if [ ! -d "$DIR" ]; then
  echo "المجلد مش موجود: $DIR"
  exit 1
fi

if [ ! -f "$AUDIO" ]; then
  echo "ملف الصوت مش موجود: $AUDIO"
  exit 1
fi

mkdir -p "$(dirname "$OUT")"

# معدل الصور = 1/عدد الثواني، يعني صورة كل كام ثانية
RATE=$(python3 -c "print(1/$PER_IMAGE)")

ffmpeg -y -framerate "$RATE" -i "$DIR/%03d.png" -i "$AUDIO" \
  -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=white,format=yuv420p" \
  -c:v libx264 -r 30 -preset medium -crf 20 \
  -c:a aac -b:a 192k \
  -shortest "$OUT"

echo "خلص: $OUT"
