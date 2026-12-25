#!/usr/bin/env python3
"""Assert the Blog -> WebSite edge, which this site has never written anywhere.

The 12-08 and 12-09 reports both carried "the #website node is absent from 12
of the 126 rendered pages" as the largest structural gap in the graph. Reading
the graph settles what that gap actually is, and it is one layer deeper than
the count suggests:

  - 113 dispatches carry WebPage.isPartOf -> an inline WebSite (#website).
  - The 11 indexable pages that do not (8 topic guides, the question index,
    2 author archives) carry isPartOf -> an inline *Blog* (#blog) instead.
    They are not missing a membership edge; they name the Blog, not the site.
  - The #blog node itself carries no isPartOf, on those 11 pages OR on
    index.html where #blog and #website are defined side by side in one graph.

So the edge "this Blog is part of this WebSite" is asserted nowhere on the
site. A crawler reading index.html sees a WebSite and a Blog with the same
name and the same url and no stated relationship between them; a crawler
reading one topic guide in isolation sees no WebSite at all. Adjacency in a
@graph array asserts no relationship - the same lesson this checker already
enforces for hasPart on articles.

This patch is strictly additive and does not remove the Blog edge:

  index.html      Blog gains  "isPartOf": {"@id": ".../#website"}
                  (a bare reference: #website is in the same graph)
  the 11 pages    the inline Blog stub gains a nested inline WebSite, spelled
                  exactly as the 113 dispatches already spell it

Anchored and idempotent, per the 11-16 lesson: a pass that rewrites a file
loses what another pass wrote to it that morning. Re-running reports
"already applied" and changes nothing. Every touched file is re-parsed as
JSON-LD and reverted on its own if it does not parse.

    python3 _tools/seo-2026-12-14/01-blog-ispartof-website.py --check
    python3 _tools/seo-2026-12-14/01-blog-ispartof-website.py --apply
"""
import json, pathlib, re, sys

PAGES = [
    'shopify-automation-questions.html',
    'shopify-catalog-and-storefront-operations.html',
    'shopify-customer-and-wholesale-automation.html',
    'shopify-discounts-and-promotions-automation.html',
    'shopify-fraud-and-risk-automation.html',
    'shopify-inventory-automation.html',
    'shopify-order-management-automation.html',
    'shopify-returns-and-refunds-automation.html',
    'shopify-shipping-and-fulfillment-automation.html',
    'aanya-rao.html',
    'priya-singh.html',
]

STUB = '''      "isPartOf": {
        "@type": "Blog",
        "@id": "https://blog.dugong.live/#blog",
        "name": "Dugong Field Notes",
        "url": "https://blog.dugong.live/"
      },'''

NESTED = '''      "isPartOf": {
        "@type": "Blog",
        "@id": "https://blog.dugong.live/#blog",
        "name": "Dugong Field Notes",
        "url": "https://blog.dugong.live/",
        "isPartOf": {
          "@type": "WebSite",
          "@id": "https://blog.dugong.live/#website",
          "name": "Dugong Field Notes",
          "url": "https://blog.dugong.live/"
        }
      },'''

IDX_ANCHOR = '''      "@id": "https://blog.dugong.live/#blog",
      "url": "https://blog.dugong.live/",
      "name": "Dugong Field Notes",
'''

IDX_NEW = '''      "@id": "https://blog.dugong.live/#blog",
      "url": "https://blog.dugong.live/",
      "name": "Dugong Field Notes",
      "isPartOf": {
        "@id": "https://blog.dugong.live/#website"
      },
'''


def parses(text, name):
    """Every ld+json block in *text* must parse, and #website must resolve."""
    found = False
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',
                         text, re.S):
        g = json.loads(m.group(1))          # raises on malformed JSON
        if 'blog.dugong.live/#website' in m.group(1):
            found = True
    if not found:
        raise AssertionError(f'{name}: no #website reference after patch')
    return True


def patch(rel, anchor, replacement, apply):
    p = pathlib.Path(rel)
    orig = p.read_text(encoding='utf-8')
    if replacement in orig:
        return 'already applied'
    n = orig.count(anchor)
    if n != 1:
        return f'ANCHOR COUNT {n} (expected 1) - skipped'
    new = orig.replace(anchor, replacement, 1)
    try:
        parses(new, rel)
    except Exception as e:
        return f'WOULD NOT PARSE: {e} - skipped'
    if apply:
        p.write_text(new, encoding='utf-8')
        back = p.read_text(encoding='utf-8')
        if back != new:
            p.write_text(orig, encoding='utf-8')
            return 'WRITE-BACK MISMATCH - reverted'
        return 'applied'
    return 'would apply'


if __name__ == '__main__':
    apply = '--apply' in sys.argv
    if not apply and '--check' not in sys.argv:
        print(__doc__)
        sys.exit(2)
    print(f"{'APPLY' if apply else 'CHECK'} mode\n")
    rows = [('index.html', IDX_ANCHOR, IDX_NEW)]
    rows += [(f, STUB, NESTED) for f in PAGES]
    bad = 0
    for rel, a, r in rows:
        res = patch(rel, a, r, apply)
        if 'skipped' in res or 'MISMATCH' in res:
            bad += 1
        print(f'  {rel:<50s} {res}')
    print(f'\n{len(rows)} file(s), {bad} not in a good state')
    sys.exit(1 if bad else 0)
