"""Type-by-property inventory over every node in every page's @graph, keyed on
each node's own identity rather than on restatements.

A node is counted once per (page, @id) so a restatement on another page does
not inflate the denominator. Prints, per @type, how many instances carry each
property - a property 116 of 117 siblings carry is a convention with a hole.
"""
import re, json, pathlib, collections

root = pathlib.Path('.')
pages = []
for p in sorted(root.glob('*.html')):
    t = p.read_text(encoding='utf-8', errors='replace')
    if len(t) < 2000 and 'http-equiv="refresh"' in t.lower():
        continue
    pages.append((p.name, t))

def graphs(t):
    out = []
    for m in re.finditer(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', t, re.S | re.I):
        try:
            out.append(json.loads(m.group(1)))
        except Exception as e:
            out.append({'_parse_error': str(e)})
    return out

def walk(node, sink, page):
    if isinstance(node, list):
        for n in node: walk(n, sink, page)
        return
    if not isinstance(node, dict): return
    ty = node.get('@type')
    if ty is not None:
        # a dict of only @type/@id is a reference, not a definition (11-04)
        keys = set(node.keys()) - {'@type', '@id'}
        if keys:
            tys = ty if isinstance(ty, list) else [ty]
            for one in tys:
                sink[one].append((page, node.get('@id'), frozenset(node.keys())))
    for v in node.values():
        walk(v, sink, page)

sink = collections.defaultdict(list)
for name, t in pages:
    for g in graphs(t):
        walk(g, sink, name)

print(f'{len(pages)} rendered pages\n')
for ty in sorted(sink, key=lambda k: -len(sink[k])):
    rows = sink[ty]
    # dedupe by (page, @id): one definition per page
    seen = {}
    for page, nid, keys in rows:
        seen.setdefault((page, nid), keys)
    n = len(seen)
    props = collections.Counter()
    for keys in seen.values():
        for k in keys: props[k] += 1
    print(f'{ty}  ({n} definitions over {len(rows)} instances)')
    for k, c in sorted(props.items(), key=lambda kv: (-kv[1], kv[0])):
        flag = ''
        if c != n:
            frac = c / n
            if frac >= 0.80: flag = '   <-- CONVENTION WITH A HOLE'
        print(f'    {c:4d}/{n:<4d} {k}{flag}')
    print()
