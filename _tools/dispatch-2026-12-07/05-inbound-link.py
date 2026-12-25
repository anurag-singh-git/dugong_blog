# -*- coding: utf-8 -*-
"""One editorial inbound link, so the dispatch is not an orphan on day one.

The right neighbour is the dispatch on counts that move without anybody
touching them: it owns the drift, and this one owns the count you run to
measure it. The clause goes into all three renditions of that page, because
the md twin and llms-full.txt carry the same prose and the checker compares
the READING callout's link set across them.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
os.chdir(ROOT)

PAGE = "how-to-run-a-shopify-stock-count-that-explains-the-variance.html"
BASE = "https://blog.dugong.live/"
NEIGHBOUR = "how-to-stop-your-shopify-inventory-changing-by-itself"

HTML_OLD = """      <span class="callout-mark">&#9670; READING</span>
      <span>
        Two companion pieces if this one landed:
        <a href="how-to-sync-supplier-inventory-feeds-to-shopify.html">the
        supplier feed that zeroed your catalog</a>, on the
        loudest version of an outside hand on your counts, and
        <a href="how-to-prevent-overselling-on-shopify-across-channels.html">the
        overselling problem no one automates</a>, on what happens
        downstream once the number is wrong.
      </span>"""

HTML_NEW = """      <span class="callout-mark">&#9670; READING</span>
      <span>
        Three companion pieces if this one landed:
        <a href="how-to-sync-supplier-inventory-feeds-to-shopify.html">the
        supplier feed that zeroed your catalog</a>, on the
        loudest version of an outside hand on your counts,
        <a href="how-to-prevent-overselling-on-shopify-across-channels.html">the
        overselling problem no one automates</a>, on what happens
        downstream once the number is wrong, and
        <a href="%s">the count that
        only gives you a number</a>, on the stock take you run to
        measure the drift and the variance Shopify overwrites the
        moment you approve it.
      </span>""" % PAGE

MD_OLD = ("> **◆ READING** Two companion pieces if this one landed: "
          "[the supplier feed that zeroed your catalog]"
          "(https://blog.dugong.live/how-to-sync-supplier-inventory-feeds-to-shopify.html), "
          "on the loudest version of an outside hand on your counts, and "
          "[the overselling problem no one automates]"
          "(https://blog.dugong.live/how-to-prevent-overselling-on-shopify-across-channels.html), "
          "on what happens downstream once the number is wrong.")

MD_NEW = ("> **◆ READING** Three companion pieces if this one landed: "
          "[the supplier feed that zeroed your catalog]"
          "(https://blog.dugong.live/how-to-sync-supplier-inventory-feeds-to-shopify.html), "
          "on the loudest version of an outside hand on your counts, "
          "[the overselling problem no one automates]"
          "(https://blog.dugong.live/how-to-prevent-overselling-on-shopify-across-channels.html), "
          "on what happens downstream once the number is wrong, and "
          "[the count that only gives you a number](%s%s), on the stock take you run to "
          "measure the drift and the variance Shopify overwrites the moment you approve it."
          % (BASE, PAGE))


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
