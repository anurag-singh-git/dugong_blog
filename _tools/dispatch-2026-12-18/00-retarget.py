# -*- coding: utf-8 -*-
"""Retarget the copied-forward pipeline scripts at dispatch Nº 164.

03, 04 and 05 each carry the previous dispatch's slug, title, dates and the
site-wide counts that run changed. They are copied forward every day, so each
one is edited here from a single list rather than by hand in three files.
"""
import io, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

PREV_SLUG = "how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels"
PREV_TITLE = ("How to file Shopify shipping claims for lost and damaged parcels before "
              "the window shuts")
NEW_SLUG = "how-to-fix-shopify-markets-prices-that-convert-badly"


def edit(path, pairs):
    s = open(path, encoding="utf-8").read()
    for old, new in pairs:
        if old not in s:
            raise SystemExit("%s: anchor not found: %r" % (path, old[:120]))
        s = s.replace(old, new)
    open(path, "w", encoding="utf-8").write(s)
    print("patched", os.path.basename(path))


# ----------------------------------------------------------------- 03
edit(os.path.join(HERE, "03-wire-site.py"), [
    # previous dispatch, which every index anchors its insertion against
    ('PREV = "how-to-get-landed-cost-into-shopify-cost-per-item.html"',
     'PREV = "%s.html"' % PREV_SLUG),
    ('PREVT = ("How to get freight and duties from a Shopify purchase order into your "\n'
     '         "cost per item")',
     'PREVT = ("How to file Shopify shipping claims for lost and damaged parcels before "\n'
     '         "the window shuts")'),
    # feed timestamps
    ('"      <pubDate>Thu, 17 Dec 2026 09:30:00 +0000</pubDate>\\n"',
     '"      <pubDate>Fri, 18 Dec 2026 09:30:00 +0000</pubDate>\\n"'),
    ('"<lastBuildDate>Thu, 17 Dec 2026 09:35:00 +0000</lastBuildDate>"',
     '"<lastBuildDate>Fri, 18 Dec 2026 09:35:00 +0000</lastBuildDate>"'),
    # llms.txt topic-guide blurb: this dispatch joins the pricing guide, not shipping
    ('s = s.replace("(25 dispatches): Playbooks for getting orders out the door: the order "\n'
     '              "that ships in four parcels",\n'
     '              "(26 dispatches): Playbooks for getting orders out the door: the lost or "\n'
     '              "damaged parcel whose claim window closes while the refund is being "\n'
     '              "issued, the order that ships in four parcels", 1)',
     's = s.replace("(8 dispatches): Playbooks for pricing and promotions: subscription "\n'
     '              "contracts stuck on old prices",\n'
     '              "(9 dispatches): Playbooks for pricing and promotions: the market prices "\n'
     '              "that convert into a number nobody would have chosen, subscription "\n'
     '              "contracts stuck on old prices", 1)'),
    # llms-full.txt corpus count
    ('s.replace("Every one of the 116 is listed", "Every one of the 117 is listed", 1)',
     's.replace("Every one of the 117 is listed", "Every one of the 118 is listed", 1)'),
    # topic guide, now the pricing one
    ("# --------------------------------------------------- topic guide (25 now)",
     "# ---------------------------------------------------- topic guide (9 now)"),
    ('''    ('<span style="color: var(--cream-dim);">25 DISPATCHES</span>',
     '<span style="color: var(--cream-dim);">26 DISPATCHES</span>'),
    ("JUN 04 &rarr; DEC 15 2026", "JUN 04 &rarr; DEC 17 2026"),
    ("&#9670; 25 DISPATCHES IN THIS GUIDE", "&#9670; 26 DISPATCHES IN THIS GUIDE"),''',
     '''    ('<span style="color: var(--cream-dim);">8 DISPATCHES</span>',
     '<span style="color: var(--cream-dim);">9 DISPATCHES</span>'),
    ("JUN 16 &rarr; NOV 07 2026", "JUN 16 &rarr; DEC 18 2026"),
    ("&#9670; 8 DISPATCHES IN THIS GUIDE", "&#9670; 9 DISPATCHES IN THIS GUIDE"),'''),
    # author archive
    ('s = s.replace("115 dispatches", "116 dispatches")\n'
     's = s.replace("115 DISPATCHES", "116 DISPATCHES")\n'
     's = s.replace("MAY 28 2026 &rarr; DEC 16 2026", "MAY 28 2026 &rarr; DEC 17 2026")',
     's = s.replace("116 dispatches", "117 dispatches")\n'
     's = s.replace("116 DISPATCHES", "117 DISPATCHES")\n'
     's = s.replace("MAY 28 2026 &rarr; DEC 17 2026", "MAY 28 2026 &rarr; DEC 18 2026")'),
    # question index
    ('''    ("613 QUESTIONS", "619 QUESTIONS"),
    ("115 DISPATCHES", "116 DISPATCHES"),
    ("SHIPPING AND FULFILLMENT AUTOMATION &middot; 136 QUESTIONS",
     "SHIPPING AND FULFILLMENT AUTOMATION &middot; 142 QUESTIONS"),
    ('<p class="qa-guide-link"><a href="shopify-shipping-and-fulfillment-automation.html">'
     'Read the Shopify shipping and fulfillment automation guide &rarr;</a></p>\\n',
     '<p class="qa-guide-link"><a href="shopify-shipping-and-fulfillment-automation.html">'
     'Read the Shopify shipping and fulfillment automation guide &rarr;</a></p>\\n' + qa),''',
     '''    ("619 QUESTIONS", "625 QUESTIONS"),
    ("116 DISPATCHES", "117 DISPATCHES"),
    ("DISCOUNTS AND PROMOTIONS AUTOMATION &middot; 41 QUESTIONS",
     "DISCOUNTS AND PROMOTIONS AUTOMATION &middot; 47 QUESTIONS"),
    ('<p class="qa-guide-link"><a href="shopify-discounts-and-promotions-automation.html">'
     'Read the Shopify discounts and promotions automation guide &rarr;</a></p>\\n',
     '<p class="qa-guide-link"><a href="shopify-discounts-and-promotions-automation.html">'
     'Read the Shopify discounts and promotions automation guide &rarr;</a></p>\\n' + qa),'''),
    # llms.txt source note. Twelve references, nine of them urls new to the corpus;
    # every one is Shopify's own documentation or forum, so the third-party count
    # does not move and its sentence is left alone.
    ('''    ("575 of the 588 references", "589 of the 604 references"),
    ("the other thirteen name their publisher", "the other fifteen name their publisher"),
    ("All 409 distinct cited urls", "All 422 distinct cited urls"),
    ("most recently on 2026-12-16", "most recently on 2026-12-17"),''',
     '''    ("589 of the 604 references", "601 of the 616 references"),
    ("All 422 distinct cited urls", "All 431 distinct cited urls"),
    ("most recently on 2026-12-17", "most recently on 2026-12-18"),'''),
    ('[("across 115 Dugong field dispatches", "across 116 Dugong field dispatches")]',
     '[("across 116 Dugong field dispatches", "across 117 Dugong field dispatches")]'),
])

