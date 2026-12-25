#!/usr/bin/env python3
"""Align index.html's blogPost restatements to each dispatch's own #article node.

2026-12-06. index.html restates all 110 dispatches as BlogPosting nodes
carrying *the same @id* as the dispatch's own article node. `@id` is the only
property a consumer merges on, which this project established on 2026-11-17,
so a restatement that disagrees is not a second opinion, it is a contradiction
inside one graph.

`node_definition_conflict`, added 2026-11-17, reads only site-level
`https://blog.dugong.live/#...` nodes. Its docstring says a page-scoped @id is
"already covered by page_node_date_drift", and that check compares a page
against its *own* nodes and never against another page's copy of them. So the
440 scalars the homepage restates had never been read by anything.

The canonical definition of `<slug>.html#article` is the one on
`<slug>.html`, the page the entry's own `url` names. Same rule the 11-19 and
11-20 passes used to settle `#priya-singh`. Every value written here is a
string that page already asserts, so nothing new is published.

Idempotent: each field is set to the canonical value, so a second run reports 0.
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib1206 import array_span, object_spans, set_scalar, graph_nodes, article_node

# Scalars the homepage restates and the article node defines. `datePublished`
# and `inLanguage` already agreed everywhere and are included so a future
# publishing run cannot introduce a drift this script would walk past.
FIELDS = ('headline', 'description', 'datePublished', 'dateModified',
          'wordCount', 'inLanguage')

def main(root='.'):
    path = os.path.join(root, 'index.html')
    html = open(path, encoding='utf-8').read()
    span = array_span(html, 'blogPost')
    if span is None:
        print('no blogPost array in index.html'); return 1
    lo, hi = span
    objs = object_spans(html, lo, hi)
    print('blogPost entries: %d' % len(objs))

    changed = 0
    per_field = {}
    considered = 0
    out = html
    # Right to left, so an earlier edit cannot move a later span.
    for a, b in reversed(objs):
        obj = out[a:b]
        try:
            entry = json.loads(obj)
        except Exception as exc:
            print('UNPARSEABLE entry at %d: %s' % (a, exc)); return 1
        url = entry.get('url') or ''
        slug = url.rsplit('/', 1)[-1]
        art = article_node(root, slug)
        if art is None:
            print('FAIL no #article node for %s' % slug); return 1
        considered += 1
        for f in FIELDS:
            if f not in entry:
                continue
            if f not in art:
                print('FAIL %s: article node has no %s' % (slug, f)); return 1
            obj, hit = set_scalar(obj, f, art[f])
            if hit:
                changed += 1
                per_field[f] = per_field.get(f, 0) + 1
        out = out[:a] + obj + out[b:]

    print('entries read: %d' % considered)
    if not changed:
        print('nothing to do, already aligned')
        return 0
    open(path, 'w', encoding='utf-8').write(out)
    print('fields rewritten: %d' % changed)
    for f in FIELDS:
        if per_field.get(f):
            print('   %-15s %d' % (f, per_field[f]))

    # Verify in the written file rather than in memory.
    html2 = open(path, encoding='utf-8').read()
    nd = graph_nodes(html2)
    if not nd:
        print('FAIL ld+json no longer parses'); return 1
    blog = next((n for n in nd if n.get('@type') == 'Blog'), None)
    bad = 0
    for e in blog.get('blogPost') or []:
        slug = (e.get('url') or '').rsplit('/', 1)[-1]
        art = article_node(root, slug)
        for f in FIELDS:
            if f in e and e[f] != art.get(f):
                print('STILL DRIFTED %s %s' % (slug, f)); bad += 1
    print('verified: %d entries, %d residual drifts' % (len(blog.get('blogPost') or []), bad))
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else '.'))
