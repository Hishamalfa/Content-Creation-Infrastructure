#!/usr/bin/env python3
"""سحب نص صفحة ويب وحفظه كملف ملاحظات ماركداون.

الاستخدام:
    python3 Scripts/02_research_notes.py "https://example.com/article" --out Scripts/output/notes.md

المتطلبات (اختياري بس بيحسّن النتيجة):
    pip install trafilatura

لو trafilatura مش متسطّب، السكريبت بيمسك النص بطريقة أبسط (شيل وسوم HTML)،
والنتيجة بتكون أقل نظافة لأن القوائم والإعلانات بتكون لسه موجودة.
"""

import argparse
import datetime
import sys
import urllib.request
from html.parser import HTMLParser

UA = {"User-Agent": "Mozilla/5.0 (compatible; content-notes/1.0)"}


class _Stripper(HTMLParser):
    """بديل بسيط: بيجمع النص الظاهر ويشيل السكريبت والستايل."""

    def __init__(self) -> None:
        super().__init__()
        self.parts = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript"):
            self.skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript") and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip and data.strip():
            self.parts.append(data.strip())


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8", "replace")


def main() -> int:
    p = argparse.ArgumentParser(description="ملاحظات بحث من صفحة ويب")
    p.add_argument("url")
    p.add_argument("--out", default="Scripts/output/notes.md")
    args = p.parse_args()

    try:
        html = fetch(args.url)
    except Exception as e:
        print("مش قادر أفتح الرابط: " + str(e), file=sys.stderr)
        return 1

    text = None
    try:
        import trafilatura  # type: ignore

        text = trafilatura.extract(html, include_comments=False, include_tables=True)
        method = "trafilatura"
    except ImportError:
        method = "طريقة بسيطة (من غير trafilatura)"

    if not text:
        s = _Stripper()
        s.feed(html)
        text = "\n".join(s.parts)

    today = datetime.date.today().isoformat()
    note = (
        "# ملاحظات: " + args.url + "\n\n"
        "- المصدر: " + args.url + "\n"
        "- تاريخ السحب: " + today + "\n"
        "- طريقة السحب: " + method + "\n\n"
        "## النص\n\n" + text.strip() + "\n\n"
        "## ملاحظاتي\n\n"  # المكان اللي تكتب فيه انت
    )

    import os

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(note)

    print("اتحفظ في " + args.out + " (" + str(len(text)) + " حرف)")
    if method != "trafilatura":
        print("نصيحة: pip install trafilatura عشان النص يطلع أنضف.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
