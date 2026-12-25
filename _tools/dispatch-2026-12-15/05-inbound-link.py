# -*- coding: utf-8 -*-
"""One editorial inbound link, so the dispatch is not an orphan on day one.

The right neighbour is the dispatch on the half of the order that never ships:
it owns the split order where the remainder stalls, and this one owns the split
order where every parcel arrives and the telling is what fails. The clause goes
into all three renditions of that page, because the md twin and llms-full.txt
carry the same prose and the checker compares the READING callout's link set
across them.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
os.chdir(ROOT)

PAGE = "how-to-stop-multiple-shipping-confirmation-emails-on-shopify.html"
BASE = "https://blog.dugong.live/"
NEIGHBOUR = "how-to-catch-shopify-orders-where-half-the-order-never-ships"

HTML_OLD = """        Two companion pieces if this one landed:
        <a href="how-to-catch-shopify-orders-that-never-sync-to-shipstation.html">The order your warehouse never heard about</a>,
        on orders that never reach the 3PL at all, and
        <a href="how-to-set-up-pre-orders-on-shopify-without-holding-in-stock-items.html">The preorder that holds your order hostage</a>,
        on splitting the wait from the ship on purpose."""

HTML_NEW = """        Three companion pieces if this one landed:
        <a href="how-to-catch-shopify-orders-that-never-sync-to-shipstation.html">The order your warehouse never heard about</a>,
        on orders that never reach the 3PL at all,
        <a href="how-to-set-up-pre-orders-on-shopify-without-holding-in-stock-items.html">The preorder that holds your order hostage</a>,
        on splitting the wait from the ship on purpose, and
        <a href="%s">the one order that ships in four emails</a>,
        on the split where every parcel does arrive and each
        shipping confirmation still reads as a short
        shipment.""" % PAGE

MD_OLD = ("> **◆ READING** Two companion pieces if this one landed: "
          "[The order your warehouse never heard about]"
          "(https://blog.dugong.live/how-to-catch-shopify-orders-that-never-sync-to-shipstation.html), "
          "on orders that never reach the 3PL at all, and "
          "[The preorder that holds your order hostage]"
          "(https://blog.dugong.live/how-to-set-up-pre-orders-on-shopify-without-holding-in-stock-items.html), "
          "on splitting the wait from the ship on purpose.")

MD_NEW = ("> **◆ READING** Three companion pieces if this one landed: "
          "[The order your warehouse never heard about]"
          "(https://blog.dugong.live/how-to-catch-shopify-orders-that-never-sync-to-shipstation.html), "
          "on orders that never reach the 3PL at all, "
          "[The preorder that holds your order hostage]"
          "(https://blog.dugong.live/how-to-set-up-pre-orders-on-shopify-without-holding-in-stock-items.html), "
          "on splitting the wait from the ship on purpose, and "
          "[the one order that ships in four emails](%s%s), on the split where every parcel "
          "does arrive and each shipping confirmation still reads as a short shipment."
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
