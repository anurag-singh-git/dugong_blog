# -*- coding: utf-8 -*-
"""One editorial inbound link, so the dispatch is not an orphan on day one.

The right neighbour is the dispatch on B2B prices dropping during a sale. Both
pages are about the same object, a PriceList attached to a catalog, deciding a
price that nobody in the business chose: there it is a wholesale price being
discounted twice, here it is a market price being converted into a number no
person would have typed. That page still carries a two-link callout, so this
dispatch becomes its third clause.

The clause goes into all three renditions of that page, because the md twin and
llms-full.txt carry the same prose and the checker compares the READING
callout's link set across them.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
os.chdir(ROOT)

PAGE = "how-to-fix-shopify-markets-prices-that-convert-badly.html"
BASE = "https://blog.dugong.live/"
NEIGHBOUR = "how-to-stop-shopify-b2b-prices-dropping-when-you-run-a-sale"

HTML_OLD = """        Two companion pieces if this one landed:
        <a href="how-to-stop-discount-codes-applying-to-sale-items-on-shopify.html">the
        discount code that double-dips your sale</a>, on the
        same stacking problem one layer down, and
        <a href="how-to-make-shopify-wholesale-customers-tax-exempt.html">the
        certificate nobody checks</a>, on the other wholesale
        detail that quietly costs money."""

HTML_NEW = """        Three companion pieces if this one landed:
        <a href="how-to-stop-discount-codes-applying-to-sale-items-on-shopify.html">the
        discount code that double-dips your sale</a>, on the
        same stacking problem one layer down,
        <a href="how-to-make-shopify-wholesale-customers-tax-exempt.html">the
        certificate nobody checks</a>, on the other wholesale
        detail that quietly costs money, and
        <a href="%s">the
        price that converts into 701</a>, on the other catalog whose
        prices nobody in your business chose.""" % PAGE

MD_OLD = ("> **\u25c6 READING** Two companion pieces if this one landed: "
          "[the discount code that double-dips your sale]"
          "(https://blog.dugong.live/how-to-stop-discount-codes-applying-to-sale-items-on-shopify.html), "
          "on the same stacking problem one layer down, and "
          "[the certificate nobody checks]"
          "(https://blog.dugong.live/how-to-make-shopify-wholesale-customers-tax-exempt.html), "
          "on the other wholesale detail that quietly costs money.")

MD_NEW = ("> **\u25c6 READING** Three companion pieces if this one landed: "
          "[the discount code that double-dips your sale]"
          "(https://blog.dugong.live/how-to-stop-discount-codes-applying-to-sale-items-on-shopify.html), "
          "on the same stacking problem one layer down, "
          "[the certificate nobody checks]"
          "(https://blog.dugong.live/how-to-make-shopify-wholesale-customers-tax-exempt.html), "
          "on the other wholesale detail that quietly costs money, and "
          "[the price that converts into 701](%s%s), on the other catalog whose prices "
          "nobody in your business chose." % (BASE, PAGE))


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