# ----------------------------------------------------------------- 04
edit(os.path.join(HERE, "04-wire-homepage.py"), [
    ('PREV = "how-to-get-landed-cost-into-shopify-cost-per-item.html"',
     'PREV = "%s.html"' % PREV_SLUG),
    ('resub(r"\\d+ NEW DISPATCH(?:ES)? THIS MONTH", "10 NEW DISPATCHES THIS MONTH", 2)',
     'resub(r"\\d+ NEW DISPATCH(?:ES)? THIS MONTH", "11 NEW DISPATCHES THIS MONTH", 2)'),
    ('r"\\g<1>DEC 17 \\g<2> 2026\\g<3>")', 'r"\\g<1>DEC 18 \\g<2> 2026\\g<3>")'),
    ("resub(r'(<span class=\"stat-num\">)162(</span>)', r\"\\g<1>%d\\g<2>\" % C.ISSUE)",
     "resub(r'(<span class=\"stat-num\">)163(</span>)', r\"\\g<1>%d\\g<2>\" % C.ISSUE)"),
    ('sub("lists all 613 questions", "lists all 619 questions")',
     'sub("lists all 619 questions", "lists all 625 questions")'),
    ('sub("all 115 dispatches by Priya Singh", "all 116 dispatches by Priya Singh")',
     'sub("all 116 dispatches by Priya Singh", "all 117 dispatches by Priya Singh")'),
    # featured card playbook mock
    ("<span class=\"pb-file\">shipping-claims.playbook</span>",
     "<span class=\"pb-file\">market-pricing.playbook</span>"),
    ("Trigger &middot; a parcel whose tracking has gone quiet",
     "Trigger &middot; a fixed market price whose rate has moved"),
    ("last scan older than this lane normally takes, no ticket needed",
     "compared daily against the exchange rate the price was set at"),
    ("Route the claim to the desk that takes it, and pack the evidence",
     "Read what the buyer is really charged and re-floor it in your own currency",
     ),
    ("carrier, Shopify Support or Shipsurance, each wants different proof",
     "the Admin API returns an input, so the storefront is the only honest read"),
    ("IF the window closes this week &rarr; &#9888; file it today",
     "IF margin is below your floor &rarr; &#9888; propose a new price point today"),
    ("ELSE &rarr; &#10003; queue it in deadline order and keep watching",
     "ELSE &rarr; &#10003; leave the price alone and re-check tomorrow"),
    ("Reconcile the billing credit against the claim you filed",
     "Reconcile modelled margin against the payout that arrived"),
    ("the payout lands in billing, not in the bank, weeks later",
     "the conversion fee lands on one side of the price or the other"),
    # article grid card art
    ("<span class=\"art-glyph\">&#128230;</span>", "<span class=\"art-glyph\">&#128176;</span>"),
    ("<span class=\"art-coord\">3 CLAIM DESKS &middot; 4 CLOCKS &middot; 0 REMINDERS</span>",
     "<span class=\"art-coord\">1 ROUNDING RULE &middot; 84 TRIGGERS &middot; 0 FOR A RATE</span>"),
    # tag cloud
    ('''sub('    <a href="%s" class="topic" style="--topic-size:2.3rem;">landed cost</a>' % PREV,
    '    <a href="%s" class="topic" style="--topic-size:2.3rem;">shipping claims</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:1.3rem;">lost parcels</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:2.1rem;">landed cost</a>'
    % (PAGE, PAGE, PREV))''',
     '''sub('    <a href="%s" class="topic" style="--topic-size:2.3rem;">shipping claims</a>' % PREV,
    '    <a href="%s" class="topic" style="--topic-size:2.3rem;">market pricing</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:1.3rem;">currency rounding</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:2.1rem;">shipping claims</a>'
    % (PAGE, PAGE, PREV))'''),
    # dateModified on the pages this run touches
    ('''for path, old in (("priya-singh.html", "2026-12-16"),
                  ("shopify-automation-questions.html", "2026-12-16"),
                  (C.GUIDE_SLUG + ".html", "2026-12-15")):''',
     '''for path, old in (("priya-singh.html", "2026-12-17"),
                  ("shopify-automation-questions.html", "2026-12-17"),
                  (C.GUIDE_SLUG + ".html", "2026-11-07")):'''),
    # question index's remaining copies
    ('t = t.replace("115 DISPATCHES", "116 DISPATCHES")\n'
     't = t.replace("all 613 of them", "all 619 of them")\n'
     't = t.replace("613 QUESTIONS", "619 QUESTIONS")',
     't = t.replace("116 DISPATCHES", "117 DISPATCHES")\n'
     't = t.replace("all 619 of them", "all 625 of them")\n'
     't = t.replace("619 QUESTIONS", "625 QUESTIONS")'),
])

