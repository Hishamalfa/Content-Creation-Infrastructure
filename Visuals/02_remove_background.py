#!/usr/bin/env python3
"""شيل خلفية صورة (أو كل الصور في مجلد) باستخدام rembg.

الاستخدام:
    python3 Visuals/02_remove_background.py "Visuals/output/product.jpg"
    python3 Visuals/02_remove_background.py "Visuals/output/" --outdir Visuals/output/nobg

المتطلبات:
    pip install rembg pillow

أول تشغيل بينزّل موديل صغير (u2net) تلقائياً. النتيجة بتطلع PNG بخلفية شفافة.
"""

import argparse
import os
import sys

EXTS = (".jpg", ".jpeg", ".png", ".webp")


def process(src: str, dst: str) -> None:
    from rembg import remove
    from PIL import Image

    with open(src, "rb") as f:
        data = f.read()
    out = remove(data)
    with open(dst, "wb") as f:
        f.write(out)


def main() -> int:
    p = argparse.ArgumentParser(description="شيل خلفية الصور")
    p.add_argument("input", help="ملف صورة أو مجلد")
    p.add_argument("--outdir", default="", help="مجلد الخرج (افتراضي: جانب الصورة الأصلية)")
    args = p.parse_args()

    try:
        import rembg  # noqa: F401
    except ImportError:
        print("محتاج: pip install rembg pillow", file=sys.stderr)
        return 1

    files = []
    if os.path.isdir(args.input):
        for name in sorted(os.listdir(args.input)):
            if name.lower().endswith(EXTS):
                files.append(os.path.join(args.input, name))
    elif os.path.isfile(args.input):
        files = [args.input]
    else:
        print("المسار مش موجود: " + args.input, file=sys.stderr)
        return 1

    if not files:
        print("مفيش صور في المسار ده", file=sys.stderr)
        return 1

    outdir = args.outdir or (args.input if os.path.isdir(args.input) else os.path.dirname(args.input) or ".")
    os.makedirs(outdir, exist_ok=True)

    for path in files:
        base = os.path.splitext(os.path.basename(path))[0]
        dst = os.path.join(outdir, base + "_nobg.png")
        print("بشيل خلفية: " + path)
        try:
            process(path, dst)
        except Exception as e:
            print("فشل على " + path + ": " + str(e), file=sys.stderr)
            continue
        print("  اتحفظ: " + dst)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
