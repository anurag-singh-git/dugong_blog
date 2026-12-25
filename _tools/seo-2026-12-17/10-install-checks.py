"""Splice the 2026-12-17 feed/head block into seo-check.py and give the
" | Dugong" suffix one name instead of three literals.

Idempotent by a marker, the 11-24 lesson. Run from the repository root; the
target is ./_tools/seo-check.py so it works identically in the plantbed.
"""
import pathlib, re, sys

target = pathlib.Path('_tools/seo-check.py')
block = pathlib.Path('_tools/seo-2026-12-17/block-feed-head.pytxt').read_text(encoding='utf-8')
src = target.read_text(encoding='utf-8')

MARKER = '# ------------------------------------------- feed and head field claims'
ANCHOR = '    # ------------------------------------------------- llms.txt and /md/'
CONST = 'TITLE_SUFFIX = " | Dugong"'

changed = []

if MARKER in src:
    print('block: already present, 0 written')
else:
    if ANCHOR not in src:
        sys.exit('anchor not found; refusing to guess a location')
    if src.count(ANCHOR) != 1:
        sys.exit('anchor is not unique: %d hits' % src.count(ANCHOR))
    src = src.replace(ANCHOR, block + ANCHOR, 1)
    changed.append('block')

if CONST in src:
    print('constant: already present')
else:
    base = 'BASE = "https://blog.dugong.live/"'
    if base not in src:
        sys.exit('BASE line not found')
    src = src.replace(base, base + '\n# The site-name suffix belongs to the browser tab and to nothing else;\n# written literally in three places until 2026-12-17, which is the drift\n# this file warns about everywhere else.\n' + CONST, 1)
    changed.append('constant')

# the two pre-existing literals adopt the constant
n1 = src.count("r'>([^<>]*\\| Dugong)</a>'")
if n1:
    src = src.replace("r'>([^<>]*\\| Dugong)</a>'",
                      'r">([^<>]*%s)</a>" % re.escape(TITLE_SUFFIX.strip())', 1)
    changed.append('literal-1')
if 'got.endswith(" | Dugong")' in src:
    src = src.replace('got.endswith(" | Dugong")', 'got.endswith(TITLE_SUFFIX)', 1)
    changed.append('literal-2')

if changed:
    target.write_text(src, encoding='utf-8')
print('written:', ', '.join(changed) if changed else 'nothing')
