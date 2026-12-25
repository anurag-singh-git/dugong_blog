# -*- coding: utf-8 -*-
"""One editorial inbound link, so the dispatch is not an orphan on day one.

The right neighbour is the dispatch on refunding to store credit instead of
cash. That page is about deciding where a refund should go; this one is about
what happens after it has gone, when the record says done and the money has not
moved. They are the two halves of the same decision, and the store credit page
still carries a two-link callout, so this dispatch becomes its third clause.

The clause goes into all three renditions of that page, because the md twin and
llms-full.txt carry the same prose and the checker compares the READING
callout's link set across them.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
os.chdir(ROOT)

PAGE = "how-to-catch-shopify-refunds-that-never-reach-the-customer.html"
BASE = "https://blog.dugong.live/"
NEIGHBOUR = "how-to-refund-to-store-credit-on-shopify-instead-of-cash"

HTML_OLD = """Two companion pieces if this one landed: <a
        href="how-to-handle-price-adjustment-requests-on-shopify.html">the
        sale that starts the day after they buy</a>, on the other refund
        you still compute by hand, and <a
        href="how-to-spot-serial-returners-on-shopify.html">serial
        returners</a>, on the customer you should think twice about
        refunding at all."""

HTML_NEW = """Three companion pieces if this one landed: <a
        href="how-to-handle-price-adjustment-requests-on-shopify.html">the
        sale that starts the day after they buy</a>, on the other refund
        you still compute by hand, <a
        href="how-to-spot-serial-returners-on-shopify.html">serial
        returners</a>, on the customer you should think twice about
        refunding at all, and <a
        href="%s">the
        refund that never arrives</a>, on the money you have already sent
        and nobody can find.""" % PAGE

MD_OLD = ("> **\u25c6 READING** Two companion pieces if this one landed: "
          "[the sale that starts the day after they buy]"
          "(https://blog.dugong.live/how-to-handle-price-adjustment-requests-on-shopify.html), "
          "on the other refund you still compute by hand, and "
          "[serial returners]"
          "(https://blog.dugong.live/how-to-spot-serial-returners-on-shopify.html), "
          "on the customer you should think twice about refunding at all.")

MD_NEW = ("> **\u25c6 READING** Three companion pieces if this one landed: "
          "[the sale that starts the day after they buy]"
          "(https://blog.dugong.live/how-to-handle-price-adjustment-requests-on-shopify.html), "
          "on the other refund you still compute by hand, "
          "[serial returners]"
          "(https://blog.dugong.live/how-to-spot-serial-returners-on-shopify.html), "
          "on the customer you should think twice about refunding at all, and "
          "[the refund that never arrives](%s%s), on the money you have already sent "
          "and nobody can find." % (BASE, PAGE))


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
