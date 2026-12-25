"""Set llms.txt's two unread corpus counts to what the tree says.

Idempotent by comparing against the value derived from the tree rather than by
a `new in text` test, which is the 11-24 lesson. Three consecutive runs report
the write once and then nothing.

Refuses to write unless llms.txt with both claim numbers masked is
byte-identical before and after, so nothing outside the two numbers can move.
"""
import importlib.util, re, sys, os

spec = importlib.util.spec_from_file_location("sc", "_tools/seo-check.py")
sc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sc)

rendered, _ = sc.classify()
SH = sc.SHOPIFY_WIKIDATA


def names_shopify(page):
    for node in sc.nodes(sc.jsonld(sc.read(page), page)):
        if not isinstance(node, dict):
            continue
        for prop in ("about", "mentions", "knowsAbout"):
            value = node.get(prop)
            for entry in (value if isinstance(value, list) else [value]):
                if isinstance(entry, dict) and entry.get("@id") == SH:
                    return True
    return False


entity_pages = sum(1 for page in rendered if names_shopify(page))

archive = {}
for page in rendered:
    for node in sc.nodes(sc.jsonld(sc.read(page), page)):
        if isinstance(node, dict) and node.get("@type") == "ItemList":
            items = node.get("itemListElement") or []
            archive[page] = node.get("numberOfItems", len(items))

before = sc.read("llms.txt")
text = before

text, n_entity = re.subn(
    r"(Shopify is %s on all )\d+( pages that name it)" % re.escape(SH),
    lambda m: "%s%d%s" % (m.group(1), entity_pages, m.group(2)),
    text)

n_author = 0
for page, count in sorted(archive.items()):
    url = sc.BASE + page
    pattern = (r"(\[[^\]]+\]\(%s\):[^\n]*?Author archive with all )\d+"
               % re.escape(url))
    text, hits = re.subn(
        pattern, lambda m: "%s%d" % (m.group(1), count), text)
    n_author += hits

mask = lambda s: re.sub(r"\d+", "N", s)
if mask(before) != mask(text):
    sys.exit("REFUSED: something other than a claim number moved")

if text != before:
    open("llms.txt", "w", encoding="utf-8").write(text)
    print("llms.txt written: %d entity claim(s), %d author archive claim(s)"
          % (n_entity, n_author))
else:
    print("llms.txt already current: 0 written")
print("  derived: %d pages name Shopify, archives %s"
      % (entity_pages, {k: v for k, v in sorted(archive.items())}))
