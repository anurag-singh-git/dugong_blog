# -*- coding: utf-8 -*-
"""Wire the new dispatch into every index the site keeps.

Each of these lists is written at publication and never revisited, which is the
drift shape the checker's README keeps describing, so they are all written here
in one pass from one source rather than by hand in nine files.
"""
import importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
spec = importlib.util.spec_from_file_location("pagebuild",
        os.path.join(HERE, "01-build-page.py"))
pb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pb)
C, BASE, URL, PAGE = pb.C, pb.BASE, pb.URL, pb.PAGE
PREV = "how-to-catch-shopify-refunds-that-never-reach-the-customer.html"
PREVT = "How to catch Shopify refunds that never reach the customer"
os.chdir(ROOT)


def edit(path, pairs, count=1):
    s = open(path, encoding="utf-8").read()
    for old, new in pairs:
        if old not in s:
            raise SystemExit("%s: anchor not found: %r" % (path, old[:90]))
        s = s.replace(old, new, count)
    open(path, "w", encoding="utf-8").write(s)
    print("  %s" % path)


# ------------------------------------------------------------- sitemap.xml
print("sitemap.xml")
entry = ("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n"
         "    <changefreq>monthly</changefreq>\n    <priority>0.9</priority>\n  </url>\n"
         % (URL, C.DATE))
