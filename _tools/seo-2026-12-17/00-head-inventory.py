"""Dump every head-level meta/link channel across every rendered page, then
report which of those channel names appear nowhere in seo-check.py.

The 12-16 lesson one level up: dump the inventory, do not count the field you
already know about.
"""
import re, sys, pathlib, collections

root = pathlib.Path('.')
checker = (root / '_tools' / 'seo-check.py').read_text(encoding='utf-8')

stubs = set()
pages = []
for p in sorted(root.glob('*.html')):
    t = p.read_text(encoding='utf-8', errors='replace')
    if len(t) < 2000 and 'http-equiv="refresh"' in t.lower():
        stubs.add(p.name); continue
    pages.append((p.name, t))

meta = collections.Counter()
link = collections.Counter()
for name, t in pages:
    head = t.split('</head>')[0]
    for m in re.finditer(r'<meta\b[^>]*>', head, re.I):
        tag = m.group(0)
        k = re.search(r'\b(name|property|http-equiv|itemprop)\s*=\s*"([^"]+)"', tag, re.I)
        if k:
            meta[(k.group(1).lower(), k.group(2).lower())] += 1
        elif 'charset' in tag.lower():
            meta[('charset', 'charset')] += 1
    for m in re.finditer(r'<link\b[^>]*>', head, re.I):
        k = re.search(r'\brel\s*=\s*"([^"]+)"', m.group(0), re.I)
        if k:
            link[k.group(1).lower()] += 1

print(f'{len(pages)} rendered pages, {len(stubs)} redirect stubs\n')
print('META CHANNELS')
for (kind, key), n in sorted(meta.items(), key=lambda kv: -kv[1]):
    seen = key in checker
    print(f'  {n:4d}/{len(pages)}  {kind}="{key}"'.ljust(52) + ('read by checker' if seen else 'NOT NAMED IN seo-check.py'))
print('\nLINK RELS')
for key, n in sorted(link.items(), key=lambda kv: -kv[1]):
    seen = key in checker
    print(f'  {n:4d}/{len(pages)}  rel="{key}"'.ljust(52) + ('read by checker' if seen else 'NOT NAMED IN seo-check.py'))
