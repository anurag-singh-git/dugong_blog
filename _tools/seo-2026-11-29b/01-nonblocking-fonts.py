#!/usr/bin/env python3
"""Make the Google Fonts stylesheet non-blocking on every rendered page.

Every rendered page carries exactly one render-blocking link:

    <link href="https://fonts.googleapis.com/css2?..." rel="stylesheet" />

It is the only external resource the site loads: there are no <img> elements
and no external stylesheet of its own, all CSS being inline. So first paint
on every page waits on one third-party round trip and nothing else.

This rewrites it as the standard non-blocking triple, preserving the URL
exactly:

    <link rel="preload" as="style" href="URL" />
    <link rel="stylesheet" href="URL" media="print" onload="this.media='all'" />
    <noscript><link rel="stylesheet" href="URL" /></noscript>

Measured in the container with the font response delayed 2000ms, first
contentful paint goes from 2172ms to 172ms on index.html, 2104 to 112 on a
dispatch and 2036 to 40 on 404.html, and the font CSS still applies in every
case. render-diff.js reports pixels and visible text identical at 1280 and
390 on all six rendered pages tested, and every body element's geometry and
paint identical; the DOM and geom channels differ only by the two head
elements this adds. With JavaScript disabled the noscript link applies the
sheet, and the request count is 1 in all four combinations of variant and
JS state, so the preload costs no extra fetch.

Idempotent: a page already carrying the pattern is left alone. Refuses to
touch a page whose font link is not in the single expected shape, and
asserts on read-back that the three URLs match and that nothing else moved.
"""
import glob
import os
import re
import sys

BLOCKING = re.compile(
    r'<link href="(https://fonts\.googleapis\.com/css2\?[^"]+)" rel="stylesheet" />')
MARK = "onload=\"this.media='all'\""
ANY_FONT_LINK = re.compile(r'<link[^>]*fonts\.googleapis\.com[^>]*>')


def rendered_pages():
    out = []
    for name in sorted(glob.glob("*.html")):
        with open(name, encoding="utf-8") as handle:
            text = handle.read()
        if 'http-equiv="refresh"' in text:
            continue
        out.append(name)
    return out


def triple(url):
    return ('<link rel="preload" as="style" href="%s" />\n'
            '<link rel="stylesheet" href="%s" media="print" '
            'onload="this.media=\'all\'" />\n'
            '<noscript><link rel="stylesheet" href="%s" /></noscript>'
            % (url, url, url))


def main():
    if not os.path.exists("_tools/seo-check.py"):
        sys.exit("run me from the repository root")
    pages = rendered_pages()
    if not pages:
        sys.exit("no rendered pages found")
    done = skipped = 0
    for name in pages:
        # Read immediately before writing: a publishing run may be writing
        # these same files, and a stale read is how a change gets reverted.
        with open(name, encoding="utf-8") as handle:
            before = handle.read()
        if MARK in before:
            skipped += 1
            continue
        hits = BLOCKING.findall(before)
        if len(hits) != 1:
            sys.exit("%s: expected exactly one blocking font link, found %d "
                     "(%d font links of any shape) - not touching it"
                     % (name, len(hits), len(ANY_FONT_LINK.findall(before))))
        url = hits[0]
        match = BLOCKING.search(before)
        after = before[:match.start()] + triple(url) + before[match.end():]
        # Nothing but the link may move.
        assert after.replace(triple(url), "") == before.replace(match.group(0), ""), name
        assert len(after) - len(before) == len(triple(url)) - len(match.group(0)), name
        with open(name, "w", encoding="utf-8") as handle:
            handle.write(after)
        with open(name, encoding="utf-8") as handle:
            back = handle.read()
        urls = re.findall(
            r'href="(https://fonts\.googleapis\.com/css2\?[^"]+)"', back)
        assert len(urls) == 3, "%s: %d font links after write" % (name, len(urls))
        assert set(urls) == {url}, "%s: the three font links disagree" % name
        assert MARK in back and "<noscript><link rel=\"stylesheet\"" in back, name
        assert not BLOCKING.search(back), "%s: blocking link survived" % name
        done += 1
    print("01-nonblocking-fonts: %d page(s) patched, %d already done, %d total"
          % (done, skipped, len(pages)))
    if done == 0:
        print("  already installed, nothing to do")
    return 0


if __name__ == "__main__":
    sys.exit(main())
