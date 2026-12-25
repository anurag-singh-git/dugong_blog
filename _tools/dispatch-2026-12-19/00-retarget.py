# -*- coding: utf-8 -*-
"""Retarget the copied-forward pipeline scripts at dispatch Nº 165.

03, 04 and 05 each carry the previous dispatch's slug, title, dates and the
site-wide counts that run changed. They are copied forward every day, so each
one is edited here from a single list rather than by hand in three files.

Today's dispatch joins the returns and refunds guide rather than the pricing
guide, so every count that moves is a different one from yesterday's: the
returns guide goes 9 to 10 dispatches and 49 to 55 questions, the site total
625 to 631 questions and 117 to 118 dispatches, llms-full.txt 118 to 119
segments, and the citation sweep 616 to 629 references over 431 to 438 distinct
urls, since six of this dispatch's thirteen citations are urls the corpus
already cites.
"""
import io, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

PREV_SLUG = "how-to-fix-shopify-markets-prices-that-convert-badly"
PREV_TITLE = ("How to fix Shopify Markets prices that convert into numbers nobody "
              "buys")
NEW_SLUG = "how-to-catch-shopify-refunds-that-never-reach-the-customer"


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
    ('PREV = "how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html"',
     'PREV = "%s.html"' % PREV_SLUG),
    ('PREVT = ("How to file Shopify shipping claims for lost and damaged parcels before "\n'
     '         "the window shuts")',
     'PREVT = ("How to fix Shopify Markets prices that convert into numbers nobody "\n'
     '         "buys")'),
    # feed timestamps
    ('"      <pubDate>Fri, 18 Dec 2026 09:30:00 +0000</pubDate>\\n"',
     '"      <pubDate>Sat, 19 Dec 2026 09:30:00 +0000</pubDate>\\n"'),
    ('"<lastBuildDate>Fri, 18 Dec 2026 09:35:00 +0000</lastBuildDate>"',
     '"<lastBuildDate>Sat, 19 Dec 2026 09:35:00 +0000</lastBuildDate>"'),
    # llms.txt topic-guide blurb: this dispatch joins the returns guide
    ('s = s.replace("(8 dispatches): Playbooks for pricing and promotions: subscription "\n'
     '              "contracts stuck on old prices",\n'
     '              "(9 dispatches): Playbooks for pricing and promotions: the market prices "\n'
     '              "that convert into a number nobody would have chosen, subscription "\n'
     '              "contracts stuck on old prices", 1)',
     's = s.replace("(9 dispatches): Playbooks for the reverse side of the order: the refund "\n'
     '              "any staff account can issue with no approval and no cap",\n'
     '              "(10 dispatches): Playbooks for the reverse side of the order: the refund "\n'
     '              "that is marked done and never reaches the customer, the refund any staff "\n'
     '              "account can issue with no approval and no cap", 1)'),
    # llms-full.txt corpus count
    ('s.replace("Every one of the 117 is listed", "Every one of the 118 is listed", 1)',
     's.replace("Every one of the 118 is listed", "Every one of the 119 is listed", 1)'),
    # llms.txt's two other descriptions of its own renditions
    ('s = s.replace("619 questions these 116 dispatches answer",\n'
     '              "625 questions these 117 dispatches answer", 1)\n'
     's = s.replace("117 dispatches in one", "118 dispatches in one", 1)',
     's = s.replace("625 questions these 117 dispatches answer",\n'
     '              "631 questions these 118 dispatches answer", 1)\n'
     's = s.replace("118 dispatches in one", "119 dispatches in one", 1)'),
    # topic guide, now the returns one
    ("# ---------------------------------------------------- topic guide (9 now)",
     "# --------------------------------------------------- topic guide (10 now)"),
    ('''    ('<span style="color: var(--cream-dim);">8 DISPATCHES</span>',
     '<span style="color: var(--cream-dim);">9 DISPATCHES</span>'),
    ("JUN 16 &rarr; NOV 07 2026", "JUN 16 &rarr; DEC 18 2026"),
    ("&#9670; 8 DISPATCHES IN THIS GUIDE", "&#9670; 9 DISPATCHES IN THIS GUIDE"),''',
     '''    ('<span style="color: var(--cream-dim);">9 DISPATCHES</span>',
     '<span style="color: var(--cream-dim);">10 DISPATCHES</span>'),
    ("JUN 09 &rarr; DEC 06 2026", "JUN 09 &rarr; DEC 19 2026"),
    ("&#9670; 9 DISPATCHES IN THIS GUIDE", "&#9670; 10 DISPATCHES IN THIS GUIDE"),'''),
    # author archive
    ('s = s.replace("116 dispatches", "117 dispatches")\n'
     's = s.replace("116 DISPATCHES", "117 DISPATCHES")\n'
     's = s.replace("MAY 28 2026 &rarr; DEC 17 2026", "MAY 28 2026 &rarr; DEC 18 2026")',
     's = s.replace("117 dispatches", "118 dispatches")\n'
     's = s.replace("117 DISPATCHES", "118 DISPATCHES")\n'
     's = s.replace("MAY 28 2026 &rarr; DEC 18 2026", "MAY 28 2026 &rarr; DEC 19 2026")'),
    # question index
    ('''    ("619 QUESTIONS", "625 QUESTIONS"),
    ("116 DISPATCHES", "117 DISPATCHES"),
    ("DISCOUNTS AND PROMOTIONS AUTOMATION &middot; 41 QUESTIONS",
     "DISCOUNTS AND PROMOTIONS AUTOMATION &middot; 47 QUESTIONS"),
    ('<p class="qa-guide-link"><a href="shopify-discounts-and-promotions-automation.html">'
     'Read the Shopify discounts and promotions automation guide &rarr;</a></p>\\n',
     '<p class="qa-guide-link"><a href="shopify-discounts-and-promotions-automation.html">'
     'Read the Shopify discounts and promotions automation guide &rarr;</a></p>\\n' + qa),''',
     '''    ("625 QUESTIONS", "631 QUESTIONS"),
    ("117 DISPATCHES", "118 DISPATCHES"),
    ("RETURNS AND REFUNDS AUTOMATION &middot; 49 QUESTIONS",
     "RETURNS AND REFUNDS AUTOMATION &middot; 55 QUESTIONS"),
    ('<p class="qa-guide-link"><a href="shopify-returns-and-refunds-automation.html">'
     'Read the Shopify returns and refunds automation guide &rarr;</a></p>\\n',
     '<p class="qa-guide-link"><a href="shopify-returns-and-refunds-automation.html">'
     'Read the Shopify returns and refunds automation guide &rarr;</a></p>\\n' + qa),'''),
    # llms.txt source note. Thirteen references, seven of them urls new to the
    # corpus; every one is Shopify's own documentation or forum, so the
    # third-party count and its sentence are left alone.
    ('''    ("589 of the 604 references", "601 of the 616 references"),
    ("All 422 distinct cited urls", "All 431 distinct cited urls"),
    ("most recently on 2026-12-17", "most recently on 2026-12-18"),''',
     '''    ("601 of the 616 references", "614 of the 629 references"),
    ("All 431 distinct cited urls", "All 438 distinct cited urls"),
    ("most recently on 2026-12-18", "most recently on 2026-12-19"),'''),
    ('[("across 116 Dugong field dispatches", "across 117 Dugong field dispatches")]',
     '[("across 117 Dugong field dispatches", "across 118 Dugong field dispatches")]'),
])

