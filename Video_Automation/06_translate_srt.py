#!/usr/bin/env python3
"""ترجمة ملف ترجمة .srt للعربي (أو لأي لغة) مع الحفاظ على التوقيت.

الاستخدام:
    python3 Video_Automation/06_translate_srt.py "ترجمة.srt" --to ar --out output/subs_ar.srt

المتطلبات:
    pip install pysubs2 argostranslate

أول مرة بيحمّل حزمة اللغة (مثلاً إنجليزي ← عربي) وده محتاج إنترنت مرة واحدة.
بعد كده الترجمة بتشتغل بدون إنترنت.

ملحوظة أمينة: الترجمة الآلية بتحتاج مراجعة بشرية. راجع المصطلحات التقنية قبل النشر.
"""

import argparse
import os
import sys


def ensure_package(from_code: str, to_code: str) -> None:
    import argostranslate.package
    import argostranslate.translate

    installed = argostranslate.translate.get_installed_languages()
    have = {lang.code for lang in installed}
    if from_code in have and to_code in have:
        return

    print("بحمّل حزمة اللغة " + from_code + " ← " + to_code + " (مرة واحدة بس)...")
    argostranslate.package.update_package_index()
    available = argostranslate.package.get_available_packages()
    match = next(
        (p for p in available if p.from_code == from_code and p.to_code == to_code), None
    )
    if match is None:
        raise RuntimeError("مفيش حزمة متاحة للاتجاه " + from_code + " ← " + to_code)
    argostranslate.package.install_from_path(match.download())


def main() -> int:
    p = argparse.ArgumentParser(description="ترجمة ملف ترجمة")
    p.add_argument("srt")
    p.add_argument("--from", dest="src", default="en", help="لغة المصدر")
    p.add_argument("--to", dest="dst", default="ar", help="لغة الهدف")
    p.add_argument("--out", default="output/translated.srt")
    args = p.parse_args()

    try:
        import pysubs2
        import argostranslate.translate  # noqa: F401
    except ImportError:
        print("محتاج: pip install pysubs2 argostranslate", file=sys.stderr)
        return 1

    if not os.path.exists(args.srt):
        print("الملف مش موجود: " + args.srt, file=sys.stderr)
        return 1

    try:
        ensure_package(args.src, args.dst)
    except Exception as e:
        print("مشكلة في حزمة اللغة: " + str(e), file=sys.stderr)
        return 1

    from argostranslate import translate as argos_translate

    subs = pysubs2.load(args.srt, encoding="utf-8")
    total = len(subs)
    print("بترجم " + str(total) + " سطر...")

    for i, line in enumerate(subs, start=1):
        text = line.text.strip()
        if text:
            line.text = argos_translate.translate(text, args.src, args.dst)
        if i % 50 == 0:
            print("  " + str(i) + "/" + str(total))

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    subs.save(args.out, encoding="utf-8")
    print("خلص: " + args.out)
    print("راجع الترجمة يدوياً، خصوصاً أسماء المنتجات والأرقام.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
