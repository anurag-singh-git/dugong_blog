#!/usr/bin/env python3
"""Normalise four apostrophes to the house straight form. QA pass 2026-12-09.

The site writes 3,502 straight apostrophes inside words across 125 of its 126
rendered pages. Two dispatches wrote four of them as a right single quotation
mark, and each one travelled into that dispatch's md twin and into
llms-full.txt, the two renditions the site tells a model to read instead of the
page:

  how-to-catch-shopify-checkouts-with-no-shipping-rates-available (Nº 159)
      3 x `&rsquo;` in the page, and `&rsquo;` LITERALLY in the md twin and in
      llms-full.txt, so a plain-text reader is served `aren&rsquo;t`.
  how-to-generate-shopify-product-descriptions-with-ai
      1 x `&rsquo;` in the page, and the literal U+2019 glyph in the md twin
      and in llms-full.txt.

Same shape as the 2026-10-24 `&#9670;` written into a plain-text file and the
2026-11-25 `curly_double_quote` finding one glyph over. Idempotent.

Verified before applying, on a container copy of this tree: seo-check output
byte-identical before and after, and render-diff at 390 and 1280 reports 0
geometry rows moved on Nº 159 and 1 row 2px wider on the other page, with the
text channel differing only in the glyph itself.
"""
import sys, pathlib

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')

TARGETS = [
    'how-to-catch-shopify-checkouts-with-no-shipping-rates-available.html',
    'how-to-generate-shopify-product-descriptions-with-ai.html',
    'md/how-to-catch-shopify-checkouts-with-no-shipping-rates-available.md',
    'md/how-to-generate-shopify-product-descriptions-with-ai.md',
    'llms-full.txt',
]

total = 0
for rel in TARGETS:
    p = ROOT / rel
    if not p.exists():
        print(f"  MISSING {rel}"); continue
    t = p.read_text(encoding='utf-8')
    n = t.count('&rsquo;') + t.count('’')
    if not n:
        print(f"  clean   {rel}"); continue
    t = t.replace('&rsquo;', "'").replace('’', "'")
    p.write_text(t, encoding='utf-8')
    total += n
    print(f"  fixed {n:2d}  {rel}")
print(f"apostrophes normalised: {total}")
