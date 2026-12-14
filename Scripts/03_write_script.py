#!/usr/bin/env python3
"""تحويل ملف ملاحظات لسكريبت فيديو مقسّم مشاهد، بموديل محلي (Ollama).

الاستخدام:
    python3 Scripts/03_write_script.py Scripts/output/notes.md --minutes 4 --out Scripts/output/script.md

المتطلبات: Ollama شغال وموديل منزّل (نفس متطلبات 01_generate_ideas.py).
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

OLLAMA = "http://127.0.0.1:11434"


def call_ollama(model: str, prompt: str) -> str:
    body = json.dumps({"model": model, "prompt": prompt, "stream": False}).encode("utf-8")
    req = urllib.request.Request(
        OLLAMA + "/api/generate", data=body, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=900) as resp:
        return json.loads(resp.read().decode("utf-8")).get("response", "")


def first_model() -> str:
    try:
        with urllib.request.urlopen(OLLAMA + "/api/tags", timeout=10) as resp:
            models = json.loads(resp.read().decode("utf-8")).get("models", [])
        return models[0]["name"] if models else ""
    except Exception:
        return ""


def main() -> int:
    p = argparse.ArgumentParser(description="كتابة سكريبت من ملاحظات")
    p.add_argument("notes", help="ملف الملاحظات")
    p.add_argument("--minutes", type=float, default=3, help="مدة الفيديو بالدقايق")
    p.add_argument("--audience", default="فنيين ومهندسين صيانة في مصانع", help="الجمهور")
    p.add_argument("--model", default="", help="اسم الموديل (افتراضي: أول موديل متاح)")
    p.add_argument("--out", default="Scripts/output/script.md")
    args = p.parse_args()

    model = args.model or first_model()
    if not model:
        print("مش لاقي Ollama شغال أو مفيش موديل منزّل. شغّل: ollama pull qwen2.5:7b", file=sys.stderr)
        return 1

    try:
        with open(args.notes, encoding="utf-8") as f:
            notes = f.read()
    except OSError as e:
        print("مش قادر أقرا الملاحظات: " + str(e), file=sys.stderr)
        return 1

    prompt = (
        "اكتب سكريبت فيديو بالعربي المصري.\n\n"
        "المدة: " + str(args.minutes) + " دقيقة\n"
        "الجمهور: " + args.audience + "\n\n"
        "الملاحظات اللي السكريبت يبني عليها:\n" + notes[:12000] + "\n\n"
        "الشكل: كل مشهد في بلوك فيه رقم المشهد، المدة بالثواني، الكلام زي ما هيتقال، "
        "وشكل الصورة. وآخر السكريبت قسم اسمه 'محتاج أتأكد من' فيه أي معلومة ناقصة.\n"
        "شروط: مفيش معلومة مش موجودة في الملاحظات، وجمل قصيرة."
    )

    try:
        text = call_ollama(model, prompt)
    except urllib.error.URLError as e:
        print("فشل الاتصال بـ Ollama: " + str(e), file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write("# سكريبت: " + os.path.basename(args.notes) + "\n\n" + text.strip() + "\n")

    print("اتحفظ في " + args.out)
    print("اقرأه بصوت عالي قبل التسجيل، وعدّل الجمل اللي مش طالعة طبيعية على لسانك.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
