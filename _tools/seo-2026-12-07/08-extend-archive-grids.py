#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extend every archive-shaped READ NEXT grid with the three dispatches that
are in none of them.

Why this is needed: the publishing pipeline's "extend the 74 archive-shaped
grids" step ran on 2026-12-04 (`blog-run-2026-12-04.md`, "74 archive-shaped
READ NEXT grids extended with the new dispatch at the head") and is absent from
the 12-05, 12-06 and 12-07 pipelines. Nos 155, 156 and 157 are therefore in
zero grids where every other dispatch is in 34 to 75.

Why nothing caught it: the 10-21 check matches the literal
`<section class="related">`, and the 11-18 accessibility pass added
`aria-labelledby` to that tag on every page. The check has read 0 of 111
dispatches since. 07-attribute-brittleness-sweep.py counts the class.

Card copy is the copy the site already publishes for these three in their
topic guide and author archive (`C.NAME` and `C.META_DESC` from each run's
content.py). Nothing editorial is invented here. Formatting follows the
archive grid rather than the hub grid: dek on its own line, `&nbsp;` in the
date, which is what the other 74 cards in each grid do.

Idempotent: a grid that already names a slug is left alone, per the 11-24
lesson that a replacement containing its own search text appends twice.

Dates are not moved, following the 11-22, 11-23, 11-25 and 12-04 precedent
that a structural or navigational repair is not an editorial modification.
Run with --apply to write; default is a dry run.
"""
import importlib.util, os, re, sys

APPLY = "--apply" in sys.argv

CARDS = [
    # newest first: these go in at the head, ahead of the 2026-12-04 card
    ("how-to-run-a-shopify-stock-count-that-explains-the-variance.html", 11,
     "How to run a Shopify stock count that explains the variance",
     "Approve a Shopify stock count and the variance is gone: no undo, no "
     "export, no cause. The AI playbook that explains the gap before you "
     "write it off.", "DEC&nbsp;7"),
    ("how-to-stop-staff-refunding-shopify-orders-without-approval.html", 10,
     "How to stop staff refunding Shopify orders without approval",
     "Shopify's refund permission is on or off. No amount cap, no approval "
     "step, no export. The AI playbook that moves the refund button behind a "
     "policy.", "DEC&nbsp;6"),
    ("how-to-catch-shopify-orders-that-miss-their-fulfill-by-date.html", 12,
     "How to catch Shopify orders that blow past their fulfill by date",
     "Shopify works out your Fulfill by date, prints it on the order, then "
     "never mentions it again. No filter, no trigger. The AI playbook that "
     "runs the clock.", "DEC&nbsp;5"),
]

TEMPLATE = (
    '<a href="%s" class="card">\n'
    '      <div class="card-body">\n'
    '        <div class="post-meta">\n'
    '          <span class="tag tag-research">research</span>\n'
    '          <span class="post-read">%d&nbsp;min</span>\n'
    '        </div>\n'
    '        <h3 class="card-title">%s</h3>\n'
    '        <p class="card-dek">\n          %s\n        </p>\n'
    '        <div class="card-foot">\n'
    '          <span class="card-date">%s</span>\n'
    '          <span class="card-author">P. Singh</span>\n'
    '        </div>\n      </div>\n    </a>\n\n'
)

spec = importlib.util.spec_from_file_location("sc", "_tools/seo-check.py")
sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)
rendered = sc.classify()[0]
docs = {n: sc.jsonld(sc.read(n), n) for n in rendered}
published = {}
for name in rendered:
    for node in sc.nodes(docs[name]):
        if node.get("@type") in ("BlogPosting", "Article") and node.get("datePublished"):
            published[name] = node["datePublished"][:10]; break
collection = {n for n in rendered
              if any(x.get("@type") in ("CollectionPage", "ProfilePage")
                     for x in sc.nodes(docs[n]))} | {"index.html", "404.html"}

SEC = re.compile(r'<section[^>]*\bclass="related"[^>]*>')
GRID = '<div class="related-grid">\n'

touched = skipped = 0
for name in sorted(rendered):
    if name in collection:
        continue
    text = sc.read(name)
    m = SEC.search(text)
    if not m:
        continue
    end = text.find("</section>", m.start())
    section = text[m.start():end]
    hrefs = re.findall(r'<a href="([a-z0-9\-]+\.html)" class="card"', section)
    dates = [published.get(h) for h in hrefs]
    if len(hrefs) < 10 or any(d is None for d in dates):
        continue
    run = 1
    while run < len(dates) and dates[run] <= dates[run - 1]:
        run += 1
    if run < 6:
        continue                      # curated grid, not the archive
    want = [c for c in CARDS if c[0] not in hrefs and c[0] != name]
    if not want:
        skipped += 1
        continue
    block = "".join(TEMPLATE % c for c in want)
    head = text[:m.start()]
    tail = text[m.start():]
    if GRID not in tail:
        print("  !! %s: no `%s` anchor inside the section" % (name, GRID.strip()))
        continue
    tail = tail.replace(GRID, GRID + block, 1)
    if APPLY:
        open(name, "w", encoding="utf-8").write(head + tail)
    touched += 1

print("archive grids extended: %d  (already current: %d)" % (touched, skipped))
print("mode:", "APPLIED" if APPLY else "dry run")