s = open("sitemap.xml", encoding="utf-8").read()
s = s.replace('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + entry, 1)
# pages this run touches get today's lastmod, so dateModified and lastmod agree
for page in ("", C.GUIDE_SLUG + ".html", "shopify-automation-questions.html",
             "priya-singh.html"):
    loc = BASE + page
    s = re.sub(r"(<loc>%s</loc>\s*<lastmod>)[0-9-]+(</lastmod>)" % re.escape(loc),
               r"\g<1>%s\g<2>" % C.DATE, s)
open("sitemap.xml", "w", encoding="utf-8").write(s)
print("  sitemap.xml")

# ----------------------------------------------------------------- feed.xml
print("feed.xml")
item = ("    <item>\n"
        "      <title>%s</title>\n"
        "      <link>%s</link>\n"
        "      <guid isPermaLink=\"true\">%s</guid>\n"
        "      <dc:creator>Priya Singh</dc:creator>\n"
        "      <category>Research</category>\n"
        "      <pubDate>Fri, 25 Dec 2026 06:30:00 +0000</pubDate>\n"
        "      <description>%s</description>\n"
        "    </item>\n\n" % (C.NAME, URL, URL, C.SUMMARY))
edit("feed.xml", [
    (re.search(r"<lastBuildDate>[^<]+</lastBuildDate>",
               open("feed.xml", encoding="utf-8").read()).group(0),
     "<lastBuildDate>Fri, 25 Dec 2026 06:35:00 +0000</lastBuildDate>"),
    ("    <item>\n      <title>%s" % PREVT, item +
     "    <item>\n      <title>%s" % PREVT),
])

# ----------------------------------------------------------------- llms.txt
print("llms.txt")
md_line = "- [%s](%smd/%s.md) %s, Priya Singh\n" % (C.NAME, BASE, C.SLUG, C.DATE)
full_line = "- [%s](%s) %s, Priya Singh\n" % (C.NAME, URL, C.DATE)
art_line = "- [%s](%s): %s\n" % (C.NAME, URL, C.SUMMARY)
prev_md = "- [%s](%smd/%s.md)" % (PREVT, BASE, PREV[:-5])
prev_full = "- [%s](%s%s)" % (PREVT, BASE, PREV)
# the three lists all carry the previous dispatch's line, so each insertion is
# scoped to its own "## " section rather than done by a bare replace, which on
# the first attempt put the Articles line into the Full index
lines = open("llms.txt", encoding="utf-8").read().split("\n")


def insert_in(section, anchor_prefix, line):
    start = lines.index("## " + section)
    for i in range(start, len(lines)):
        if lines[i].startswith(anchor_prefix):
            lines.insert(i, line.rstrip("\n"))
            return
    raise SystemExit("llms.txt: %s anchor not found" % section)


insert_in("Markdown versions", prev_md, md_line)
insert_in("Full index", prev_full, full_line)
insert_in("Articles", prev_full, art_line)
s = "\n".join(lines)
s = s.replace("(11 dispatches): Playbooks for the catalog itself: the translated pages",
              "(12 dispatches): Playbooks for the catalog itself: the active product "
              "that is not published to the channel it sells on, the translated pages", 1)
# llms.txt describes its own renditions in two more places, and
# rendition_self_description reads both against the tree: the question index
# line carries the question and dispatch totals, and the Full index line
# carries the dispatch count. Added to the stage on 2026-12-18 after both
# fired, which means no previous run was moving them.
s = s.replace("631 questions these 118 dispatches answer",
              "637 questions these 119 dispatches answer", 1)
s = s.replace("119 dispatches in one", "120 dispatches in one", 1)
s = s.replace("Author archive with all 118, newest first.",
              "Author archive with all 119, newest first.", 1)
s = s.replace("on all 129 pages that name it.", "on all 130 pages that name it.", 1)
open("llms.txt", "w", encoding="utf-8").write(s)
print("  llms.txt")

# ------------------------------------------------------------ llms-full.txt
print("llms-full.txt")
md_text = open(os.path.join("md", C.SLUG + ".md"), encoding="utf-8").read()
md_body = md_text.split("\n---\n", 1)[1]
# the full-text file is chunked on bare --- rules, so the md rendition's two
# internal separators would split one dispatch into three chunks; the blank
# line either side goes with the rule, or the heading after it ends up with
# two blank lines before it where every other heading has one
md_body = md_body.replace("\n\n---\n\n", "\n\n")
header = (
 "# %s\n\n"
 "URL: %s\n"
 "Dispatch: Nº %d\n"
 "Author: Priya Singh, Commerce Research, Dugong (%spriya-singh.html)\n"
 "Published: %s. Updated: %s\n"
 "Entities: %s\n"
 "Section anchors: %s\n"
 "Sources: %s\n"
 % (C.NAME, URL, C.ISSUE, BASE, C.DATE, C.DATE,
    "; ".join("%s (https://www.wikidata.org/wiki/%s)" % (n, q) for n, q, _w in C.ENTITIES),
    "; ".join(["%s (%s#%s)" % (h, URL, slug) for h, slug, _b in pb.sections]
              + ["Common questions (%s#faq-heading)" % URL,
                 "Read next (%s#related-heading)" % URL]),
    "; ".join("%s (%s)" % (n, u) for n, u in C.CITATIONS)))
segment = header + "\n" + pb.md_inline(C.DEK) + md_body
s = open("llms-full.txt", encoding="utf-8").read()
s = s.replace("Every one of the 119 is listed", "Every one of the 120 is listed", 1)
anchor = "# %s\n" % PREVT
s = s.replace(anchor, segment + "---\n\n" + anchor, 1)
open("llms-full.txt", "w", encoding="utf-8").write(s)
print("  llms-full.txt")

# ------------------------------------------------------------------ 404.html
print("404.html")
s = open("404.html", encoding="utf-8").read()
items = re.findall(r"    <li><a href=\"/[^\"]+\">[^<]+</a></li>\n", s)
block = "".join(items)
new_item = "    <li><a href=\"/%s\">%s</a></li>\n" % (PAGE, C.NAME)
s = s.replace(block, new_item + "".join(items[:9]), 1)
open("404.html", "w", encoding="utf-8").write(s)
print("  404.html")


# -------------------------------------------------------- JSON-LD utilities
def ld_blocks(text):
    return list(re.finditer(r'(<script type="application/ld\+json">\n)(.*?)(\n</script>)',
                            text, re.S))


def patch_ld(path, mutate):
    """Parse each JSON-LD block on the page, let `mutate` change it, write back."""
    import json
    s = open(path, encoding="utf-8").read()
    out, last, changed = [], 0, 0
    for m in ld_blocks(s):
        doc = json.loads(m.group(2))
        if mutate(doc):
            changed += 1
            body = json.dumps(doc, indent=2, ensure_ascii=False)
        else:
            body = m.group(2)
        out.append(s[last:m.start()] + m.group(1) + body + m.group(3))
        last = m.end()
    out.append(s[last:])
    if not changed:
        raise SystemExit("%s: no JSON-LD block matched" % path)
    open(path, "w", encoding="utf-8").write("".join(out))
    print("  %s (%d JSON-LD block(s))" % (path, changed))


def each_node(doc):
    stack = [doc]
    while stack:
        node = stack.pop()
        if isinstance(node, dict):
            yield node
            stack.extend(node.values())
        elif isinstance(node, list):
            stack.extend(node)


def prepend_itemlist(doc, holder_id):
    """Insert the new dispatch at position 1 of the ItemList on holder_id and renumber."""
    hit = False
    for node in each_node(doc):
        if node.get("@id") != holder_id:
            continue
        items = node.get("itemListElement")
        if not isinstance(items, list) or not items:
            continue
        if any(i.get("url") == URL for i in items if isinstance(i, dict)):
            return False
        items.insert(0, {"@type": "ListItem", "position": 1, "url": URL,
                         "name": C.NAME, "item": {"@id": URL + "#article"}})
        for i, item in enumerate(items, 1):
            item["position"] = i
        if "numberOfItems" in node:
            node["numberOfItems"] = len(items)
        hit = True
    return hit


HUB_CARD = (
 '<a href="%s" class="card">\n'
 '      <div class="card-body">\n'
 '        <div class="post-meta">\n'
 '          <span class="tag tag-research">research</span>\n'
 '          <span class="post-read">%d&nbsp;min</span>\n'
 '        </div>\n'
 '        <h3 class="card-title">%s</h3>\n'
 '        <p class="card-dek">%s</p>\n'
 '        <div class="card-foot">\n'
 '          <span class="card-date">%s</span>\n'
 '          <span class="card-author">P. Singh</span>\n'
 '        </div>\n      </div>\n    </a>\n' % (PAGE, C.MINUTES, C.NAME, C.META_DESC,
                                              C.DATE_CARD))

# --------------------------------------------------- topic guide (12 now)
print(C.GUIDE_SLUG + ".html")
guide = C.GUIDE_SLUG + ".html"
patch_ld(guide, lambda d: prepend_itemlist(d, BASE + guide + "#list"))
edit(guide, [
    ('<span style="color: var(--cream-dim);">11 DISPATCHES</span>',
     '<span style="color: var(--cream-dim);">12 DISPATCHES</span>'),
    ("JUN 17 &rarr; DEC 08 2026", "JUN 17 &rarr; DEC 25 2026"),
    ("&#9670; 11 DISPATCHES IN THIS GUIDE", "&#9670; 12 DISPATCHES IN THIS GUIDE"),
    ('<div class="related-grid hub-grid">\n', '<div class="related-grid hub-grid">\n' + HUB_CARD),
])

# --------------------------------------------------------- author archive
print("priya-singh.html")
patch_ld("priya-singh.html", lambda d: prepend_itemlist(d, BASE + "priya-singh.html#dispatches"))
s = open("priya-singh.html", encoding="utf-8").read()
s = s.replace("118 dispatches", "119 dispatches")
s = s.replace("118 DISPATCHES", "119 DISPATCHES")
s = s.replace("MAY 28 2026 &rarr; DEC 19 2026", "MAY 28 2026 &rarr; DEC 25 2026")
s = s.replace('<div class="related-grid hub-grid">\n',
              '<div class="related-grid hub-grid">\n' + HUB_CARD, 1)
open("priya-singh.html", "w", encoding="utf-8").write(s)
print("  priya-singh.html")

def add_questions(doc):
    """Insert this dispatch's six questions at the head of the question index."""
    hit = False
    for node in each_node(doc):
        if node.get("@id") != BASE + "shopify-automation-questions.html#questions":
            continue
        items = node.get("itemListElement")
        if not isinstance(items, list) or not items:
            continue
        if any(i.get("url", "").startswith(URL + "#faq") for i in items
               if isinstance(i, dict)):
            return False
        fresh = [{"@type": "ListItem", "position": i, "name": q,
                  "url": "%s#faq-%d" % (URL, i),
                  "item": {"@id": "%s#faq-%d" % (URL, i)}}
                 for i, (q, _a) in enumerate(C.FAQ, 1)]
        items[:0] = fresh
        for i, item in enumerate(items, 1):
            item["position"] = i
        if "numberOfItems" in node:
            node["numberOfItems"] = len(items)
        hit = True
    return hit


# ----------------------------------------------------------- question index
print("shopify-automation-questions.html")
qa = ('      <div class="qa-post">\n'
      '        <h3 class="qa-post-title"><a href="%s">%s</a></h3>\n'
      '      </div>\n'
      '      <ul class="qa-list">\n' % (PAGE, C.NAME))
for i, (q, _a) in enumerate(C.FAQ, 1):
    qa += '        <li><a href="%s#faq-%d">%s</a></li>\n' % (PAGE, i, q)
qa += "      </ul>\n"
patch_ld("shopify-automation-questions.html", lambda d: add_questions(d))
edit("shopify-automation-questions.html", [
    ("631 QUESTIONS", "637 QUESTIONS"),
    ("118 DISPATCHES", "119 DISPATCHES"),
    ("CATALOG AND STOREFRONT OPERATIONS &middot; 60 QUESTIONS",
     "CATALOG AND STOREFRONT OPERATIONS &middot; 66 QUESTIONS"),
    ('<p class="qa-guide-link"><a href="shopify-catalog-and-storefront-operations.html">'
     'Read the Shopify catalog and storefront operations guide &rarr;</a></p>\n',
     '<p class="qa-guide-link"><a href="shopify-catalog-and-storefront-operations.html">'
     'Read the Shopify catalog and storefront operations guide &rarr;</a></p>\n' + qa),
])


# ------------------------------ llms.txt: the three counts in the source note
# The counts live in the checker since the 2026-12-05 QA pass, and this
# dispatch adds fifteen references and thirteen previously uncited urls, every one
# of them fetched through WebFetch this run and checked against its own
# rel=canonical. CITATION_SWEEP_URLS and CITATION_SWEEP_DATE move with them.
print("llms.txt source note")
edit("llms.txt", [
    ("614 of the 629 references", "628 of the 643 references"),
    ("All 438 distinct cited urls", "All 449 distinct cited urls"),
    ("most recently on 2026-12-19", "most recently on 2026-12-25"),
])

# ---------------- the question index's sixth copy of its own dispatch count
# question_index_count_claim reads this phrase in six places: the visible dek,
# meta description, og and twitter descriptions, the CollectionPage node and
# the ItemList node. The 12-05 pipeline updated the masthead and the question
# totals and never this one.
print("shopify-automation-questions.html dispatch count")
edit("shopify-automation-questions.html",
     [("across 118 Dugong field dispatches", "across 119 Dugong field dispatches")], count=6)