# ----------------------------------------------------------------- 05
# The editorial neighbour is the B2B sale dispatch. It is the other page on the
# site about a PriceList overriding what you thought you had set, one layer down
# in the same object, and its READING callout still has room for a third clause.
NEIGHBOUR = "how-to-stop-shopify-b2b-prices-dropping-when-you-run-a-sale"
NEW_05 = '''# -*- coding: utf-8 -*-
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

PAGE = "%(slug)s.html"
BASE = "https://blog.dugong.live/"
NEIGHBOUR = "%(neighbour)s"

HTML_OLD = """        Two companion pieces if this one landed:
        <a href="how-to-stop-discount-codes-applying-to-sale-items-on-shopify.html">the
        discount code that double-dips your sale</a>, on the same
        stacking problem one layer down, and
        <a href="how-to-make-shopify-wholesale-customers-tax-exempt.html">the
        certificate nobody checks</a>, on the other wholesale detail
        that quietly costs money."""

HTML_NEW = """        Three companion pieces if this one landed:
        <a href="how-to-stop-discount-codes-applying-to-sale-items-on-shopify.html">the
        discount code that double-dips your sale</a>, on the same
        stacking problem one layer down,
        <a href="how-to-make-shopify-wholesale-customers-tax-exempt.html">the
        certificate nobody checks</a>, on the other wholesale detail
        that quietly costs money, and
        <a href="%%s">the
        price that converts into 701</a>, on the other catalog whose
        prices nobody in your business chose.""" %% PAGE

MD_OLD = ("> **\\u25c6 READING** Two companion pieces if this one landed: "
          "[the discount code that double-dips your sale]"
          "(https://blog.dugong.live/how-to-stop-discount-codes-applying-to-sale-items-on-shopify.html), "
          "on the same stacking problem one layer down, and "
          "[the certificate nobody checks]"
          "(https://blog.dugong.live/how-to-make-shopify-wholesale-customers-tax-exempt.html), "
          "on the other wholesale detail that quietly costs money.")

MD_NEW = ("> **\\u25c6 READING** Three companion pieces if this one landed: "
          "[the discount code that double-dips your sale]"
          "(https://blog.dugong.live/how-to-stop-discount-codes-applying-to-sale-items-on-shopify.html), "
          "on the same stacking problem one layer down, "
          "[the certificate nobody checks]"
          "(https://blog.dugong.live/how-to-make-shopify-wholesale-customers-tax-exempt.html), "
          "on the other wholesale detail that quietly costs money, and "
          "[the price that converts into 701](%%s%%s), on the other catalog whose prices "
          "nobody in your business chose." %% (BASE, PAGE))


def edit(path, old, new, expect=1):
    s = open(path, encoding="utf-8").read()
    n = s.count(old)
    if n != expect:
        raise SystemExit("%%s: anchor appears %%d time(s), expected %%d" %% (path, n, expect))
    open(path, "w", encoding="utf-8").write(s.replace(old, new))
    print("  %%s" %% path)


edit(NEIGHBOUR + ".html", HTML_OLD, HTML_NEW)
edit("md/%%s.md" %% NEIGHBOUR, MD_OLD, MD_NEW)
edit("llms-full.txt", MD_OLD, MD_NEW)
print("inbound link written into three renditions")
''' % {"slug": NEW_SLUG, "neighbour": NEIGHBOUR}

open(os.path.join(HERE, "05-inbound-link.py"), "w", encoding="utf-8").write(NEW_05)
print("rewrote 05-inbound-link.py")
