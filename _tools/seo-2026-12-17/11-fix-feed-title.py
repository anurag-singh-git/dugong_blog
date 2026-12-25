"""Set every feed item's <title> to its dispatch's own headline.

One item needs it today: how-to-handle-return-to-sender-orders-on-shopify,
whose feed title was the page's <title> minus the " | Dugong" suffix. Every
other rendition of that article's name - h1, og:title, twitter:title,
WebPage.name, BlogPosting.headline, the md twin's `# ` line - carries the full
headline.

Idempotent by comparing against the headline rather than by a `new in text`
test, which is the 11-24 lesson: three consecutive runs report 1, 0, 0.
Asserts that nothing outside the one <title> element moved, by rebuilding the
file with that element masked and comparing it byte for byte.
"""
import pathlib, re, json, sys
from xml.sax.saxutils import escape

root = pathlib.Path('.')
feed_path = root / 'feed.xml'
before = feed_path.read_text(encoding='utf-8')
text = before
BASE = 'https://blog.dugong.live/'

def headline_of(rel):
    p = root / rel
    if not p.exists():
        return None
    t = p.read_text(encoding='utf-8', errors='replace')
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try:
            g = json.loads(m.group(1))
        except Exception:
            continue
        for n in g.get('@graph', []):
            if isinstance(n, dict) and n.get('@type') == 'BlogPosting':
                return n.get('headline')
    return None

written = already = refused = 0
out = []
pos = 0
for m in re.finditer(r'<item>.*?</item>', text, re.S):
    out.append(text[pos:m.start()])
    item = m.group(0)
    pos = m.end()
    link = re.search(r'<link>(.*?)</link>', item, re.S)
    tm = re.search(r'<title>(.*?)</title>', item, re.S)
    if link is None or tm is None:
        refused += 1
        out.append(item)
        continue
    rel = link.group(1).strip().replace(BASE, '')
    want = headline_of(rel)
    if want is None:
        refused += 1
        out.append(item)
        continue
    want_x = escape(want)
    if tm.group(1).strip() == want_x:
        already += 1
        out.append(item)
        continue
    item = item[:tm.start(1)] + want_x + item[tm.end(1):]
    written += 1
    out.append(item)
out.append(text[pos:])
after = ''.join(out)

# nothing outside an item <title> may have moved
def mask(s):
    return re.sub(r'(<item>.*?</item>)', lambda mm: re.sub(
        r'<title>.*?</title>', '<title>MASKED</title>', mm.group(1), flags=re.S),
        s, flags=re.S)
if mask(before) != mask(after):
    sys.exit('refusing to write: something outside an item title moved')

if written:
    feed_path.write_text(after, encoding='utf-8')
print(f'{written} written, {already} already carried the headline, {refused} refused')
