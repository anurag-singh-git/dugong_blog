"""For every feed item, which string the page asserts is its <description>?"""
import re, json, pathlib, collections, html

root = pathlib.Path('.')
feed = (root / 'feed.xml').read_text(encoding='utf-8')

def norm(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()

kinds = collections.Counter()
neither = []
lens = []
for it in re.findall(r'<item>(.*?)</item>', feed, re.S):
    link = re.search(r'<link>(.*?)</link>', it).group(1)
    desc = norm(re.search(r'<description>(.*?)</description>', it, re.S).group(1))
    lens.append(len(desc))
    p = root / link.split('/')[-1]
    if not p.exists():
        kinds['page missing'] += 1; continue
    t = p.read_text(encoding='utf-8', errors='replace')
    metad = norm(re.search(r'<meta name="description" content="([^"]*)"', t).group(1))
    dek = re.search(r'class="article-dek"[^>]*>(.*?)</p>', t, re.S)
    dek = norm(dek.group(1)) if dek else None
    sa = re.search(r'id="short-answer"(.*?)</div>', t, re.S)
    sa = norm(sa.group(1)) if sa else None
    abstract = None
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', t, re.S):
        for n in json.loads(m.group(1)).get('@graph', []):
            if isinstance(n, dict) and n.get('@type') == 'BlogPosting':
                abstract = norm(n.get('abstract'))
    body = norm(t)
    if desc == metad: kinds['meta description'] += 1
    elif desc == dek: kinds['visible dek'] += 1
    elif abstract and desc == abstract: kinds['short answer (abstract)'] += 1
    elif desc and desc in body: kinds['other verbatim string on the page'] += 1
    else:
        kinds['NOT A STRING THE PAGE ASSERTS'] += 1
        neither.append((p.name, desc))

print('feed <description>, against what the page says:')
for k, n in kinds.most_common():
    print(f'  {n:4d}  {k}')
print(f'\nlength: min {min(lens)} max {max(lens)} median {sorted(lens)[len(lens)//2]}')
for name, d in neither[:8]:
    print(f'\n  {name}\n    {d[:400]}')
