#!/usr/bin/env bash
# تنضيف صوت التعليق: شيل الضوضاء، قص الترددات الزيادة، وظبط مستوى الصوت.
#
# الاستخدام:
#   bash Audio/02_clean_voice.sh "تسجيل.mp4" Audio/output/voice_clean.wav
#
# المتطلبات: ffmpeg. نزّله من https://ffmpeg.org أو بـ sudo apt install ffmpeg
#
# الشرح: highpass بيشيل دوشة الهوا والترددات الواطية، lowpass بيشيل الصفير،
# afftdn بيقلل الضوضاء الثابتة، loudnorm بيظبط مستوى الصوت على -14 LUFS
# وده المستوى اللي يوتيوب والسوشيال بيعتبروه مناسب.

set -euo pipefail

IN="${1:-}"
OUT="${2:-Audio/output/voice_clean.wav}"

if [ -z "$IN" ]; then
  echo "الاستخدام: bash Audio/02_clean_voice.sh <ملف_الدخل> [ملف_الخرج]"
  exit 1
fi

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "ffmpeg مش متسطّب. نزّله من https://ffmpeg.org/download.html"
  exit 1
fi

mkdir -p "$(dirname "$OUT")"

ffmpeg -y -i "$IN" \
  -af "highpass=f=80,lowpass=f=12000,afftdn=nf=-25,loudnorm=I=-14:TP=-1.5:LRA=11" \
  -ar 48000 -ac 1 \
  "$OUT"

echo "خلص: $OUT"
echo "اسمع الملف قبل ما تكمل. لو الصوت بقى مكتوم، قلل التنضيف: شيل afftdn من الأمر."
