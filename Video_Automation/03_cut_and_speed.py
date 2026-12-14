#!/usr/bin/env python3
"""قص أجزاء من فيديو وتغيير سرعتها، ثم تجميعها في ملف واحد (MoviePy).

الاستخدام:
    python3 Video_Automation/03_cut_and_speed.py "فيديو.mp4" --keep "0-5, 12-30" --speed 1.2
    python3 Video_Automation/03_cut_and_speed.py "فيديو.mp4" --keep "0-5" --speed 0.8 --out output/slow.mp4

المتطلبات:
    pip install moviepy

الأرقام في --keep بالثواني: "من-إلى". الأجزاء بتتجمع بنفس الترتيب اللي كتبتها بيه.
الصوت بيتقص مع الصورة.
"""

import argparse
import os
import sys


def parse_ranges(text: str):
    ranges = []
    for part in text.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" not in part:
            raise ValueError("الجزء لازم يكون بالشكل من-إلى، مثال 0-5")
        a, b = part.split("-", 1)
        start, end = float(a), float(b)
        if end <= start:
            raise ValueError("نهاية الجزء لازم تكون أكبر من بدايته: " + part)
        ranges.append((start, end))
    if not ranges:
        raise ValueError("مفيش أجزاء في --keep")
    return ranges


def main() -> int:
    p = argparse.ArgumentParser(description="قص وتسريع فيديو")
    p.add_argument("input")
    p.add_argument("--keep", required=True, help="الأجزاء المطلوبة، مثال: 0-5, 12-30")
    p.add_argument("--speed", type=float, default=1.0, help="1 عادي، 1.25 أسرع، 0.8 أبطأ")
    p.add_argument("--out", default="output/cut.mp4")
    args = p.parse_args()

    try:
        # MoviePy 2 بيستخدم subclipped، والنسخ القديمة بتستخدم subclip
        from moviepy import VideoFileClip, concatenate_videoclips  # type: ignore
        sub = lambda clip, a, b: clip.subclipped(a, b)  # noqa: E731
    except ImportError:
        try:
            from moviepy.editor import VideoFileClip, concatenate_videoclips  # type: ignore
            sub = lambda clip, a, b: clip.subclip(a, b)  # noqa: E731
        except ImportError:
            print("محتاج: pip install moviepy", file=sys.stderr)
            return 1

    if not os.path.exists(args.input):
        print("الفيديو مش موجود: " + args.input, file=sys.stderr)
        return 1
    if args.speed <= 0:
        print("--speed لازم يكون أكبر من صفر", file=sys.stderr)
        return 1

    try:
        ranges = parse_ranges(args.keep)
    except ValueError as e:
        print(str(e), file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)

    source = VideoFileClip(args.input)
    parts = []
    for start, end in ranges:
        if start >= source.duration:
            print("الجزء " + str(start) + "-" + str(end) + " أطول من الفيديو نفسه، هتخطاه", file=sys.stderr)
            continue
        end = min(end, source.duration)
        part = sub(source, start, end)
        if args.speed != 1.0:
            part = part.with_speed_scaled(args.speed) if hasattr(part, "with_speed_scaled") else part.fx(
                # النسخ القديمة من MoviePy بتستخدم speedx
                __import__("moviepy.video.fx.all", fromlist=["speedx"]).speedx, args.speed
            )
        parts.append(part)

    if not parts:
        print("مفيش أجزاء صالحة للقص", file=sys.stderr)
        return 1

    final = concatenate_videoclips(parts)
    final.write_videofile(args.out, codec="libx264", audio_codec="aac", preset="medium", threads=4)
    print("خلص: " + args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
