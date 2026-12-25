#!/usr/bin/env python3
"""The same edge on the 113 dispatches, which is where the gap actually lives.

01- closed the 12 pages the 12-08 and 12-09 reports named. Auditing Blog nodes
to write the invariant that holds that fix found the reports had understated
it: every one of the 125 rendered pages that carries a graph writes a #blog
node, and before this pass NONE of them said the Blog was part of the site.
The 12 named pages were the ones that named no WebSite anywhere; the other 113
reference #website from their WebPage node and still leave #blog dangling.

Two anchor shapes, both verified by count before anything is written:

  112 dispatches   BlogPosting.isPartOf is an ARRAY [Blog, CollectionPage],
                   so the Blog stub sits at 8-space indent inside it.
  1 dispatch       the lead essay, Nº 47, belongs to no topic guide, so its
                   isPartOf is a single dict at 6-space - the same shape the
                   11 guide and archive pages had, and the same anchor 01-
                   used there.

Caution carried from 11-29, and it is the reason the checker invariant in
03- matters more than this script: the publishing run's throwaway builder
retypes the whole <head> from a literal, so a fix applied to all 113 dispatch
heads is correct on all 113 and absent from tomorrow's dispatch. This script
fixes the back catalogue; only the invariant keeps it fixed.

Anchored and idempotent. Every touched file is re-parsed as JSON-LD and
reverted on its own if it does not parse.

    python3 _tools/seo-2026-12-14/02-dispatch-blog-ispartof.py --check
    python3 _tools/seo-2026-12-14/02-dispatch-blog-ispartof.py --apply
"""
import glob, json, pathlib, re, sys

WEBSITE_ID = 'https://blog.dugong.live/#website'

ARRAY_STUB = '''        {
          "@type": "Blog",
          "@id": "https://blog.dugong.live/#blog",
          "name": "Dugong Field Notes",
          "url": "https://blog.dugong.live/"
        },'''

ARRAY_NESTED = '''        {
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

DICT_STUB = '''      "isPartOf": {
        "@type": "Blog",
        "@id": "https://blog.dugong.live/#blog",
        "name": "Dugong Field Notes",
        "url": "https://blog.dugong.live/"
      },'''

DICT_NESTED = '''      "isPartOf": {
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


def rendered_pages():
    out = []
    for name in sorted(glob.glob('*.html')):
        t = pathlib.Path(name).read_text(encoding='utf-8')
        if 'http-equiv="refresh"' in t.lower() or len(t) < 3000:
            continue
        out.append(name)
    return out


def blog_nodes(text):
    """Every node typed Blog anywhere in the page's graphs, nested included."""
    found = []
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',
                         text, re.S):
        g = json.loads(m.group(1))
        stack = list(g.get('@graph', [g]))
        while stack:
            o = stack.pop()
            if isinstance(o, dict):
                if o.get('@type') == 'Blog':
                    found.append(o)
                stack.extend(o.values())
            elif isinstance(o, list):
                stack.extend(o)
    return found


def edge_ok(text):
    blogs = blog_nodes(text)
    if not blogs:
        return True
    for b in blogs:
        ip = b.get('isPartOf')
        ip = ip if isinstance(ip, dict) else {}
        if ip.get('@id') != WEBSITE_ID:
            return False
    return True


def patch(rel, apply):
    p = pathlib.Path(rel)
    orig = p.read_text(encoding='utf-8')
    if edge_ok(orig):
        return 'already applied'
    pairs = [(ARRAY_STUB, ARRAY_NESTED), (DICT_STUB, DICT_NESTED)]
    hits = [(a, r) for a, r in pairs if orig.count(a) == 1]
    if len(hits) != 1:
        counts = [orig.count(a) for a, _ in pairs]
        return f'ANCHOR COUNTS {counts} (want exactly one 1) - skipped'
    a, r = hits[0]
    new = orig.replace(a, r, 1)
    try:
        for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',
                             new, re.S):
            json.loads(m.group(1))
        assert edge_ok(new), 'edge still not asserted after patch'
    except Exception as e:
        return f'WOULD NOT HOLD: {e} - skipped'
    if apply:
        p.write_text(new, encoding='utf-8')
        if p.read_text(encoding='utf-8') != new:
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
    tally, bad = {}, []
    for rel in rendered_pages():
        res = patch(rel, apply)
        tally[res] = tally.get(res, 0) + 1
        if 'skipped' in res or 'MISMATCH' in res:
            bad.append((rel, res))
    for k, v in sorted(tally.items()):
        print(f'  {v:4d}  {k}')
    for rel, res in bad:
        print(f'  !! {rel}: {res}')
    sys.exit(1 if bad else 0)
