#!/usr/bin/env python3
"""توليد صورة من وصف نصي باستخدام مكتبة diffusers على جهازك.

الاستخدام:
    python3 Visuals/01_generate_image.py --model "stabilityai/sd-turbo" \
        --prompt "صمام ضغط معدني على خلفية بيضاء، إضاءة استوديو" \
        --out Visuals/output/image.png

المتطلبات:
    pip install torch diffusers transformers accelerate pillow

مهم: لازم تحدد --model، ومفيش موديل افتراضي عشان مفيش موديل "أحسن" لكل حالة.
الموديلات المجانية موجودة على https://huggingface.co/models?pipeline_tag=text-to-image
وأي موديل بياخد مساحة على القرص (من 2 لـ 7 جيجا) وبينزّل مرة واحدة.

نصيحة للعربي: موديلات الصور بتفهم الإنجليزي أحسن بكتير. اكتب الوصف بالإنجليزي،
والنص العربي اللي هيظهر على الصورة ضيفه بعدين بالقالب 03_arabic_text_on_image.py.
"""

import argparse
import os
import sys


def main() -> int:
    p = argparse.ArgumentParser(description="توليد صورة محلياً")
    p.add_argument("--model", required=True, help="اسم الموديل على Hugging Face أو مسار محلي")
    p.add_argument("--prompt", required=True, help="وصف الصورة (الإنجليزي أدق)")
    p.add_argument("--negative", default="", help="حاجات مش عايزها في الصورة")
    p.add_argument("--steps", type=int, default=4, help="عدد الخطوات (sd-turbo بيشتغل بـ 1-4)")
    p.add_argument("--size", default="512x512", help="المقاس، مثال 512x512 أو 768x768")
    p.add_argument("--seed", type=int, default=0, help="رقم التكرار، 0 يعني عشوائي")
    p.add_argument("--out", default="Visuals/output/image.png")
    args = p.parse_args()

    try:
        import torch
        from diffusers import AutoPipelineForText2Image
    except ImportError:
        print("ناقص مكتبات: pip install torch diffusers transformers accelerate pillow", file=sys.stderr)
        return 1

    try:
        w, h = [int(x) for x in args.size.lower().split("x")]
    except ValueError:
        print("المقاس لازم يكون بالشكل 512x512", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)

    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32
    print("بشغّل الموديل على " + device + " (أول مرة بينزّل الملفات)...")

    pipe = AutoPipelineForText2Image.from_pretrained(args.model, torch_dtype=dtype)
    pipe = pipe.to(device)

    generator = None
    if args.seed:
        generator = torch.Generator(device=device).manual_seed(args.seed)

    print("بولّد الصورة...")
    result = pipe(
        prompt=args.prompt,
        negative_prompt=args.negative or None,
        num_inference_steps=args.steps,
        width=w,
        height=h,
        generator=generator,
    )
    result.images[0].save(args.out)
    print("اتحفظت: " + args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
