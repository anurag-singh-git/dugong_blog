# -*- coding: utf-8 -*-
"""One editorial inbound link, so the dispatch is not an orphan on day one.

The right neighbour is the dispatch on orders stuck in transit. It owns the
detection half of this story, the stall between scans, and its own meta
description already promises a playbook that "beats the claim window" while the
page itself spends two sentences on the windows and never says where a claim is
filed or what it needs. This dispatch is the other half, so the callout there
now names it.

The clause goes into all three renditions of that page, because the md twin and
llms-full.txt carry the same prose and the checker compares the READING
callout's link set across them.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
os.chdir(ROOT)

PAGE = "how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html"
BASE = "https://blog.dugong.live/"
NEIGHBOUR = "how-to-catch-shopify-orders-stuck-in-transit"

HTML_OLD = """        Two companion pieces if this one landed:
        <a href="how-to-reduce-where-is-my-order-wismo-tickets-on-shopify.html">the
        where-is-my-order tickets that eat your afternoon</a>, on
        answering the question before it gets asked, and
        <a href="how-to-handle-delivered-but-not-received-claims-on-shopify.html">the
        package that says delivered but never arrived</a>, on the
        silence that starts after the last scan instead of between
        scans."""

HTML_NEW = """        Three companion pieces if this one landed:
        <a href="how-to-reduce-where-is-my-order-wismo-tickets-on-shopify.html">the
        where-is-my-order tickets that eat your afternoon</a>, on
        answering the question before it gets asked,
        <a href="how-to-handle-delivered-but-not-received-claims-on-shopify.html">the
        package that says delivered but never arrived</a>, on the
        silence that starts after the last scan instead of between
        scans, and
        <a href="%s">the
        lost parcel nobody claims for</a>, on getting the money back
        from the carrier once the stall turns out to be permanent.""" % PAGE

MD_OLD = ("> **\u25c6 READING** Two companion pieces if this one landed: "
          "[the where-is-my-order tickets that eat your afternoon]"
          "(https://blog.dugong.live/how-to-reduce-where-is-my-order-wismo-tickets-on-shopify.html), "
          "on answering the question before it gets asked, and "
          "[the package that says delivered but never arrived]"
          "(https://blog.dugong.live/how-to-handle-delivered-but-not-received-claims-on-shopify.html), "
          "on the silence that starts after the last scan instead of between scans.")

MD_NEW = ("> **\u25c6 READING** Three companion pieces if this one landed: "
          "[the where-is-my-order tickets that eat your afternoon]"
          "(https://blog.dugong.live/how-to-reduce-where-is-my-order-wismo-tickets-on-shopify.html), "
          "on answering the question before it gets asked, "
          "[the package that says delivered but never arrived]"
          "(https://blog.dugong.live/how-to-handle-delivered-but-not-received-claims-on-shopify.html), "
          "on the silence that starts after the last scan instead of between scans, and "
          "[the lost parcel nobody claims for](%s%s), on getting the money back from the "
          "carrier once the stall turns out to be permanent." % (BASE, PAGE))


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
