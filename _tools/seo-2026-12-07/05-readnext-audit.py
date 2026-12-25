#!/usr/bin/env python3
"""Run the 2026-10-21 archive-shaped READ NEXT check with a tolerant section
pattern. The live check matches `<section class="related">`; every page writes
`<section class="related" aria-labelledby="...">`, so it read 0 of 111.
"""
import importlib.util, os, re
spec = importlib.util.spec_from_file_location("sc", "_tools/seo-check.py")
sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)

rendered = sc.classify()[0]
docs = {n: sc.jsonld(sc.read(n), n) for n in rendered}

published = {}
for name in rendered:
    for node in sc.nodes(docs[name]):
        if node.get("@type") in ("BlogPosting", "Article") and node.get("datePublished"):
            published[name] = node["datePublished"][:10]
            break

collection_pages = {
    name for name in rendered
    if any(node.get("@type") in ("CollectionPage", "ProfilePage")
           for node in sc.nodes(docs[name]))
} | {"index.html", "404.html"}

SEC = re.compile(r'<section[^>]*\bclass="related"[^>]*>')
considered = parsed = archive = 0
fails = []
for name in rendered:
    if name in collection_pages:
        continue
    considered += 1
    text = sc.read(name)
    m = SEC.search(text)
    if not m:
        continue
    parsed += 1
    start = m.start()
    section = text[start:text.find("</section>", start)]
    hrefs = re.findall(r'<a href="([a-z0-9\-]+\.html)" class="card"', section)
    dates = [published.get(h) for h in hrefs]
    if len(hrefs) < 10 or any(d is None for d in dates):
        continue
    run = 1
    while run < len(dates) and dates[run] <= dates[run - 1]:
        run += 1
    if run < 6:
        continue
    archive += 1
    stale = sorted((d, h) for h, d in published.items()
                   if h != name and h not in hrefs and d > dates[0])
    if stale:
        fails.append((name, dates[0], len(stale), stale[-1][1]))

print(f"considered {considered}, section parsed {parsed}, archive-shaped {archive}")
print(f"readnext_archive_stale: {len(fails)}")
for n, newest, cnt, eg in sorted(fails, key=lambda r: -r[2])[:20]:
    print(f"   {n}: newest card {newest}, missing {cnt} newer, e.g. {eg}")
