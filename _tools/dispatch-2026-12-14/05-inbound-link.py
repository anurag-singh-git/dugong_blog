# -*- coding: utf-8 -*-
"""One editorial inbound link, so the dispatch is not an orphan on day one.

The right neighbour is the dispatch on gift card delivery: it owns the same
product from the other end, the code that should reach the buyer, and already
mentions the risk hold that keeps a code from going out. This one owns what
happens when the hold does not fire. The clause goes into all three renditions
of that page, because the md twin and llms-full.txt carry the same prose and the
checker compares the READING callout's link set across them.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
os.chdir(ROOT)

PAGE = "how-to-stop-gift-card-fraud-on-shopify.html"
BASE = "https://blog.dugong.live/"
NEIGHBOUR = "how-to-automate-gift-card-delivery-and-reminders-on-shopify"

HTML_OLD = """        Two companion pieces if this one landed:
        <a href="how-to-handle-high-risk-orders-on-shopify.html">the
        high-risk flag that makes you guess</a>, on the risk
        analysis that quietly holds gift cards, and
        <a href="how-to-stop-card-testing-attacks-on-shopify.html">the
        card-testing attack that floods your store</a>, on why
        fraud tools watch gift cards so closely in the first
        place."""

HTML_NEW = """        Three companion pieces if this one landed:
        <a href="how-to-handle-high-risk-orders-on-shopify.html">the
        high-risk flag that makes you guess</a>, on the risk
        analysis that quietly holds gift cards,
        <a href="how-to-stop-card-testing-attacks-on-shopify.html">the
        card-testing attack that floods your store</a>, on why
        fraud tools watch gift cards so closely in the first
        place, and <a href="%s">the gift
        card spent before the chargeback lands</a>, on the fraud
        that buys a card with a stolen card and empties it before
        anybody opens the admin.""" % PAGE

MD_OLD = ("> **\u25c6 READING** Two companion pieces if this one landed: "
          "[the high-risk flag that makes you guess]"
          "(https://blog.dugong.live/how-to-handle-high-risk-orders-on-shopify.html), "
          "on the risk analysis that quietly holds gift cards, and "
          "[the card-testing attack that floods your store]"
          "(https://blog.dugong.live/how-to-stop-card-testing-attacks-on-shopify.html), "
          "on why fraud tools watch gift cards so closely in the first place.")

MD_NEW = ("> **\u25c6 READING** Three companion pieces if this one landed: "
          "[the high-risk flag that makes you guess]"
          "(https://blog.dugong.live/how-to-handle-high-risk-orders-on-shopify.html), "
          "on the risk analysis that quietly holds gift cards, "
          "[the card-testing attack that floods your store]"
          "(https://blog.dugong.live/how-to-stop-card-testing-attacks-on-shopify.html), "
          "on why fraud tools watch gift cards so closely in the first place, and "
          "[the gift card spent before the chargeback lands](%s%s), on the fraud that buys "
          "a card with a stolen card and empties it before anybody opens the admin."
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
