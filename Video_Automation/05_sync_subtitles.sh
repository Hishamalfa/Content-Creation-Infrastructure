#!/usr/bin/env bash
# مزامنة ملف ترجمة مع الصوت (لو الترجمة بتطلع قبل أو بعد الكلام).
#
# الاستخدام:
#   bash Video_Automation/05_sync_subtitles.sh "فيديو.mp4" "ترجمة.srt" output/synced.srt
#
# المتطلبات:
#   pip install ffsubsync

set -euo pipefail

VIDEO="${1:-}"
SRT="${2:-}"
OUT="${3:-output/synced.srt}"

if [ -z "$VIDEO" ] || [ -z "$SRT" ]; then
  echo "الاستخدام: bash Video_Automation/05_sync_subtitles.sh <فيديو> <ملف_srt> [الخرج]"
  exit 1
fi

if ! command -v ffsubsync >/dev/null 2>&1; then
  echo "ffsubsync مش متسطّب: pip install ffsubsync"
  exit 1
fi

mkdir -p "$(dirname "$OUT")"

ffsubsync "$VIDEO" -i "$SRT" -o "$OUT"
echo "خلص: $OUT"
