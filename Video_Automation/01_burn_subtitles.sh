#!/usr/bin/env bash
# حرق ملف ترجمة .srt على الفيديو (الترجمة بتبقى جزء من الصورة).
#
# الاستخدام:
#   bash Video_Automation/01_burn_subtitles.sh "فيديو.mp4" "ترجمة.srt" output/final.mp4
#
# المتطلبات: ffmpeg مبني مع libass (النسخ الرسمية فيها libass).
#
# ملاحظات مهمة للعربي:
# - لازم خط عربي متسطّب على الجهاز أو ملف خط جنب الفيديو، والاسم في FontName لازم
#   يكون نفس اسم الخط بالظبط. لو الخط مش موجود، الترجمة بتطلع مربعات.
# - Alignment=2 يعني تحت في النص. MarginV هي المسافة من تحت.

set -euo pipefail

IN="${1:-}"
SRT="${2:-}"
OUT="${3:-output/subtitled.mp4}"
FONT="${SUB_FONT:-Cairo}"

if [ -z "$IN" ] || [ -z "$SRT" ]; then
  echo "الاستخدام: bash Video_Automation/01_burn_subtitles.sh <فيديو> <ملف_srt> [ملف_الخرج]"
  exit 1
fi

if [ ! -f "$IN" ] || [ ! -f "$SRT" ]; then
  echo "تأكد إن الفيديو والترجمة موجودين."
  exit 1
fi

mkdir -p "$(dirname "$OUT")"

# لو ملف الخط جنب السكريبت، بنستخدمه بدل الخط المتسطّب
if [ -n "${SUB_FONT_FILE:-}" ] && [ -f "$SUB_FONT_FILE" ]; then
  FONTS_DIR="fontsdir=$(dirname "$SUB_FONT_FILE"):"
else
  FONTS_DIR=""
fi

ffmpeg -y -i "$IN" \
  -vf "subtitles=${SRT}:${FONTS_DIR}force_style='FontName=${FONT},FontSize=22,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=60'" \
  -c:v libx264 -crf 20 -preset medium -c:a copy \
  "$OUT"

echo "خلص: $OUT"
