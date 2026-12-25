#!/usr/bin/env python3
"""Give every bare-string mainEntityOfPage the node it already addresses.

2026-12-06. The 2026-11-16 pass found 94 dispatches whose `mainEntityOfPage`
held "a bare URL string, which names a document rather than a node", gave each
dispatch a `WebPage` at `#webpage` and pointed the field at it. The check it
installed, `mainentityofpage_not_node`, compares a dispatch's own `#article`
against its own `#webpage` and reads nothing else.

113 bare strings survived that pass, in the two places it never looked:
index.html's 110 `blogPost` restatements, and the `Person` nodes
(`#priya-singh` on index.html and on her own page, `#aanya-rao` on hers).
So the homepage, the most-crawled page on the site, named 110 documents and
not one node, while the 110 pages themselves named the node.

No address is invented. The target is read off the page the field already
points at: the `@id` of whatever `WebPage`/`ProfilePage`/`CollectionPage` node
that page defines for itself, which is `#webpage` for a dispatch and
`#profile` for an author archive. A reference that does not resolve is the
2026-11-04 `listitem_item_unresolved` defect, so an unresolvable target is a
hard failure here rather than a skip.

Idempotent: a field already holding a dict is left alone.
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib1206 import graph_nodes, page_node_id

TARGETS = ('index.html', 'priya-singh.html', 'aanya-rao.html')

LINE = re.compile(r'^([ \t]*)"mainEntityOfPage"\s*:\s*"([^"\\]*)"(,?)[ \t]*$',
                  re.M)

def main(root='.'):
    total = rewritten = 0
    for name in TARGETS:
        path = os.path.join(root, name)
        if not os.path.exists(path):
            print('FAIL missing %s' % name); return 1
        html = open(path, encoding='utf-8').read()
        hits = list(LINE.finditer(html))
        total += len(hits)
        if not hits:
            print('%-22s 0 bare strings' % name); continue
        out = html
        n = 0
        for m in reversed(hits):
            indent, url, comma = m.group(1), m.group(2), m.group(3)
            slug = url.rstrip('/').rsplit('/', 1)[-1] or 'index.html'
            nid = page_node_id(root, slug)
            if not nid:
                print('FAIL %s: %s defines no page node, refusing to invent '
                      'an address' % (name, slug))
                return 1
            repl = ('%s"mainEntityOfPage": {\n%s  "@id": "%s"\n%s}%s'
                    % (indent, indent, nid, indent, comma))
            out = out[:m.start()] + repl + out[m.end():]
            n += 1
        open(path, 'w', encoding='utf-8').write(out)
        rewritten += n
        print('%-22s %d bare strings -> node references' % (name, n))

    print('bare strings found: %d, rewritten: %d' % (total, rewritten))
    if not rewritten:
        print('nothing to do, already node references')
        return 0

    # Verify from disk: every mainEntityOfPage is a dict and resolves.
    known = set()
    for f in sorted(os.listdir(root)):
        if f.endswith('.html'):
            for nd in graph_nodes(open(os.path.join(root, f),
                                       encoding='utf-8').read()):
                if nd.get('@id') and set(nd) != {'@id'}:
                    known.add(nd['@id'])
    bad = strings = 0
    def walk(n):
        nonlocal bad, strings
        if isinstance(n, dict):
            if 'mainEntityOfPage' in n:
                v = n['mainEntityOfPage']
                if isinstance(v, str):
                    strings += 1
                elif isinstance(v, dict) and v.get('@id') not in known:
                    print('UNRESOLVED %s' % v.get('@id')); bad += 1
            for vv in n.values():
                walk(vv)
        elif isinstance(n, list):
            for x in n:
                walk(x)
    for name in TARGETS:
        for nd in graph_nodes(open(os.path.join(root, name),
                                   encoding='utf-8').read()):
            walk(nd)
    print('verified: %d bare strings left, %d unresolved references'
          % (strings, bad))
    return 1 if (strings or bad) else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else '.'))
