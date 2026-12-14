# Audio: الصوت والتفريغ

المجلد ده بيغطي تلات حاجات: تحويل الكلام لنص، تنضيف الصوت، وتحويل النص لكلام.

## الأدوات

| الأداة | بتعمل إيه | الرخصة | محلي ولا API | الرابط |
|---|---|---|---|---|
| Whisper | تفريغ صوت لنص بدقة عالية (موديل OpenAI مفتوح المصدر) | MIT | محلي | https://github.com/openai/whisper |
| whisper.cpp | نفس Whisper بلغة C++، بيشتغل على المعالج العادي بدون كارت شاشة | MIT | محلي | https://github.com/ggml-org/whisper.cpp |
| faster-whisper | نفس Whisper بس أسرع بكتير وذاكرة أقل (ده اللي القالب بيستخدمه) | MIT | محلي | https://github.com/SYSTRAN/faster-whisper |
| WhisperX | تفريغ بتوقيت لكل كلمة وتحديد المتكلمين | BSD-2-Clause | محلي | https://github.com/m-bain/whisperX |
| whisper-timestamped | توقيت دقيق للكلمات، مفيد للترجمة | AGPL-3.0 | محلي | https://github.com/linto-ai/whisper-timestamped |
| Vosk | تفريغ فوري بدون إنترنت، خفيف على الأجهزة الضعيفة | Apache-2.0 | محلي | https://github.com/alphacep/vosk-api |
| sherpa-onnx | تفريغ ونطق على ONNX، خفيف وسريع | Apache-2.0 | محلي | https://github.com/k2-fsa/sherpa-onnx |
| Piper | تحويل نص لكلام محلي وسريع، وفيه أصوات عربية | GPL-3.0 | محلي | https://github.com/OHF-Voice/piper1-gpl |
| eSpeak NG | نطق آلي بسيط جداً وخفيف، صوته روبوتي | GPL-3.0 | محلي | https://github.com/espeak-ng/espeak-ng |
| F5-TTS | نطق بجودة عالية مع تقليد صوت من تسجيل قصير | MIT | محلي | https://github.com/swivid/F5-TTS |
| RVC | تغيير الصوت لصوت تاني (تحويل صوت) | MIT | محلي | https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI |
| DeepFilterNet | تنضيف الصوت من ضوضاء الخلفية | MIT أو Apache-2.0 | محلي | https://github.com/Rikorose/DeepFilterNet |
| pydub | قص ودمج ومعالجة الصوت من بايثون | MIT | محلي | https://github.com/jiaaro/pydub |

## القوالب

- `01_transcribe.py`: يطلع ملف ترجمة `.srt` ونص `.txt` من أي صوت أو فيديو.
- `02_clean_voice.sh`: تنضيف الصوت من الضوضاء وظبط مستوى الصوت.
- `03_tts_piper.sh`: تحويل نص مكتوب لكلام بصوت Piper.
- `04_extract_audio.sh`: سحب الصوت من فيديو كملف wav جاهز للتفريغ.

## التشغيل

```bash
# التفريغ (بيحمّل موديل مرة واحدة أول تشغيل)
pip install faster-whisper
python3 Audio/01_transcribe.py "تسجيل.mp4" --language ar

# تنضيف الصوت
bash Audio/02_clean_voice.sh "تسجيل.mp4" Audio/output/voice_clean.wav

# كلام من نص
bash Audio/03_tts_piper.sh "نص التعليق" Audio/output/tts.wav
```

الملفات الكبيرة والموديلات بتتحفظ في `Audio/output/` وهو مستثنى من جيت هاب.
