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

PAGE = "how-to-catch-shopify-translations-that-go-stale-after-a-product-edit.html"
BASE = "https://blog.dugong.live/"
NEIGHBOUR = "how-to-generate-shopify-product-descriptions-with-ai"

HTML_OLD = """      <span class="callout-mark">◆ READING</span>
      <span>
        If this resonates, two companion pieces: our dispatch on
        <a href="how-to-bulk-edit-meta-descriptions-on-shopify.html">the meta
        description you write one at a time</a>, the same on-page SEO chore at the
        snippet level, and the field study on
        <a href="best-shopify-automations-to-set-up.html">the Shopify
        automations no one builds</a>, where writing copy at scale is a headline
        example of effort spent on the easy half of the work.
      </span>"""

HTML_NEW = """      <span class="callout-mark">◆ READING</span>
      <span>
        If this resonates, three companion pieces: our dispatch on
        <a href="how-to-bulk-edit-meta-descriptions-on-shopify.html">the meta
        description you write one at a time</a>, the same on-page SEO chore at the
        snippet level, the field study on
        <a href="best-shopify-automations-to-set-up.html">the Shopify
        automations no one builds</a>, where writing copy at scale is a headline
        example of effort spent on the easy half of the work, and
        <a href="%s">the translation still
        selling last month&rsquo;s product</a>, on what happens to every
        translated copy of this description the next time you edit it.
      </span>""" % PAGE

MD_OLD = ("> **◆ READING** If this resonates, two companion pieces: our dispatch on "
          "[the meta description you write one at a time]"
          "(https://blog.dugong.live/how-to-bulk-edit-meta-descriptions-on-shopify.html), "
          "the same on-page SEO chore at the snippet level, and the field study on "
          "[the Shopify automations no one builds]"
          "(https://blog.dugong.live/best-shopify-automations-to-set-up.html), where writing "
          "copy at scale is a headline example of effort spent on the easy half of the work.")

MD_NEW = ("> **◆ READING** If this resonates, three companion pieces: our dispatch on "
          "[the meta description you write one at a time]"
          "(https://blog.dugong.live/how-to-bulk-edit-meta-descriptions-on-shopify.html), "
          "the same on-page SEO chore at the snippet level, the field study on "
          "[the Shopify automations no one builds]"
          "(https://blog.dugong.live/best-shopify-automations-to-set-up.html), where writing "
          "copy at scale is a headline example of effort spent on the easy half of the work, "
          "and [the translation still selling last month’s product](%s%s), on what happens "
          "to every translated copy of this description the next time you edit it."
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
