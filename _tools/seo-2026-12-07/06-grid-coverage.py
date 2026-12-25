#!/usr/bin/env python3
"""How many READ NEXT grids list each dispatch, and which grids are archive-shaped."""
import importlib.util, re, collections
spec = importlib.util.spec_from_file_location("sc", "_tools/seo-check.py")
sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)
rendered = sc.classify()[0]
docs = {n: sc.jsonld(sc.read(n), n) for n in rendered}
published = {}
for name in rendered:
    for node in sc.nodes(docs[name]):
        if node.get("@type") in ("BlogPosting", "Article") and node.get("datePublished"):
            published[name] = node["datePublished"][:10]; break
collection = {n for n in rendered if any(x.get("@type") in ("CollectionPage","ProfilePage") for x in sc.nodes(docs[n]))} | {"index.html","404.html"}
SEC = re.compile(r'<section[^>]*\bclass="related"[^>]*>')

inbound = collections.Counter()
archive_pages, cardcounts = [], {}
for name in rendered:
    if name in collection: continue
    text = sc.read(name)
    m = SEC.search(text)
    if not m: continue
    sec = text[m.start():text.find("</section>", m.start())]
    hrefs = re.findall(r'<a href="([a-z0-9\-]+\.html)" class="card"', sec)
    cardcounts[name] = len(hrefs)
    for h in hrefs: inbound[h] += 1
    dates = [published.get(h) for h in hrefs]
    if len(hrefs) < 10 or any(d is None for d in dates): continue
    run = 1
    while run < len(dates) and dates[run] <= dates[run-1]: run += 1
    if run >= 6: archive_pages.append((name, len(hrefs), dates[0], run))

print(f"archive-shaped grids: {len(archive_pages)}")
print("card counts seen:", sorted(collections.Counter(cardcounts.values()).items())[:12])
print("\nleast-linked dispatches (grid inbound count, newest first):")
for n, d in sorted(published.items(), key=lambda kv: kv[1], reverse=True)[:14]:
    print(f"   {d}  {inbound[n]:>3} grids  {n}")
print("\ninbound distribution:", sorted(collections.Counter(inbound[n] for n in published).items())[:14])
print("\nnewest archive card dates:", sorted(collections.Counter(a[2] for a in archive_pages).items(), reverse=True)[:8])
