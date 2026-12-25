# -*- coding: utf-8 -*-
"""One editorial inbound link, so the dispatch is not an orphan on day one.

The returns and exchanges dispatch is the right neighbour: it owns the
approval step Shopify does make you do by hand, one return at a time, and
this dispatch owns the one it never asks for, which is whether the person
sending the money back was allowed to send that much. The clause goes into
all three renditions of that page, because the md twin and llms-full.txt
carry the same prose and a clause written in one place is a drift of two.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
os.chdir(ROOT)

PAGE = "how-to-stop-staff-refunding-shopify-orders-without-approval.html"
BASE = "https://blog.dugong.live/"
NEIGHBOUR = "how-to-automate-returns-and-exchanges-on-shopify"

HTML_OLD = """<a
        href="how-to-handle-wrong-item-shipped-claims-on-shopify.html">the box
        that held the wrong thing</a>, on the return you cause yourself and
        cannot prove either way."""
HTML_NEW = """<a
        href="how-to-handle-wrong-item-shipped-claims-on-shopify.html">the box
        that held the wrong thing</a>, on the return you cause yourself and
        cannot prove either way, and <a href="%s">the refund nobody
        approved</a>, on who in your store is allowed to send the money back
        and for how much.""" % PAGE

MD_OLD = ("Also new: [the box that held the wrong thing]"
          "(https://blog.dugong.live/how-to-handle-wrong-item-shipped-claims-on-shopify.html), "
          "on the return you cause yourself and cannot prove either way.")
MD_NEW = ("Also new: [the box that held the wrong thing]"
          "(https://blog.dugong.live/how-to-handle-wrong-item-shipped-claims-on-shopify.html), "
          "on the return you cause yourself and cannot prove either way, and "
          "[the refund nobody approved](%s%s), on who in your store is allowed to send "
          "the money back and for how much." % (BASE, PAGE))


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
