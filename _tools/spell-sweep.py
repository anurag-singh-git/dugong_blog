#!/usr/bin/env python3
"""Read every md rendition against a dictionary, and report only words that are
new since the last sweep.

Why this is not in seo-check.py: it needs a dictionary, and the device shell
where the daily pipeline runs has none. Like render-diff.js, it runs in the
cloud container.

    pip3 install --user pyspellchecker        # or --break-system-packages
    python3 _tools/spell-sweep.py <md-dir> [accepted-list]

The -I this line carried until 2026-12-17 isolates user site-packages and made
the import fail against exactly the install the line above performs, so the
documented invocation did not work and two runs skipped the sweep rather than
debug it. The install does not survive the device VM's session either: every
run reinstalls it, which takes about four seconds.

The accepted list is the vocabulary this site is written in, one word per line.
It is not an ignore list to grow by reflex: every word in it was read once and
classified, and the five classes are trade vocabulary (metafield, chargeback,
stockout, metaobject), Shopify API identifiers, proper nouns the tokenizer
splits at a digit or a space (Cin7 -> cin, Des Moines -> des + moines),
deliberate examples of a customer's own typo inside a quotation (Jhonn,
hotnail.com, asdfgh, gmial, "I dont understand why"), and ordinary English the
dictionary itself does not carry (metadata, deduplication). Before adding a word,
decide which of the four it is; if it is none of them it is a defect.

2026-12-14, the first run: 333,975 word tokens over 114 renditions, 391 unknown
words, 389 accepted and 2 defects, both on
how-to-catch-shopify-checkouts-with-no-shipping-rates-available and both in
three renditions each - "interpretted" and "jewellery". Both are now in
seo-check.py's HOUSE_SPELLING, so the device catches a regression of those two
without a dictionary.
"""
import re, sys, pathlib, collections
from spellchecker import SpellChecker

md_dir = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'md')
acc_path = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
accepted = set()
if acc_path and acc_path.exists():
    accepted = {w.strip().lower() for w in acc_path.read_text().split() if w.strip()}

sp = SpellChecker()


def strip(t):
    t = re.sub(r'```.*?```', ' ', t, flags=re.S)
    t = re.sub(r'`[^`]*`', ' ', t)
    t = re.sub(r'\]\([^)]*\)', '] ', t)
    t = re.sub(r'https?://\S+', ' ', t)
    return t


hits = collections.defaultdict(list)
words = 0
files = sorted(md_dir.glob('*.md'))
for f in files:
    text = strip(f.read_text(encoding='utf-8'))
    for m in re.finditer(r"[A-Za-z][A-Za-z'’-]{2,}", text):
        w = m.group(0)
        words += 1
        low = w.lower().strip("'’-")
        if not low or any(c.isdigit() for c in low):
            continue
        if w.isupper() or re.search(r'[a-z][A-Z]', w):      # acronyms, API names
            continue
        if low in sp or low in accepted:
            continue
        parts = [p for p in re.split(r"[-'’]", low) if p]
        if parts and all(p in sp or p in accepted or len(p) < 3 for p in parts):
            continue
        hits[low].append((f.name, text[max(0, m.start() - 45):m.end() + 45].replace('\n', ' ')))

print(f'{words} word tokens over {len(files)} renditions')
print(f'{len(hits)} word(s) not in the dictionary and not in the accepted list')
for w, occ in sorted(hits.items(), key=lambda kv: -len(kv[1])):
    print(f'\n{w}  ({len(occ)} use(s))')
    for name, ctx in occ[:3]:
        print(f'    {name}: ...{ctx}...')
sys.exit(1 if hits else 0)
