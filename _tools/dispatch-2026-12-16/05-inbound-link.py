# -*- coding: utf-8 -*-
"""One editorial inbound link, so the dispatch is not an orphan on day one.

The right neighbour is the dispatch on products with no cost per item: it owns
the blank field that drops a sale out of the profit report, and this one owns
the field that is filled in with a number nobody updated after the freight
invoice arrived. The clause goes into all three renditions of that page,
because the md twin and llms-full.txt carry the same prose and the checker
compares the READING callout's link set across them.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
os.chdir(ROOT)

PAGE = "how-to-get-landed-cost-into-shopify-cost-per-item.html"
BASE = "https://blog.dugong.live/"
NEIGHBOUR = "how-to-find-shopify-products-with-no-cost-per-item"

HTML_OLD = """        Two companion pieces if this one landed: <a
        href="how-to-bulk-edit-product-prices-on-shopify.html">the price
        change you make one product at a time</a>, on the other half of the
        margin equation, and <a
        href="how-to-automatically-clear-dead-stock-on-shopify.html">the dead
        stock your dashboard never mentions</a>, on the stock whose value you
        are being quietest about."""

HTML_NEW = """        Three companion pieces if this one landed: <a
        href="how-to-bulk-edit-product-prices-on-shopify.html">the price
        change you make one product at a time</a>, on the other half of the
        margin equation, <a
        href="how-to-automatically-clear-dead-stock-on-shopify.html">the dead
        stock your dashboard never mentions</a>, on the stock whose value you
        are being quietest about, and <a
        href="%s">the freight that never reaches your
        margin</a>, on the cost that is filled in and wrong because the
        shipping invoice never reached it.""" % PAGE

MD_OLD = ("> **◆ READING** Two companion pieces if this one landed: "
          "[the price change you make one product at a time]"
          "(https://blog.dugong.live/how-to-bulk-edit-product-prices-on-shopify.html), "
          "on the other half of the margin equation, and "
          "[the dead stock your dashboard never mentions]"
          "(https://blog.dugong.live/how-to-automatically-clear-dead-stock-on-shopify.html), "
          "on the stock whose value you are being quietest about.")

MD_NEW = ("> **◆ READING** Three companion pieces if this one landed: "
          "[the price change you make one product at a time]"
          "(https://blog.dugong.live/how-to-bulk-edit-product-prices-on-shopify.html), "
          "on the other half of the margin equation, "
          "[the dead stock your dashboard never mentions]"
          "(https://blog.dugong.live/how-to-automatically-clear-dead-stock-on-shopify.html), "
          "on the stock whose value you are being quietest about, and "
          "[the freight that never reaches your margin](%s%s), on the cost that is filled in "
          "and wrong because the shipping invoice never reached it."
          % (BASE, PAGE))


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
