#!/usr/bin/env python3
"""فحص سريع: إيه اللي متسطّب على جهازك وإيه الناقص.

الاستخدام:
    python3 check_setup.py

مش بينزّل حاجة ومش بيعدّل حاجة. بيقولك بس حالة كل أداة وأمر التسطيب لو ناقصة.
"""

import importlib.util
import shutil
import subprocess
import sys
import urllib.request

OK = "موجود"
NO = "ناقص"

PY_PACKAGES = [
    ("faster_whisper", "تفريغ الصوت", "pip install faster-whisper"),
    ("moviepy", "المونتاج ببايثون", "pip install moviepy"),
    ("PIL", "معالجة الصور", "pip install pillow"),
    ("rembg", "شيل الخلفية", "pip install rembg"),
    ("arabic_reshaper", "وصل الحروف العربية", "pip install arabic-reshaper"),
    ("bidi", "اتجاه النص العربي", "pip install python-bidi"),
    ("diffusers", "توليد الصور", "pip install torch diffusers transformers accelerate"),
    ("trafilatura", "سحب نص من صفحات الويب", "pip install trafilatura"),
    ("pysubs2", "تعديل ملفات الترجمة", "pip install pysubs2"),
    ("argostranslate", "الترجمة بدون إنترنت", "pip install argostranslate"),
]


def has_command(name: str) -> bool:
    return shutil.which(name) is not None


def has_package(module: str) -> bool:
    return importlib.util.find_spec(module) is not None


def ollama_status() -> str:
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=3) as r:
            import json

            models = [m["name"] for m in json.loads(r.read().decode("utf-8")).get("models", [])]
        if models:
            return OK + " (موديلات: " + ", ".join(models[:5]) + ")"
        return "شغال بس مفيش موديل منزّل: ollama pull qwen2.5:7b"
    except Exception:
        return NO + " (نزّله من https://github.com/ollama/ollama)"


def main() -> int:
    print("بايثون: " + sys.version.split()[0])
    if sys.version_info < (3, 9):
        print("  تحذير: الأفضل بايثون 3.10 أو أحدث.")

    print("\nبرامج لازم تكون في PATH:")
    for name, hint in [
        ("ffmpeg", "نزّله من https://ffmpeg.org/download.html"),
        ("git", "نزّله من https://git-scm.com"),
        ("piper", "pip install piper-tts"),
        ("ffsubsync", "pip install ffsubsync"),
    ]:
        print("  " + name + ": " + (OK if has_command(name) else NO + " (" + hint + ")"))

    print("\nموديل محلي (Ollama):")
    print("  " + ollama_status())

    print("\nمكتبات بايثون:")
    for module, what, cmd in PY_PACKAGES:
        state = OK if has_package(module) else NO + " (" + cmd + ")"
        print("  " + module + " (" + what + "): " + state)

    print("\nملحوظة: مش لازم كل حاجة تكون موجودة. نزّل بس اللي هتستخدمه في الفيديو الحالي.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
