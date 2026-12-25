# -*- coding: utf-8 -*-
"""One editorial inbound link, so the dispatch is not an orphan on day one.

The right neighbour is the dispatch on scheduling product publishing. That page
is about getting a product published at the moment you chose; this one is about
a product that was published and stopped being visible with nobody choosing
anything. They are the two halves of the same switch, and that page's READING
callout already closes with an "Also worth reading" sentence carrying one link,
so this dispatch becomes its second.

The clause goes into all three renditions of that page, because the md twin and
llms-full.txt carry the same prose and the checker compares the READING
callout's link set across them.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
os.chdir(ROOT)

PAGE = "how-to-catch-shopify-products-active-but-not-showing-on-your-store.html"
BASE = "https://blog.dugong.live/"
NEIGHBOUR = "how-to-schedule-product-publishing-on-shopify"

HTML_OLD = """        Also worth reading: <a href="how-to-put-your-shopify-store-on-vacation-mode-without-losing-sales.html">the vacation your store won't let you take</a>,
        on scheduling the whole storefront down and back up without losing the orders in between."""

HTML_NEW = """        Also worth reading: <a href="how-to-put-your-shopify-store-on-vacation-mode-without-losing-sales.html">the vacation your store won't let you take</a>,
        on scheduling the whole storefront down and back up without losing the orders in between,
        and <a href="%s">the product that quietly left your store</a>, on the one that was
        published on time and stopped being visible with nobody scheduling anything.""" % PAGE

MD_OLD = ("Also worth reading: [the vacation your store won't let you take]"
          "(https://blog.dugong.live/how-to-put-your-shopify-store-on-vacation-mode-without-losing-sales.html), "
          "on scheduling the whole storefront down and back up without losing the orders "
          "in between.")

MD_NEW = ("Also worth reading: [the vacation your store won't let you take]"
          "(https://blog.dugong.live/how-to-put-your-shopify-store-on-vacation-mode-without-losing-sales.html), "
          "on scheduling the whole storefront down and back up without losing the orders "
          "in between, and [the product that quietly left your store](%s%s), on the one "
          "that was published on time and stopped being visible with nobody scheduling "
          "anything." % (BASE, PAGE))


def edit(path, old, new, expect=1):
    s = open(path, encoding="utf-8").read()
    n = s.count(old)
    if n != expect:
        raise SystemExit("%s: anchor appears %d time(s), expected %d" % (path, n, expect))
    open(path, "w", encoding="utf-8").write(s.replace(old, new))
    print("  %s" % path)


edit(NEIGHBOUR + ".html", HTML_OLD, HTML_NEW)
edit("md/%s.md" % NEIGHBOUR, MD_OLD, MD_NEW)
edit("llms-full.txt", MD_OLD, MD_NEW)
print("inbound link written into three renditions")
