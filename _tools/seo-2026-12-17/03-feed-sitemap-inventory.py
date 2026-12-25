"""Inventory every element in feed.xml and sitemap.xml, and report which tag
names seo-check.py names nowhere. Same technique as the head inventory."""
import re, pathlib, collections

root = pathlib.Path('.')
checker = (root / '_tools' / 'seo-check.py').read_text(encoding='utf-8')

for fn in ('feed.xml', 'sitemap.xml'):
    t = (root / fn).read_text(encoding='utf-8')
    tags = collections.Counter(m.group(1) for m in re.finditer(r'<([a-zA-Z][\w:.-]*)[\s>/]', t))
    print(f'=== {fn} ({len(t)} bytes) ===')
    for tag, n in sorted(tags.items(), key=lambda kv: -kv[1]):
        bare = tag.split(':')[-1]
        seen = (f'<{tag}' in checker) or (f"'{tag}'" in checker) or (f'"{tag}"' in checker) or (f'{bare}>' in checker)
        print(f'  {n:5d}  <{tag}>'.ljust(34) + ('read' if seen else 'NOT NAMED IN seo-check.py'))
    print()

# feed root attributes
t = (root / 'feed.xml').read_text(encoding='utf-8')
print('feed root tag:', re.search(r'<rss[^>]*>|<feed[^>]*>', t).group(0)[:300])
print('\nfirst item verbatim:')
m = re.search(r'<item>.*?</item>', t, re.S)
print(m.group(0)[:1400] if m else '(no <item>)')
