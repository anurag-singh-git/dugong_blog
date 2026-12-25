# -*- coding: utf-8 -*-
"""Retarget the copied-forward pipeline scripts at dispatch Nº 166.

03, 04 and 05 each carry the previous dispatch's slug, title, dates and the
site-wide counts that run changed. They are copied forward every day, so each
one is edited here from a single list rather than by hand in three files.

Today's dispatch joins the catalog and storefront operations guide rather than
the returns one, so every count that moves is a different one from the 12-19
run: the catalog guide goes 11 to 12 dispatches and 60 to 66 questions, the site
total 631 to 637 questions and 118 to 119 dispatches, llms-full.txt 119 to 120
segments, and the citation sweep 629 to 643 references over 438 to 449 distinct
urls, since three of this dispatch's fourteen citations are urls the corpus
already cites. Six days have passed since Nº 165, so the previous dispatch is
the 12-19 one rather than yesterday's.
"""
import io, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

PREV_SLUG = "how-to-catch-shopify-refunds-that-never-reach-the-customer"
PREV_TITLE = "How to catch Shopify refunds that never reach the customer"
NEW_SLUG = "how-to-catch-shopify-products-active-but-not-showing-on-your-store"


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
    ('PREV = "how-to-fix-shopify-markets-prices-that-convert-badly.html"',
     'PREV = "%s.html"' % PREV_SLUG),
    ('PREVT = ("How to fix Shopify Markets prices that convert into numbers nobody "\n'
     '         "buys")',
     'PREVT = "%s"' % PREV_TITLE),
    # feed timestamps
    ('"      <pubDate>Sat, 19 Dec 2026 09:30:00 +0000</pubDate>\\n"',
     '"      <pubDate>Fri, 25 Dec 2026 09:30:00 +0000</pubDate>\\n"'),
    ('"<lastBuildDate>Sat, 19 Dec 2026 09:35:00 +0000</lastBuildDate>"',
     '"<lastBuildDate>Fri, 25 Dec 2026 09:35:00 +0000</lastBuildDate>"'),
    # llms.txt topic-guide blurb: this dispatch joins the catalog guide
    ('s = s.replace("(9 dispatches): Playbooks for the reverse side of the order: the refund "\n'
     '              "any staff account can issue with no approval and no cap",\n'
     '              "(10 dispatches): Playbooks for the reverse side of the order: the refund "\n'
     '              "that is marked done and never reaches the customer, the refund any staff "\n'
     '              "account can issue with no approval and no cap", 1)',
     's = s.replace("(11 dispatches): Playbooks for the catalog itself: the translated pages",\n'
     '              "(12 dispatches): Playbooks for the catalog itself: the active product "\n'
     '              "that is not published to the channel it sells on, the translated pages", 1)'),
    # llms-full.txt corpus count
    ('s.replace("Every one of the 118 is listed", "Every one of the 119 is listed", 1)',
     's.replace("Every one of the 119 is listed", "Every one of the 120 is listed", 1)'),
    # llms.txt's two other descriptions of its own renditions
    ('s = s.replace("625 questions these 117 dispatches answer",\n'
     '              "631 questions these 118 dispatches answer", 1)\n'
     's = s.replace("118 dispatches in one", "119 dispatches in one", 1)',
     's = s.replace("631 questions these 118 dispatches answer",\n'
     '              "637 questions these 119 dispatches answer", 1)\n'
     's = s.replace("119 dispatches in one", "120 dispatches in one", 1)'),
    # topic guide, now the catalog one
    ("# --------------------------------------------------- topic guide (10 now)",
     "# --------------------------------------------------- topic guide (12 now)"),
    ('''    ('<span style="color: var(--cream-dim);">9 DISPATCHES</span>',
     '<span style="color: var(--cream-dim);">10 DISPATCHES</span>'),
    ("JUN 09 &rarr; DEC 06 2026", "JUN 09 &rarr; DEC 19 2026"),
    ("&#9670; 9 DISPATCHES IN THIS GUIDE", "&#9670; 10 DISPATCHES IN THIS GUIDE"),''',
     '''    ('<span style="color: var(--cream-dim);">11 DISPATCHES</span>',
     '<span style="color: var(--cream-dim);">12 DISPATCHES</span>'),
    ("JUN 17 &rarr; DEC 08 2026", "JUN 17 &rarr; DEC 25 2026"),
    ("&#9670; 11 DISPATCHES IN THIS GUIDE", "&#9670; 12 DISPATCHES IN THIS GUIDE"),'''),
    # author archive
    ('s = s.replace("117 dispatches", "118 dispatches")\n'
     's = s.replace("117 DISPATCHES", "118 DISPATCHES")\n'
     's = s.replace("MAY 28 2026 &rarr; DEC 18 2026", "MAY 28 2026 &rarr; DEC 19 2026")',
     's = s.replace("118 dispatches", "119 dispatches")\n'
     's = s.replace("118 DISPATCHES", "119 DISPATCHES")\n'
     's = s.replace("MAY 28 2026 &rarr; DEC 19 2026", "MAY 28 2026 &rarr; DEC 25 2026")'),
    # question index
    ('''    ("625 QUESTIONS", "631 QUESTIONS"),
    ("117 DISPATCHES", "118 DISPATCHES"),
    ("RETURNS AND REFUNDS AUTOMATION &middot; 49 QUESTIONS",
     "RETURNS AND REFUNDS AUTOMATION &middot; 55 QUESTIONS"),
    ('<p class="qa-guide-link"><a href="shopify-returns-and-refunds-automation.html">'
     'Read the Shopify returns and refunds automation guide &rarr;</a></p>\\n',
     '<p class="qa-guide-link"><a href="shopify-returns-and-refunds-automation.html">'
     'Read the Shopify returns and refunds automation guide &rarr;</a></p>\\n' + qa),''',
     '''    ("631 QUESTIONS", "637 QUESTIONS"),
    ("118 DISPATCHES", "119 DISPATCHES"),
    ("CATALOG AND STOREFRONT OPERATIONS &middot; 60 QUESTIONS",
     "CATALOG AND STOREFRONT OPERATIONS &middot; 66 QUESTIONS"),
    ('<p class="qa-guide-link"><a href="shopify-catalog-and-storefront-operations.html">'
     'Read the Shopify catalog and storefront operations guide &rarr;</a></p>\\n',
     '<p class="qa-guide-link"><a href="shopify-catalog-and-storefront-operations.html">'
     'Read the Shopify catalog and storefront operations guide &rarr;</a></p>\\n' + qa),'''),
    # llms.txt source note. Fourteen references, eleven of them urls new to the
    # corpus; every one is Shopify's own documentation or forum, so the
    # third-party count and its sentence are left alone.
    ('''    ("601 of the 616 references", "614 of the 629 references"),
    ("All 431 distinct cited urls", "All 438 distinct cited urls"),
    ("most recently on 2026-12-18", "most recently on 2026-12-19"),''',
     '''    ("614 of the 629 references", "628 of the 643 references"),
    ("All 438 distinct cited urls", "All 449 distinct cited urls"),
    ("most recently on 2026-12-19", "most recently on 2026-12-25"),'''),
    ('[("across 117 Dugong field dispatches", "across 118 Dugong field dispatches")]',
     '[("across 118 Dugong field dispatches", "across 119 Dugong field dispatches")]'),
])

