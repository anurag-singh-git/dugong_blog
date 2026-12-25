# -*- coding: utf-8 -*-
"""One editorial inbound link, so the dispatch is not an orphan on day one.

The right neighbour is the dispatch on products that fall out of their shipping
profile: it owns the commonest single cause of a cart with no rate, and this one
owns what the customer sees when that happens and what it costs before anybody
notices. The clause goes into all three renditions of that page, because the md
twin and llms-full.txt carry the same prose and the checker compares the READING
callout's link set across them.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
os.chdir(ROOT)

PAGE = "how-to-catch-shopify-checkouts-with-no-shipping-rates-available.html"
BASE = "https://blog.dugong.live/"
NEIGHBOUR = "how-to-catch-shopify-products-in-the-wrong-shipping-profile"

HTML_OLD = """      <span class="callout-mark">&#9670; READING</span>
      <span>
        Two companion pieces if this one landed: <a
        href="how-to-fix-shopify-shipping-rates-that-ignore-product-dimensions.html">the
        shipping rate that ignores your box</a>, on the rate that is right in
        the settings and wrong for the parcel, and <a
        href="how-to-restrict-shopify-products-from-shipping-to-certain-states.html">the
        order from a state you cannot ship to</a>, on the other place where
        Shopify's unit of shipping and your unit of shipping do not match.
      </span>"""

HTML_NEW = """      <span class="callout-mark">&#9670; READING</span>
      <span>
        Three companion pieces if this one landed: <a
        href="how-to-fix-shopify-shipping-rates-that-ignore-product-dimensions.html">the
        shipping rate that ignores your box</a>, on the rate that is right in
        the settings and wrong for the parcel, <a
        href="how-to-restrict-shopify-products-from-shipping-to-certain-states.html">the
        order from a state you cannot ship to</a>, on the other place where
        Shopify's unit of shipping and your unit of shipping do not match, and
        <a href="%s">the checkout that
        offers no way to ship</a>, on what the customer is told when this
        profile has no rate for their address, and why nothing in your admin
        records that it happened.
      </span>""" % PAGE

MD_OLD = ("> **◆ READING** Two companion pieces if this one landed: "
          "[the shipping rate that ignores your box]"
          "(https://blog.dugong.live/how-to-fix-shopify-shipping-rates-that-ignore-product-dimensions.html), "
          "on the rate that is right in the settings and wrong for the parcel, and "
          "[the order from a state you cannot ship to]"
          "(https://blog.dugong.live/how-to-restrict-shopify-products-from-shipping-to-certain-states.html), "
          "on the other place where Shopify's unit of shipping and your unit of shipping do "
          "not match.")

MD_NEW = ("> **◆ READING** Three companion pieces if this one landed: "
          "[the shipping rate that ignores your box]"
          "(https://blog.dugong.live/how-to-fix-shopify-shipping-rates-that-ignore-product-dimensions.html), "
          "on the rate that is right in the settings and wrong for the parcel, "
          "[the order from a state you cannot ship to]"
          "(https://blog.dugong.live/how-to-restrict-shopify-products-from-shipping-to-certain-states.html), "
          "on the other place where Shopify's unit of shipping and your unit of shipping do "
          "not match, and [the checkout that offers no way to ship](%s%s), on what the "
          "customer is told when this profile has no rate for their address, and why nothing "
          "in your admin records that it happened." % (BASE, PAGE))


def edit(path, old, new, expect=1):
    s = open(path, encoding="utf-8").read()
    n = s.count(old)
    if n != expect:
        raise SystemExit("%s: anchor appears %d time(s), expected %d" % (path, n, expect))
    out = s.replace(old, new)
    open(path, "w", encoding="utf-8").write(out)
    print("  %s" % path)


edit(NEIGHBOUR + ".html", HTML_OLD, HTML_NEW)
edit("md/%s.md" % NEIGHBOUR, MD_OLD, MD_NEW)
edit("llms-full.txt", MD_OLD, MD_NEW)
print("inbound link written into three renditions")
