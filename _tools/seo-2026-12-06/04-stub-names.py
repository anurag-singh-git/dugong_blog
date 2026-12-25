#!/usr/bin/env python3
"""Make every redirect stub name its target the way the target names itself.

2026-12-06. The 82 tagline stubs are 40% of the HTML files in this repository
and the checker read them for exactly one thing: that the sitemap does not
list them (`sitemap_lists_stub`). Nothing had read a stub's target, its
canonical, its robots directive or either of the two names it writes.

They are not throwaway. The 2026-11-23 pass settled `card_title_two_targets`
by appealing to them: the stubs "are slugified taglines and so are the one
published record of which name belongs to which document". That record was
unread and inconsistent.

Each stub writes the target's name twice, in its `<title>` and in the one
visible sentence a reader who lands there sees. Measured on arrival:

    <title>     76 of 82 the target's og:title, 5 the target's <title>, 1 neither
    link text   78 of 82 the target's og:title, 4 the target's <title>

The odd one out named the document *How to handle Shopify returns the
customer never sends back*, which is neither the target's `og:title` (*...when
the customer never sends the item back*) nor its `<title>` (*How to close
Shopify returns...*): a published URL naming a document a name the document
uses nowhere. That is the 2026-11-24 `page_node_name_not_headline` finding in
a file nothing reads.

Both are set to the target's `og:title`, which is its `headline`, its `<h1>`
and its md rendition's `# ` line. The 60-character `<title>` form exists
because of the search-result cap, and a stub carries `noindex`, so the cap
cannot apply to it: there is no reason for a stub to prefer the shorter name.
The 2026-10-25 rule that the ` | Dugong` suffix belongs to the browser tab and
never to a headline rendered inside the page is why the suffix is not written
here either.

Idempotent: both strings are set to the canonical headline.
"""
import html as H
import os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

REFRESH = re.compile(r'http-equiv=["\']refresh["\']\s+content=["\']\s*0;\s*url=([^"\']+)["\']', re.S)
OGT = re.compile(r'<meta property="og:title" content="([^"]*)"')

def main(root='.'):
    names = sorted(f for f in os.listdir(root) if f.endswith('.html'))
    stubs = []
    for f in names:
        h = open(os.path.join(root, f), encoding='utf-8').read()
        if REFRESH.search(h):
            stubs.append(f)
    print('stubs: %d' % len(stubs))
    considered = t_changed = a_changed = 0
    for f in stubs:
        path = os.path.join(root, f)
        h = open(path, encoding='utf-8').read()
        tgt = REFRESH.search(h).group(1).rsplit('/', 1)[-1]
        tp = os.path.join(root, tgt)
        if not os.path.exists(tp):
            print('FAIL %s targets missing page %s' % (f, tgt)); return 1
        th = open(tp, encoding='utf-8').read()
        if REFRESH.search(th):
            print('FAIL %s targets another stub %s' % (f, tgt)); return 1
        m = OGT.search(th)
        if not m:
            print('FAIL %s: target %s has no og:title' % (f, tgt)); return 1
        want = m.group(1)
        if '&' in want or '<' in want:
            print('FAIL %s: target name needs escaping, refusing: %r'
                  % (f, want))
            return 1
        considered += 1
        out = h
        tm = re.search(r'(<title>)(.*?)(</title>)', out, re.S)
        if not tm:
            print('FAIL %s has no title' % f); return 1
        if H.unescape(tm.group(2).strip()) != H.unescape(want):
            out = out[:tm.start(2)] + want + out[tm.end(2):]
            t_changed += 1
            print('   title %s\n      was: %s\n      now: %s'
                  % (f, tm.group(2).strip(), want))
        am = re.search(r'(<a href="[^"]*">)(.*?)(</a>)', out, re.S)
        if not am:
            print('FAIL %s has no body link' % f); return 1
        if H.unescape(am.group(2).strip()) != H.unescape(want):
            out = out[:am.start(2)] + want + out[am.end(2):]
            a_changed += 1
            print('   link  %s\n      was: %s\n      now: %s'
                  % (f, am.group(2).strip(), want))
        if out != h:
            open(path, 'w', encoding='utf-8').write(out)
    print('stubs read: %d' % considered)
    print('titles rewritten: %d, link texts rewritten: %d'
          % (t_changed, a_changed))
    if not (t_changed or a_changed):
        print('nothing to do, every stub names its target canonically')
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else '.'))
