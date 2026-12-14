# Video_Automation: المونتاج بالكود

المجلد ده للمونتاج من غير برامج مونتاج تقيلة: قص، تجميع، ترجمة، وتصدير بأوامر.

## الأدوات

| الأداة | بتعمل إيه | الرخصة | محلي ولا API | الرابط |
|---|---|---|---|---|
| FFmpeg | المحرك الأساسي: قص، دمج، ترجمة، ضغط، تحويل أي صيغة | LGPL-2.1+ | محلي | https://github.com/FFmpeg/FFmpeg |
| MoviePy | مكتبة بايثون للمونتاج فوق FFmpeg (القوالب بتستخدمها) | MIT | محلي | https://github.com/Zulko/moviepy |
| auto-editor | بيشيل السكتات الصامتة أوتوماتيك | Unlicense | محلي | https://github.com/WyattBlue/auto-editor |
| LosslessCut | برنامج قص سريع من غير إعادة ترميز (الملف مايخسرش جودة) | GPL-2.0 | محلي | https://github.com/mifi/lossless-cut |
| yt-dlp | تحميل فيديو أو صوت من الإنترنت للمراجع | Unlicense | محلي | https://github.com/yt-dlp/yt-dlp |
| ffsubsync | بيزامن ملف الترجمة مع الصوت | MIT | محلي | https://github.com/smacke/ffsubsync |
| pysubs2 | قراءة وتعديل ملفات الترجمة من بايثون | MIT | محلي | https://github.com/tkarabela/pysubs2 |
| SubtitleEdit | برنامج لتحرير الترجمة ومراجعتها | MIT | محلي | https://github.com/SubtitleEdit/subtitleedit |
| OBS Studio | تسجيل الشاشة والكاميرا | GPL-2.0 | محلي | https://github.com/obsproject/obs-studio |
| Argos Translate | ترجمة بدون إنترنت (القوالب بتستخدمها لترجمة الترجمة) | MIT | محلي | https://github.com/argosopentech/argos-translate |
| LibreTranslate | سيرفر ترجمة محلي بواجهة API بسيطة | AGPL-3.0 | محلي | https://github.com/LibreTranslate/LibreTranslate |

## القوالب

- `01_burn_subtitles.sh`: حرق ملف `.srt` على الفيديو بخط عربي واضح.
- `02_images_to_video.sh`: تجميع صور متتالية مع صوت تعليق في فيديو واحد.
- `03_cut_and_speed.py`: قص أجزاء معينة وتسريعها أو تبطيئها من بايثون.
- `04_export_for_youtube.sh`: تصدير نهائي بمواصفات مناسبة ليوتيوب.
- `05_sync_subtitles.sh`: مزامنة الترجمة مع الصوت.
- `06_translate_srt.py`: ترجمة ملف ترجمة لغة تانية مع الحفاظ على التوقيت.

## التشغيل

```bash
# حرق الترجمة
bash Video_Automation/01_burn_subtitles.sh "فيديو.mp4" "ترجمة.srt" output/final.mp4

# تجميع صور مع صوت
bash Video_Automation/02_images_to_video.sh "صور/" "تعليق.wav" output/video.mp4

# قص وسرعة
pip install moviepy
python3 Video_Automation/03_cut_and_speed.py "فيديو.mp4" --keep "0-5, 12-30" --speed 1.2

# تصدير نهائي
bash Video_Automation/04_export_for_youtube.sh "output/final.mp4" output/upload.mp4
```

الملفات الناتجة بتتحفظ في `output/` وهو مستثنى من جيت هاب.
