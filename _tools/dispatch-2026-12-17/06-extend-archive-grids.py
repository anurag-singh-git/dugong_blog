#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Put the new dispatch at the head of every archive-shaped READ NEXT grid.

Folded into the daily pipeline on 2026-12-08. It was a pipeline step on
2026-12-04, fell out of the 12-05, 12-06 and 12-07 runs, and had to be run as
a repair from `_tools/seo-2026-12-07/08-extend-archive-grids.py`. The checker's
`readnext_archive_stale` fires the moment it is skipped, so from this run on it
is stage 06 rather than a thing somebody remembers.

Card copy is the copy the site already publishes for this dispatch in its topic
guide and author archive (`C.NAME` and `C.META_DESC`), so nothing editorial is
invented here. Formatting follows the archive grid, not the hub grid: dek on its
own line, `&nbsp;` in the date.

Idempotent: a grid that already names the slug is left alone.
Run with --apply to write; default is a dry run.
"""
import importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import content as C

APPLY = "--apply" in sys.argv
os.chdir(ROOT)

CARDS = [
    (C.SLUG + ".html", C.MINUTES, C.NAME, C.META_DESC,
     C.DATE_CARD.replace(" ", "&nbsp;")),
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
sc = importlib.util.module_from_spec(spec)
sys.argv = [a for a in sys.argv if a != "--apply"] + ["--import-only"]
try:
    spec.loader.exec_module(sc)
except SystemExit:
    pass
rendered = sc.classify()[0]
docs = {n: sc.jsonld(sc.read(n), n) for n in rendered}
published = {}
for name in rendered:
    for node in sc.nodes(docs[name]):
        if node.get("@type") in ("BlogPosting", "Article") and node.get("datePublished"):
            published[name] = node["datePublished"][:10]
            break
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
