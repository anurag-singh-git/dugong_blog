#!/usr/bin/env python3
"""Add the invariant that holds 01- and 02-, as an anchored idempotent patch.

Written as a patch and not a rewritten file, for the 11-16 reason: a pass that
replaces seo-check.py loses whatever another pass wrote to it that morning.
Re-running reports "already applied" and changes nothing.

Two checks, one exemption:

  website_node_absent   the page's graph must name #website somewhere.
  blog_not_in_website   every Blog node the page writes, nested included,
                        must say which WebSite it is part of.

The second is the one a publishing run breaks. The builder retypes each <head>
from a literal, so tomorrow's dispatch can ship a bare #blog stub again and a
head that lost the nesting looks exactly like a head that never had it. That
is the 11-29 lesson, and this is the guard it asked for.

404.html is exempt: it is noindex by design and carries no JSON-LD at all, so
there is no graph for an edge to live in. Named here rather than reached by a
bare `continue`, for the 12-05 reason - a page that falls out of a check looks
exactly like a page the check approved.

    python3 _tools/seo-2026-12-14/03-add-website-edge-check.py --check
    python3 _tools/seo-2026-12-14/03-add-website-edge-check.py --apply
"""
import pathlib, sys

TARGET = pathlib.Path('_tools/seo-check.py')

EXC_ANCHOR = '''    "page_node_exempt": {"index.html", "404.html"},
'''

EXC_NEW = '''    "page_node_exempt": {"index.html", "404.html"},
    # 404.html is noindex by design and carries no JSON-LD at all, so there is
    # no graph for a site-membership edge to live in. Added 2026-12-14 with
    # the website_node_absent and blog_not_in_website checks, and named here
    # rather than reached by a bare `continue` for the 12-05 reason.
    "website_edge_exempt": {"404.html"},
'''

CHK_ANCHOR = '''            for part in want:
                if part not in have:
                    fail("article_haspart", f"{name}: does not claim {part.split('#')[-1]}")
'''

CHK_NEW = '''            for part in want:
                if part not in have:
                    fail("article_haspart", f"{name}: does not claim {part.split('#')[-1]}")

        # The same lesson one level up: a Blog and a WebSite sitting in one
        # graph assert no relationship either. Added 2026-12-14.
        #
        # The 12-08 and 12-09 reports both carried "#website is absent from 12
        # of the 126 rendered pages" as the largest structural gap in the
        # graph. Auditing the Blog nodes to write this check found the reports
        # had understated it. All 125 rendered pages that carry a graph write
        # a #blog node, and not one of them said the Blog was part of the
        # site - not the 113 dispatches, which reference #website from their
        # WebPage node and leave #blog dangling, and not index.html, where
        # #blog and #website are defined side by side in a single graph. A
        # crawler reading one topic guide in isolation saw no WebSite at all.
        #
        # The second check is the one a publishing run breaks. The throwaway
        # builder retypes each <head> from a literal, so a fix applied to all
        # 125 heads is correct on all 125 and absent from tomorrow's dispatch,
        # and a head that lost the nesting looks exactly like a head that
        # never had it. That is the 11-29 lesson; this is its guard.
        if name not in EXCEPTIONS["website_edge_exempt"]:
            _site_id = BASE + "#website"
            _stack, _blogs, _names_site = list(page_nodes), [], False
            while _stack:
                _o = _stack.pop()
                if isinstance(_o, dict):
                    if _o.get("@type") == "Blog":
                        _blogs.append(_o)
                    if _o.get("@id") == _site_id:
                        _names_site = True
                    _stack.extend(list(_o.values()))
                elif isinstance(_o, list):
                    _stack.extend(list(_o))
            if not _names_site:
                fail("website_node_absent",
                     f"{name}: graph never names {_site_id}")
            for _blog in _blogs:
                _part = _blog.get("isPartOf")
                _part = _part if isinstance(_part, dict) else {}
                if _part.get("@id") != _site_id:
                    fail("blog_not_in_website",
                         f"{name}: {_blog.get('@id', 'a Blog node')} does not "
                         f"say it is part of the site")
'''


def patch(anchor, new, label, apply):
    text = TARGET.read_text(encoding='utf-8')
    if new in text:
        return f'{label}: already applied'
    n = text.count(anchor)
    if n != 1:
        return f'{label}: ANCHOR COUNT {n} (expected 1) - skipped'
    out = text.replace(anchor, new, 1)
    compile(out, str(TARGET), 'exec')          # must still be valid Python
    if apply:
        TARGET.write_text(out, encoding='utf-8')
        return f'{label}: applied'
    return f'{label}: would apply'


if __name__ == '__main__':
    apply = '--apply' in sys.argv
    if not apply and '--check' not in sys.argv:
        print(__doc__)
        sys.exit(2)
    print(f"{'APPLY' if apply else 'CHECK'} mode\n")
    bad = 0
    for anchor, new, label in ((EXC_ANCHOR, EXC_NEW, 'EXCEPTIONS entry'),
                               (CHK_ANCHOR, CHK_NEW, 'the two checks')):
        res = patch(anchor, new, label, apply)
        if 'skipped' in res:
            bad += 1
        print('  ' + res)
    sys.exit(1 if bad else 0)
