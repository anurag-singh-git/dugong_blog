"""Measure the five head channels seo-check.py names nowhere."""
import re, pathlib, collections, json

root = pathlib.Path('.')
pages = []
for p in sorted(root.glob('*.html')):
    t = p.read_text(encoding='utf-8', errors='replace')
    if len(t) < 2000 and 'http-equiv="refresh"' in t.lower():
        continue
    pages.append((p.name, t))

def meta(t, kind, key):
    m = re.search(r'<meta\s+%s="%s"\s+content="([^"]*)"' % (kind, re.escape(key)), t, re.I)
    if m: return m.group(1)
    m = re.search(r'<meta\s+content="([^"]*)"\s+%s="%s"' % (kind, re.escape(key)), t, re.I)
    return m.group(1) if m else None

def page_kind(name, t):
    if name == 'index.html': return 'homepage'
    if name == '404.html': return '404'
    if '"CollectionPage"' in t: return 'CollectionPage'
    if '"ProfilePage"' in t: return 'ProfilePage'
    if '"BlogPosting"' in t: return 'dispatch'
    return 'other'

rows = collections.defaultdict(lambda: collections.Counter())
tt_vs_og = collections.Counter()
tt_divergent = []
card = collections.Counter()
for name, t in pages:
    k = page_kind(name, t)
    rows[('og:type', k)][meta(t, 'property', 'og:type')] += 1
    rows[('og:site_name', k)][meta(t, 'property', 'og:site_name')] += 1
    rows[('twitter:card', k)][meta(t, 'name', 'twitter:card')] += 1
    rows[('theme-color', k)][meta(t, 'name', 'theme-color')] += 1
    ogt = meta(t, 'property', 'og:title'); twt = meta(t, 'name', 'twitter:title')
    title = re.search(r'<title>(.*?)</title>', t, re.S)
    title = title.group(1).strip() if title else None
    if twt == ogt: tt_vs_og['twitter:title == og:title'] += 1
    else:
        tt_vs_og['DIVERGENT'] += 1
        tt_divergent.append((name, ogt, twt, title))

for field in ('og:type', 'og:site_name', 'twitter:card', 'theme-color'):
    print(f'\n{field}')
    for (f, k), c in sorted(rows.items()):
        if f != field: continue
        for v, n in c.most_common():
            print(f'  {k:16s} {n:4d}  {v!r}')

print('\ntwitter:title against og:title')
for k, n in tt_vs_og.most_common():
    print(f'  {n:4d}  {k}')
for name, ogt, twt, title in tt_divergent[:20]:
    print(f'    {name}\n       og:      {ogt!r}\n       twitter: {twt!r}\n       <title>: {title!r}')
