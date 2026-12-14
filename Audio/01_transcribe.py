#!/usr/bin/env python3
"""تفريغ صوت أو فيديو لملف ترجمة .srt وملف نص .txt.

الاستخدام:
    python3 Audio/01_transcribe.py "تسجيل.mp4" --language ar
    python3 Audio/01_transcribe.py "تسجيل.mp4" --model small --language ar

المتطلبات:
    pip install faster-whisper

أول تشغيل بينزّل الموديل من الإنترنت (حجمه على حسب --model). بعد كده بيشتغل بدون إنترنت.
موديل small مناسب للعربي على جهاز عادي. لو جهازك قوي استخدم medium.
"""

import argparse
import os
import sys


def srt_time(seconds: float) -> str:
    """تحويل الثواني لصيغة التوقيت في ملف الترجمة."""
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return "%02d:%02d:%02d,%03d" % (h, m, s, ms)


def main() -> int:
    p = argparse.ArgumentParser(description="تفريغ صوت/فيديو لترجمة")
    p.add_argument("input", help="ملف الصوت أو الفيديو")
    p.add_argument("--model", default="small", help="حجم الموديل: tiny, base, small, medium, large-v3")
    p.add_argument("--language", default="ar", help="لغة الكلام (ar للعربي)")
    p.add_argument("--outdir", default="Audio/output")
    args = p.parse_args()

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("محتاج تنزّل المكتبة الأول: pip install faster-whisper", file=sys.stderr)
        return 1

    if not os.path.exists(args.input):
        print("الملف مش موجود: " + args.input, file=sys.stderr)
        return 1

    os.makedirs(args.outdir, exist_ok=True)

    print("بجهز الموديل " + args.model + " (أول مرة بينزّل، استنى شوية)...")
    # device=cpu و compute_type=int8 بيشتغلوا على أي جهاز. لو عندك كارت شاشة Nvidia
    # غيّرهم لـ device="cuda" و compute_type="float16" وهيكون أسرع بكتير.
    model = WhisperModel(args.model, device="cpu", compute_type="int8")

    print("بفرّغ الصوت...")
    segments, info = model.transcribe(
        args.input, language=args.language, vad_filter=True, beam_size=5
    )

    base = os.path.splitext(os.path.basename(args.input))[0]
    srt_path = os.path.join(args.outdir, base + ".srt")
    txt_path = os.path.join(args.outdir, base + ".txt")

    lines = []
    texts = []
    for i, seg in enumerate(segments, start=1):
        text = seg.text.strip()
        lines.append("%d\n%s --> %s\n%s\n" % (i, srt_time(seg.start), srt_time(seg.end), text))
        texts.append(text)

    with open(srt_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write("\n".join(texts))

    print("الترجمة: " + srt_path)
    print("النص: " + txt_path)
    print("اللغة اللي اتفرّغت: " + str(info.language) + " (احتمال " + str(round(info.language_probability, 2)) + ")")
    print("راجع الترجمة قبل ما تحرقها على الفيديو، خصوصاً المصطلحات الإنجليزية.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
