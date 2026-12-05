#!/usr/bin/env python3
"""
05-refresh-question-index-date.py - 2026-11-24 SEO/GEO pass, writer 5 of 5.

Writer 01 changed two numbers a reader sees on
shopify-automation-questions.html: the dek now says 101 dispatches where it
said 88, and the body says 529 questions where it said 451. The 11-22 and
11-23 passes left `dateModified` alone after correcting structured data, on
the reasoning that an edit to a graph is not an edit to the page a reader
reads. That reasoning does not cover this page: the dek is visible prose and
the sentence in the body is visible prose, so the page a reader reads is
different today from the page they read yesterday.

The 11-23 report raised exactly this distinction and did not act on it. It is
acted on here, and only for the one page whose visible text moved: the two
author archives and the eight dispatches this pass touched gained only
structured data and keep their dates.

`dateModified` and the sitemap's `lastmod` move together, because
`lastmod_vs_datemodified` has required them to agree since 10-17 and a page
cannot have two freshness claims that disagree.

Idempotent: reports "nothing to do" when both already read today's date.
"""
import re
import sys

sys.dont_write_bytecode = True

PAGE = "shopify-automation-questions.html"
WHEN = "2026-11-24"


def main():
    text = open(PAGE, encoding="utf-8").read()
    sitemap = open("sitemap.xml", encoding="utf-8").read()

    found = re.findall(r'"dateModified": "([^"]*)"', text)
    if not found:
        print(f"FAIL: {PAGE} carries no dateModified")
        return 1

    entry = re.search(
        r"(<url>\s*<loc>https://blog\.dugong\.live/" + re.escape(PAGE)
        + r"</loc>\s*<lastmod>)([^<]*)(</lastmod>)",
        sitemap,
    )
    if not entry:
        print(f"FAIL: {PAGE} has no sitemap entry with a lastmod")
        return 1

    if all(value == WHEN for value in found) and entry.group(2) == WHEN:
        print(f"nothing to do: {PAGE} and its sitemap entry already read {WHEN}")
        return 0

    print(f"  {PAGE}: dateModified {found} -> {WHEN}")
    print(f"  sitemap.xml: lastmod {entry.group(2)} -> {WHEN}")

    out = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{WHEN}"', text)
    smout = sitemap[: entry.start(2)] + WHEN + sitemap[entry.end(2):]

    back = re.findall(r'"dateModified": "([^"]*)"', out)
    if any(value != WHEN for value in back):
        print(f"FAIL: read-back got {back}")
        return 1
    if smout.count(WHEN) != sitemap.count(WHEN) + 1:
        print("FAIL: the sitemap edit moved more than one lastmod")
        return 1

    open(PAGE, "w", encoding="utf-8").write(out)
    open("sitemap.xml", "w", encoding="utf-8").write(smout)
    print(f"both freshness claims now read {WHEN}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
