#!/usr/bin/env python3
"""Add `curly_apostrophe` to seo-check.py, beside `curly_double_quote`.

The 2026-11-25 pass added curly_double_quote and read the double glyph only.
The single glyph is the same defect and was never read, which is how four
apostrophes on two dispatches reached three renditions each. Written beside
its twin so the pair cannot drift apart.
"""
import re, pathlib, sys

p = pathlib.Path('_tools/seo-check.py')
src = p.read_text(encoding='utf-8')

ANCHOR = '''                 f"{re.sub(chr(10), ' ', spot.group(0)) if spot else ''!r}")
'''
if 'curly_apostrophe' in src:
    print('already present, nothing to do'); sys.exit(0)
if src.count(ANCHOR) != 1:
    print(f'anchor matched {src.count(ANCHOR)} times, refusing to patch'); sys.exit(1)

NEW = ANCHOR + '''
    # The 11-25 pass added curly_double_quote and read the double glyph only.
    # The single glyph is the same defect and nothing had read it, which is
    # how four apostrophes on two dispatches reached three renditions each
    # on 2026-12-09: `&rsquo;` three times in Nº 159 and once in
    # how-to-generate-shopify-product-descriptions-with-ai, each one carried
    # into that dispatch's md twin and into llms-full.txt, so a plain-text
    # reader was served the literal string `aren&rsquo;t` on one page and the
    # literal U+2019 glyph on the other. The site writes 3,502 straight
    # apostrophes inside words across 125 of its 126 rendered pages, so the
    # majority is not in doubt. Both spellings are read, in both directions:
    # the literal glyph anywhere, and the three entity forms anywhere,
    # because an HTML entity in a .md, .txt or .xml rendition is not markup,
    # it is four to eight characters of noise in the middle of a word. The
    # deliberate curly string on this site is the brand tagline, which is
    # written &ldquo;/&rdquo; and is a double quote, so the single glyph has
    # no sanctioned use here at all.
    for name in sorted(glob.glob("*.html")) + sorted(glob.glob("md/*.md")) + [
            "llms.txt", "llms-full.txt", "feed.xml"]:
        if not os.path.exists(name):
            continue
        body = read(name)
        literal = len(re.findall(r"\\u2018|\\u2019", body))
        entity = len(re.findall(r"&rsquo;|&lsquo;|&#8216;|&#8217;|&#x2018;|&#x2019;",
                                body, re.I))
        if literal or entity:
            spot = re.search(
                r".{0,45}(?:\\u2018|\\u2019|&rsquo;|&lsquo;|&#8216;|&#8217;"
                r"|&#x2018;|&#x2019;).{0,45}", body, re.S | re.I)
            fail("curly_apostrophe",
                 f"{name}: {literal} literal curly single quote(s) and "
                 f"{entity} entity form(s) where the site writes straight "
                 f"apostrophes: "
                 f"{re.sub(chr(10), ' ', spot.group(0)) if spot else ''!r}")
'''

p.write_text(src.replace(ANCHOR, NEW, 1), encoding='utf-8')
print('patched seo-check.py')