# ----------------------------------------------------------------- 04
edit(os.path.join(HERE, "04-wire-homepage.py"), [
    ('PREV = "how-to-fix-shopify-markets-prices-that-convert-badly.html"',
     'PREV = "%s.html"' % PREV_SLUG),
    ('resub(r"\\d+ NEW DISPATCH(?:ES)? THIS MONTH", "12 NEW DISPATCHES THIS MONTH", 2)',
     'resub(r"\\d+ NEW DISPATCH(?:ES)? THIS MONTH", "13 NEW DISPATCHES THIS MONTH", 2)'),
    ('r"\\g<1>DEC 19 \\g<2> 2026\\g<3>")', 'r"\\g<1>DEC 25 \\g<2> 2026\\g<3>")'),
    ("resub(r'(<span class=\"stat-num\">)164(</span>)', r\"\\g<1>%d\\g<2>\" % C.ISSUE)",
     "resub(r'(<span class=\"stat-num\">)165(</span>)', r\"\\g<1>%d\\g<2>\" % C.ISSUE)"),
    ('sub("lists all 625 questions", "lists all 631 questions")',
     'sub("lists all 631 questions", "lists all 637 questions")'),
    ('sub("all 117 dispatches by Priya Singh", "all 118 dispatches by Priya Singh")',
     'sub("all 118 dispatches by Priya Singh", "all 119 dispatches by Priya Singh")'),
    # featured card playbook mock
    ("<span class=\"pb-file\">refund-watch.playbook</span>",
     "<span class=\"pb-file\">channel-watch.playbook</span>"),
    ("Trigger &middot; a refund whose transaction is not a success",
     "Trigger &middot; a product that left a sales channel overnight"),
    ("read on a schedule, because nothing in Shopify tells you",
     "diffed against yesterday, because Flow has no trigger for it"),
    ("Tell the customer both clocks and trace the refund that stalled",
     "Rank what it costs you and name the app or person who did it"),
    ("two business days to process it, up to ten for the bank to post it",
     "status, channel and variant are three switches, not one"),
    ("IF pending past two business days &rarr; &#9888; send the reference number",
     "IF a live product dropped off a channel &rarr; &#9888; republish and log it"),
    ("ELSE &rarr; &#10003; log the success and close the loop on the order",
     "ELSE &rarr; &#10003; record the set and compare it again tomorrow"),
    ("Reconcile every refund against the money that actually left",
     "Fetch the live page in every market and confirm it is not a 404"),
    ("a refund you cannot reverse is the one you issue twice",
     "the admin says published, the customer is the only honest read"),
    # article grid card art
    ("<span class=\"art-glyph\">&#128179;</span>", "<span class=\"art-glyph\">&#128230;</span>"),
    ("<span class=\"art-coord\">6 STATUSES &middot; 2 CLOCKS &middot; 0 ALERTS</span>",
     "<span class=\"art-coord\">3 GATES &middot; 1 DIFF &middot; 0 TRIGGERS</span>"),
    # tag cloud
    ('''sub('    <a href="%s" class="topic" style="--topic-size:2.3rem;">market pricing</a>' % PREV,
    '    <a href="%s" class="topic" style="--topic-size:2.3rem;">refund status</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:1.3rem;">failed refunds</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:2.1rem;">market pricing</a>'
    % (PAGE, PAGE, PREV))''',
     '''sub('    <a href="%s" class="topic" style="--topic-size:2.3rem;">refund status</a>' % PREV,
    '    <a href="%s" class="topic" style="--topic-size:2.3rem;">product visibility</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:1.3rem;">sales channels</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:2.1rem;">refund status</a>'
    % (PAGE, PAGE, PREV))'''),
    # dateModified on the pages this run touches
    ('''for path, old in (("priya-singh.html", "2026-12-18"),
                  ("shopify-automation-questions.html", "2026-12-18"),
                  (C.GUIDE_SLUG + ".html", "2026-12-06")):''',
     '''for path, old in (("priya-singh.html", "2026-12-19"),
                  ("shopify-automation-questions.html", "2026-12-19"),
                  (C.GUIDE_SLUG + ".html", "2026-12-08")):'''),
    # question index's remaining copies
    ('t = t.replace("117 DISPATCHES", "118 DISPATCHES")\n'
     't = t.replace("all 625 of them", "all 631 of them")\n'
     't = t.replace("625 QUESTIONS", "631 QUESTIONS")',
     't = t.replace("118 DISPATCHES", "119 DISPATCHES")\n'
     't = t.replace("all 631 of them", "all 637 of them")\n'
     't = t.replace("631 QUESTIONS", "637 QUESTIONS")'),
])

print("retargeted at Nº 166 (05 is rewritten in place rather than patched)")
