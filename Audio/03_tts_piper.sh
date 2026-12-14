#!/usr/bin/env bash
# تحويل نص مكتوب لكلام بصوت Piper (بدون إنترنت بعد تحميل الصوت مرة واحدة).
#
# الاستخدام:
#   bash Audio/03_tts_piper.sh "النص اللي عايز تنطقه" Audio/output/tts.wav
#
# المتطلبات:
#   1. piper مثبت: pip install piper-tts
#   2. ملف صوت منزّل، مثلاً ar_JO-kareem-medium.onnx
#      الأصوات الموجودة هنا: https://github.com/OHF-Voice/piper1-gpl
#
# ليه الصوت العربي لازم يتنزّل بنفسك: الملفات مش جوه المستودع عشان الحجم.

set -euo pipefail

TEXT="${1:-}"
OUT="${2:-Audio/output/tts.wav}"
VOICE="${PIPER_VOICE:-voices/ar_JO-kareem-medium.onnx}"

if [ -z "$TEXT" ]; then
  echo "الاستخدام: bash Audio/03_tts_piper.sh \"النص\" [ملف_الخرج]"
  exit 1
fi

if ! command -v piper >/dev/null 2>&1; then
  echo "piper مش متسطّب: pip install piper-tts"
  exit 1
fi

if [ ! -f "$VOICE" ]; then
  echo "ملف الصوت مش موجود: $VOICE"
  echo "نزّل ملف صوت عربي من صفحة المشروع وحطه في المسار ده،"
  echo "أو حدد مساره: PIPER_VOICE=/path/to/voice.onnx bash Audio/03_tts_piper.sh \"النص\""
  exit 1
fi

mkdir -p "$(dirname "$OUT")"

printf '%s' "$TEXT" | piper -m "$VOICE" -f "$OUT"

echo "خلص: $OUT"
