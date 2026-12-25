"""Measure the feed and sitemap fields nothing reads, against the pages."""
import re, json, pathlib, collections, html

root = pathlib.Path('.')
feed = (root / 'feed.xml').read_text(encoding='utf-8')
smap = (root / 'sitemap.xml').read_text(encoding='utf-8')

def pagetext(url):
    fn = url.rstrip('/').split('/')[-1] or 'index.html'
    p = root / fn
    return p.read_text(encoding='utf-8', errors='replace') if p.exists() else None

def own_node(t, canon):
    """The page's own node: the one whose url is the page's canonical url."""
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', t, re.S | re.I):
        try: g = json.loads(m.group(1))
        except Exception: continue
        for n in (g.get('@graph') or []):
            if isinstance(n, dict) and n.get('url') == canon and n.get('@type') in (
                    'WebPage', 'CollectionPage', 'ProfilePage'):
                return n
    return None

def article_node(t):
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', t, re.S | re.I):
        try: g = json.loads(m.group(1))
        except Exception: continue
        for n in (g.get('@graph') or []):
            if isinstance(n, dict) and n.get('@type') == 'BlogPosting':
                return n
    return None

def resolve_author(t, node):
    a = node.get('author')
    if isinstance(a, dict):
        if 'name' in a: return a['name']
        aid = a.get('@id')
        for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', t, re.S | re.I):
            try: g = json.loads(m.group(1))
            except Exception: continue
            for n in (g.get('@graph') or []):
                if isinstance(n, dict) and n.get('@id') == aid and 'name' in n:
                    return n['name']
    return None

items = re.findall(r'<item>(.*?)</item>', feed, re.S)
print(f'{len(items)} feed items\n')

creator_bad, cat_bad, guid_bad, title_bad = [], [], [], []
cats = collections.Counter()
for it in items:
    def f(tag):
        m = re.search(r'<%s(?:\s[^>]*)?>(.*?)</%s>' % (tag, tag), it, re.S)
        return html.unescape(m.group(1).strip()) if m else None
    link, guid = f('link'), f('guid')
    creator, cat, title = f('dc:creator'), f('category'), f('title')
    cats[cat] += 1
    if guid != link:
        guid_bad.append((link, guid))
    t = pagetext(link)
    if not t: continue
    art = article_node(t)
    if art:
        want = resolve_author(t, art)
        if want and creator != want:
            creator_bad.append((link.split('/')[-1], creator, want))
        sec = art.get('articleSection')
        if isinstance(sec, list): sec = sec[0] if sec else None
        if sec and cat != sec:
            cat_bad.append((link.split('/')[-1], cat, sec))
        head = art.get('headline')
        if head and title != head:
            title_bad.append((link.split('/')[-1], title, head))

print('feed <guid> against <link>:', len(items) - len(guid_bad), 'equal,', len(guid_bad), 'DIVERGENT')
for a, b in guid_bad[:5]: print('   ', a, '|', b)
print('\nfeed <dc:creator> against the BlogPosting author:',
      len(items) - len(creator_bad), 'agree,', len(creator_bad), 'DIVERGENT')
for n, c, w in creator_bad[:10]: print(f'    {n}\n       feed: {c!r}  graph: {w!r}')
print('\nfeed <category> against articleSection:',
      len(items) - len(cat_bad), 'agree,', len(cat_bad), 'DIVERGENT')
for n, c, w in cat_bad[:10]: print(f'    {n}\n       feed: {c!r}  graph: {w!r}')
print('\nfeed <title> against headline:',
      len(items) - len(title_bad), 'agree,', len(title_bad), 'DIVERGENT')
for n, c, w in title_bad[:6]: print(f'    {n}\n       feed: {c!r}\n       head: {w!r}')
print('\nfeed categories:', dict(cats))

lang = re.search(r'<language>(.*?)</language>', feed)
print('\nfeed <language>:', lang.group(1) if lang else None)
for tag in ('managingEditor', 'webMaster', 'generator', 'copyright'):
    m = re.search(r'<%s>(.*?)</%s>' % (tag, tag), feed, re.S)
    print(f'feed <{tag}>:', html.unescape(m.group(1)) if m else None)

print('\n=== sitemap ===')
urls = re.findall(r'<url>(.*?)</url>', smap, re.S)
pri = collections.Counter(); chg = collections.Counter(); combo = collections.Counter()
for u in urls:
    p = re.search(r'<priority>(.*?)</priority>', u)
    c = re.search(r'<changefreq>(.*?)</changefreq>', u)
    loc = re.search(r'<loc>(.*?)</loc>', u).group(1)
    kind = 'homepage' if loc.rstrip('/').endswith('.live') else (
        'guide' if re.search(r'/shopify-[a-z-]+\.html$', loc) and 'how-to' not in loc else 'other')
    pri[p.group(1) if p else None] += 1
    chg[c.group(1) if c else None] += 1
    combo[(kind, p.group(1) if p else None, c.group(1) if c else None)] += 1
print('priority:', dict(pri))
print('changefreq:', dict(chg))
for k, n in sorted(combo.items()): print('  ', k, n)
