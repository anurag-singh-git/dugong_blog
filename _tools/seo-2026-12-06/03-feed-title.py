#!/usr/bin/env python3
"""Make every feed item title the headline the document gives itself.

2026-12-06. `feed_count`, `feed_ghost`, `feed_date_in_future` and
`feed_date_unparseable` read the feed's membership and its dates. Nothing had
ever read an item's `<title>`, and the 2026-11-20 pass recorded why that
matters: the feed "writes its own editorial summary rather than a copy of the
page, so it is the one rendition that can disagree with the other four and
nothing had read it".

109 of 110 items carry the `headline` the article node asserts, which is also
the `og:title`, the visible `<h1>` and the md rendition's `# ` line. One
carried the page's `<title>` instead, the 60-character form written for the
search result: *How to handle return to sender orders on Shopify* against
*...on Shopify before the customer asks where it is*. A feed reader shows the
title and nothing else, so for that one item the only string a subscriber saw
was a name four of the document's five renditions do not use. Same shape as
the 11-24 `page_node_name_not_headline` finding, in the rendition aggregators
read.

The `<description>` is deliberately the feed's own editorial summary and is
left alone.

Idempotent: each title is set to the canonical headline.
"""
import os, re, sys, html as H

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib1206 import article_node

def xml_escape(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def main(root='.'):
    path = os.path.join(root, 'feed.xml')
    xml = open(path, encoding='utf-8').read()
    items = list(re.finditer(r'<item>(.*?)</item>', xml, re.S))
    print('feed items: %d' % len(items))
    out = xml
    considered = changed = 0
    for m in reversed(items):
        body = m.group(1)
        lk = re.search(r'<link>(.*?)</link>', body, re.S)
        tm = re.search(r'(<title>)(.*?)(</title>)', body, re.S)
        if not lk or not tm:
            print('FAIL item with no link or title'); return 1
        slug = H.unescape(lk.group(1).strip()).rsplit('/', 1)[-1]
        art = article_node(root, slug)
        if art is None or not art.get('headline'):
            print('FAIL no headline for %s' % slug); return 1
        considered += 1
        want = xml_escape(art['headline'])
        if tm.group(2).strip() == want:
            continue
        nb = body[:tm.start(2)] + want + body[tm.end(2):]
        out = out[:m.start(1)] + nb + out[m.end(1):]
        changed += 1
        print('   %s\n      was: %s\n      now: %s'
              % (slug, tm.group(2).strip(), want))
    print('items read: %d' % considered)
    if not changed:
        print('nothing to do, every title is the headline'); return 0
    open(path, 'w', encoding='utf-8').write(out)
    print('titles rewritten: %d' % changed)
    # Verify from disk.
    xml2 = open(path, encoding='utf-8').read()
    bad = 0
    for m in re.finditer(r'<item>(.*?)</item>', xml2, re.S):
        b = m.group(1)
        slug = H.unescape(re.search(r'<link>(.*?)</link>', b, re.S).group(1).strip()).rsplit('/', 1)[-1]
        t = re.search(r'<title>(.*?)</title>', b, re.S).group(1).strip()
        if t != xml_escape(article_node(root, slug)['headline']):
            print('STILL DIVERGENT %s' % slug); bad += 1
    print('verified: %d residual divergences' % bad)
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else '.'))
