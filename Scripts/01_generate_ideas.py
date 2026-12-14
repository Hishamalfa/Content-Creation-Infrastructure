#!/usr/bin/env python3
"""توليد أفكار فيديو من موديل محلي على جهازك (Ollama).

الاستخدام:
    python3 Scripts/01_generate_ideas.py "صمامات الضغط"
    python3 Scripts/01_generate_ideas.py "صمامات الضغط" --model qwen2.5:7b --count 10

المتطلبات:
    1. Ollama مثبت وشغال على جهازك (https://github.com/ollama/ollama).
    2. موديل منزّل: ollama pull qwen2.5:7b

ملحوظة: السكريبت بيتكلم مع Ollama على 127.0.0.1:11434، يعني مفيش إنترنت في وقت التشغيل.
"""

import argparse
import json
import sys
import urllib.error
import urllib.request

OLLAMA = "http://127.0.0.1:11434"


def call_ollama(model: str, prompt: str) -> str:
    """بيبعت السؤال للموديل ويرجع النص الكامل."""
    body = json.dumps({"model": model, "prompt": prompt, "stream": False}).encode("utf-8")
    req = urllib.request.Request(
        OLLAMA + "/api/generate",
        data=body,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=600) as resp:
        return json.loads(resp.read().decode("utf-8")).get("response", "")


def available_models() -> list:
    """قائمة الموديلات المنزّلة عندك."""
    try:
        with urllib.request.urlopen(OLLAMA + "/api/tags", timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return [m.get("name", "") for m in data.get("models", [])]
    except Exception:
        return []


def main() -> int:
    p = argparse.ArgumentParser(description="توليد أفكار فيديو بموديل محلي")
    p.add_argument("topic", help="موضوع الفيديو")
    p.add_argument("--model", default="qwen2.5:7b", help="اسم الموديل في Ollama")
    p.add_argument("--count", type=int, default=10, help="عدد الأفكار")
    args = p.parse_args()

    models = available_models()
    if not models:
        print("مش لاقي Ollama شغال على 127.0.0.1:11434.", file=sys.stderr)
        print("نزّله من https://github.com/ollama/ollama وشغّله، وبعدها:", file=sys.stderr)
        print("    ollama pull qwen2.5:7b", file=sys.stderr)
        return 1

    model = args.model
    if model not in models:
        # لو الموديل المطلوب مش موجود، بنستخدم أول موديل متاح ونقول للمستخدم
        print("الموديل " + model + " مش منزّل. هستخدم: " + models[0], file=sys.stderr)
        model = models[0]

    prompt = (
        "انت كاتب محتوى تقني بالعربي المصري، بتشرح للمهندسين والفنيين في المصانع.\n\n"
        "الموضوع: " + args.topic + "\n\n"
        "اعمل لي " + str(args.count) + " أفكار فيديو قصيرة (من دقيقة لـ 5 دقايق)، وكل فكرة فيها:\n"
        "- عنوان الفيديو\n- المشكلة اللي بيحلها\n- أول 3 ثواني (الجملة اللي تمسك المشاهد)\n"
        "- شكل الصورة المصغّرة\n\n"
        "شروط: مفيش أفكار عامة، كل فكرة عن موقف حصل أو سؤال بيتكرر. "
        "استخدم نفس مصطلحات الفني المصري. بلاش مبالغة أو وعود كبيرة."
    )

    try:
        text = call_ollama(model, prompt)
    except urllib.error.URLError as e:
        print("فشل الاتصال بـ Ollama: " + str(e), file=sys.stderr)
        return 1

    print(text.strip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