# ----------------------------------------------------------------- 04
edit(os.path.join(HERE, "04-wire-homepage.py"), [
    ('PREV = "how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html"',
     'PREV = "%s.html"' % PREV_SLUG),
    ('resub(r"\\d+ NEW DISPATCH(?:ES)? THIS MONTH", "11 NEW DISPATCHES THIS MONTH", 2)',
     'resub(r"\\d+ NEW DISPATCH(?:ES)? THIS MONTH", "12 NEW DISPATCHES THIS MONTH", 2)'),
    ('r"\\g<1>DEC 18 \\g<2> 2026\\g<3>")', 'r"\\g<1>DEC 19 \\g<2> 2026\\g<3>")'),
    ("resub(r'(<span class=\"stat-num\">)163(</span>)', r\"\\g<1>%d\\g<2>\" % C.ISSUE)",
     "resub(r'(<span class=\"stat-num\">)164(</span>)', r\"\\g<1>%d\\g<2>\" % C.ISSUE)"),
    ('sub("lists all 619 questions", "lists all 625 questions")',
     'sub("lists all 625 questions", "lists all 631 questions")'),
    ('sub("all 116 dispatches by Priya Singh", "all 117 dispatches by Priya Singh")',
     'sub("all 117 dispatches by Priya Singh", "all 118 dispatches by Priya Singh")'),
    # featured card playbook mock
    ("<span class=\"pb-file\">market-pricing.playbook</span>",
     "<span class=\"pb-file\">refund-watch.playbook</span>"),
    ("Trigger &middot; a fixed market price whose rate has moved",
     "Trigger &middot; a refund whose transaction is not a success"),
    ("compared daily against the exchange rate the price was set at",
     "read on a schedule, because nothing in Shopify tells you"),
    ("Read what the buyer is really charged and re-floor it in your own currency",
     "Tell the customer both clocks and trace the refund that stalled"),
    ("the Admin API returns an input, so the storefront is the only honest read",
     "two business days to process it, up to ten for the bank to post it"),
    ("IF margin is below your floor &rarr; &#9888; propose a new price point today",
     "IF pending past two business days &rarr; &#9888; send the reference number"),
    ("ELSE &rarr; &#10003; leave the price alone and re-check tomorrow",
     "ELSE &rarr; &#10003; log the success and close the loop on the order"),
    ("Reconcile modelled margin against the payout that arrived",
     "Reconcile every refund against the money that actually left"),
    ("the conversion fee lands on one side of the price or the other",
     "a refund you cannot reverse is the one you issue twice"),
    # article grid card art
    ("<span class=\"art-glyph\">&#128176;</span>", "<span class=\"art-glyph\">&#128179;</span>"),
    ("<span class=\"art-coord\">1 ROUNDING RULE &middot; 84 TRIGGERS &middot; 0 FOR A RATE</span>",
     "<span class=\"art-coord\">6 STATUSES &middot; 2 CLOCKS &middot; 0 ALERTS</span>"),
    # tag cloud
    ('''sub('    <a href="%s" class="topic" style="--topic-size:2.3rem;">shipping claims</a>' % PREV,
    '    <a href="%s" class="topic" style="--topic-size:2.3rem;">market pricing</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:1.3rem;">currency rounding</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:2.1rem;">shipping claims</a>'
    % (PAGE, PAGE, PREV))''',
     '''sub('    <a href="%s" class="topic" style="--topic-size:2.3rem;">market pricing</a>' % PREV,
    '    <a href="%s" class="topic" style="--topic-size:2.3rem;">refund status</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:1.3rem;">failed refunds</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:2.1rem;">market pricing</a>'
    % (PAGE, PAGE, PREV))'''),
    # dateModified on the pages this run touches
    ('''for path, old in (("priya-singh.html", "2026-12-17"),
                  ("shopify-automation-questions.html", "2026-12-17"),
                  (C.GUIDE_SLUG + ".html", "2026-11-07")):''',
     '''for path, old in (("priya-singh.html", "2026-12-18"),
                  ("shopify-automation-questions.html", "2026-12-18"),
                  (C.GUIDE_SLUG + ".html", "2026-12-06")):'''),
    # question index's remaining copies
    ('t = t.replace("116 DISPATCHES", "117 DISPATCHES")\n'
     't = t.replace("all 619 of them", "all 625 of them")\n'
     't = t.replace("619 QUESTIONS", "625 QUESTIONS")',
     't = t.replace("117 DISPATCHES", "118 DISPATCHES")\n'
     't = t.replace("all 625 of them", "all 631 of them")\n'
     't = t.replace("625 QUESTIONS", "631 QUESTIONS")'),
])

print("retargeted at Nº 165 (05 is rewritten in place rather than patched)")
