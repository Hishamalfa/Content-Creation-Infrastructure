#!/usr/bin/env python3
"""كتابة نص عربي على صورة بشكل صحيح (حروف موصولة واتجاه من اليمين للشمال).

الاستخدام:
    python3 Visuals/03_arabic_text_on_image.py "صورة.png" \
        --text "صمام ضغط 12 بار" --out Visuals/output/thumb.png \
        --font "Tajawal-Bold.ttf" --size 64 --position bottom

المتطلبات:
    pip install pillow arabic-reshaper python-bidi

إزاي بيشتغل (وده اللي بيفرق):
- لو نسخة Pillow عندك فيها Raqm (بتيجي مع نسخ pip الحديثة)، النص بيتشكّل
  صح من الخط نفسه، وده أحسن حل وأي خط عربي حديث بيشتغل.
- لو مفيش Raqm، بنستخدم arabic-reshaper + python-bidi، ودي بتشتغل مع الخطوط
  اللي فيها أشكال الحروف الموصولة (زي Amiri). لو الخط مودرن ومفيهوش الأشكال دي،
  الحروف بتطلع مقطّعة، والسكريبت بيقولك كده في الآخر.

الخطوط: حدد مسار ملف .ttf. خطوط مجانية برخصة OFL على Google Fonts، زي Tajawal
و Cairo و Amiri. جرب الأول وابص على الصورة، لأن بعض ملفات الخطوط المتغيّرة
(variable fonts) بتطلع غلط في Pillow.
"""

import argparse
import os
import sys


def main() -> int:
    p = argparse.ArgumentParser(description="نص عربي على صورة")
    p.add_argument("image", help="مسار الصورة")
    p.add_argument("--text", required=True, help="النص العربي")
    p.add_argument("--out", default="Visuals/output/text_image.png")
    p.add_argument("--font", required=True, help="مسار ملف الخط العربي .ttf")
    p.add_argument("--size", type=int, default=56, help="حجم الخط")
    p.add_argument("--color", default="#FFFFFF", help="لون النص، مثال #FFFFFF")
    p.add_argument("--stroke", type=int, default=0, help="سمك الحدود حول النص (0 يعني بدون)")
    p.add_argument("--stroke-color", default="#000000")
    p.add_argument("--position", choices=["top", "center", "bottom"], default="bottom")
    p.add_argument("--margin", type=int, default=60, help="المسافة من الحرف")
    args = p.parse_args()

    try:
        from PIL import Image, ImageDraw, ImageFont, features
    except ImportError:
        print("محتاج: pip install pillow", file=sys.stderr)
        return 1

    if not os.path.exists(args.image):
        print("الصورة مش موجودة: " + args.image, file=sys.stderr)
        return 1
    if not os.path.exists(args.font):
        print("ملف الخط مش موجود: " + args.font, file=sys.stderr)
        print("نزّل خط عربي مجاني وحط مساره في --font", file=sys.stderr)
        return 1

    has_raqm = features.check("raqm")

    if has_raqm:
        text = args.text
        draw_kwargs = {"direction": "rtl", "language": "ar"}
        method = "Raqm (تشكيل من الخط)"
    else:
        try:
            import arabic_reshaper
            from bidi.algorithm import get_display
        except ImportError:
            print("نسخة Pillow عندك من غير Raqm، فمحتاج: pip install arabic-reshaper python-bidi", file=sys.stderr)
            return 1
        text = get_display(arabic_reshaper.reshape(args.text))
        draw_kwargs = {}
        method = "arabic-reshaper + python-bidi"

    image = Image.open(args.image).convert("RGBA")
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype(args.font, args.size)

    def width_of(s: str) -> float:
        try:
            return draw.textlength(s, font=font, **draw_kwargs)
        except TypeError:
            return draw.textlength(s, font=font)

    max_width = image.width - 2 * args.margin
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if width_of(trial) <= max_width or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)

    line_height = int(args.size * 1.35)
    total_height = line_height * len(lines)

    if args.position == "top":
        y = args.margin
    elif args.position == "center":
        y = (image.height - total_height) // 2
    else:
        y = image.height - args.margin - total_height

    for line in lines:
        x = (image.width - width_of(line)) // 2
        draw.text(
            (x, y),
            line,
            font=font,
            fill=args.color,
            stroke_width=args.stroke,
            stroke_fill=args.stroke_color,
            **draw_kwargs
        )
        y += line_height

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    image.convert("RGB").save(args.out)
    print("اتحفظت: " + args.out)
    print("طريقة رسم العربي: " + method)
    print("ابص على الصورة قبل ما تستخدمها. لو الحروف مقطّعة، جرّب خط تاني (Amiri مثلاً).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
