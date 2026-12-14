#!/usr/bin/env python3
"""تجهيز صورة بثلاث مقاسات جاهزة للنشر: ريلز/ستوري، مربع، ويوتيوب.

الاستخدام:
    python3 Visuals/04_resize_for_platforms.py "Visuals/output/thumb.png"

المتطلبات:
    pip install pillow

الصورة بتتحط كاملة جوه المقاس (من غير قص) وباقي المساحة بتتملى بلون الخلفية،
عشان مفيش جزء من التصميم يتقص.
"""

import argparse
import os
import sys

SIZES = {
    "reels_1080x1920": (1080, 1920),
    "square_1080x1080": (1080, 1080),
    "youtube_1280x720": (1280, 720),
}


def main() -> int:
    p = argparse.ArgumentParser(description="مقاسات المنصات")
    p.add_argument("image")
    p.add_argument("--outdir", default="Visuals/output/resized")
    p.add_argument("--background", default="#FFFFFF", help="لون المساحة الفاضية")
    args = p.parse_args()

    try:
        from PIL import Image
    except ImportError:
        print("محتاج: pip install pillow", file=sys.stderr)
        return 1

    if not os.path.exists(args.image):
        print("الصورة مش موجودة: " + args.image, file=sys.stderr)
        return 1

    src = Image.open(args.image).convert("RGB")
    os.makedirs(args.outdir, exist_ok=True)
    base = os.path.splitext(os.path.basename(args.image))[0]

    for name, (w, h) in SIZES.items():
        scale = min(w / src.width, h / src.height)
        new_size = (max(1, int(src.width * scale)), max(1, int(src.height * scale)))
        resized = src.resize(new_size, Image.LANCZOS)
        canvas = Image.new("RGB", (w, h), args.background)
        canvas.paste(resized, ((w - new_size[0]) // 2, (h - new_size[1]) // 2))
        path = os.path.join(args.outdir, base + "_" + name + ".jpg")
        canvas.save(path, quality=92)
        print("اتحفظت: " + path)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
