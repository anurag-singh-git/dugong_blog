# -*- coding: utf-8 -*-
"""Retarget the Nº 156 dispatch pipeline at Nº 157."""
import re, os

D = os.path.dirname(os.path.abspath(__file__))


def rw(name, fn):
    p = os.path.join(D, name)
    s = open(p, encoding="utf-8").read()
    out = fn(s)
    open(p, "w", encoding="utf-8").write(out)
    print("patched", name)


def must(s, old, new, n=1):
    if s.count(old) != n:
        raise SystemExit("anchor count %d (want %d): %r" % (s.count(old), n, old[:120]))
    return s.replace(old, new)


# ------------------------------------------------------------------ 01
def p01(s):
    s = must(s,
             'TEMPLATE = os.path.join(ROOT, "how-to-catch-shopify-orders-that-miss-their-fulfill-by-date.html")',
             'TEMPLATE = os.path.join(ROOT, "how-to-stop-staff-refunding-shopify-orders-without-approval.html")')
    s = must(s,
             '"Seven steps. The first two change who holds the button, the "\n'
             '                         "next three run the decision, and the last two keep the record."',
             '"Seven steps. The first three get you to a count you can trust, "\n'
             '                         "the next two turn the gap into causes, and the last two make "\n'
             '                         "it a record."')
    new_desc = (
        'HOWTO_DESC = ("The AI playbook for Shopify stores whose stock count produces a number and "\n'
        '              "no information: ranking what to count by what it costs to be wrong instead "\n'
        '              "of counting the whole catalog once a year, snapshotting the expected "\n'
        '              "quantity per variant before anybody counts because approving the count "\n'
        '              "destroys it, fencing the window so sales in progress are not mistaken for "\n'
        '              "shrinkage, counting On hand in sessions small enough to submit inside the "\n'
        '              "1,000 variant cap, attributing every variance to the orders, refunds "\n'
        '              "without a restock, transfers received on trust and order edits that "\n'
        '              "produced it, writing each adjustment with a true reason code and a "\n'
        '              "reference that points back at the count, and keeping a ledger outside "\n'
        '              "Shopify because a stock count cannot be exported and the per-variant "\n'
        '              "history runs 180 days one variant at a time.")\n')
    s2, n = re.subn(r"HOWTO_DESC = \(.*?\)\n", new_desc, s, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("HOWTO_DESC not replaced")
    s = s2
    old_tail = re.search(
        r'closing_blocks\.append\(\("p", "If you have a version of this story.*?'
        r'for the next issue\."\)\)\n', s, re.S)
    if not old_tail:
        raise SystemExit("closing paragraph not found")
    new_tail = (
        'closing_blocks.append(("p", "If you have a version of this story, the count that came '
        'back short "\n'
        '                            "every quarter, the sixty units you finally found in a '
        'returns bin, "\n'
        '                            "the stocktake you have run on a spreadsheet since August, '
        'the "\n'
        '                            "inbox is open: <code>field-notes@dugong.live</code>. We are '
        'collecting "\n'
        '                            "case studies for the next issue."))\n')
    s = s[:old_tail.start()] + new_tail + s[old_tail.end():]
    return s


# ------------------------------------------------------------------ 03
def p03(s):
    s = must(s,
             'PREV = "how-to-catch-shopify-orders-that-miss-their-fulfill-by-date.html"',
             'PREV = "how-to-stop-staff-refunding-shopify-orders-without-approval.html"')
    # feed.xml pubDate / lastBuildDate, both behind the real build time
    s = must(s, '"      <pubDate>Sun, 06 Dec 2026 10:20:00 +0000</pubDate>\\n"',
             '"      <pubDate>Mon, 07 Dec 2026 10:15:00 +0000</pubDate>\\n"')
    s = must(s, '"<lastBuildDate>Sun, 06 Dec 2026 10:25:00 +0000</lastBuildDate>"',
             '"<lastBuildDate>Mon, 07 Dec 2026 10:20:00 +0000</lastBuildDate>"')
    s = must(s,
             '("    <item>\\n      <title>How to catch Shopify orders that blow past", item +\n'
             '     "    <item>\\n      <title>How to catch Shopify orders that blow past"),',
             '("    <item>\\n      <title>How to stop staff refunding Shopify orders", item +\n'
             '     "    <item>\\n      <title>How to stop staff refunding Shopify orders"),')
    # llms.txt previous-dispatch anchors
    s = must(s,
             'prev_md = "- [How to catch Shopify orders that blow past their fulfill by date](%smd/%s.md)" % (BASE, PREV[:-5])',
             'prev_md = "- [How to stop staff refunding Shopify orders without approval](%smd/%s.md)" % (BASE, PREV[:-5])')
    s = must(s,
             'prev_full = "- [How to catch Shopify orders that blow past their fulfill by date](%s%s)" % (BASE, PREV)',
             'prev_full = "- [How to stop staff refunding Shopify orders without approval](%s%s)" % (BASE, PREV)')
    # llms.txt guide line
    s = must(s,
             's = s.replace("(8 dispatches): Playbooks for the reverse side of the order: refunds paid in cash",\n'
             '              "(9 dispatches): Playbooks for the reverse side of the order: the refund any staff "\n'
             '              "account can issue with no approval and no cap, refunds paid in cash", 1)',
             's = s.replace("(21 dispatches): Playbooks for stock on Shopify: the order edits that remove a line item",\n'
             '              "(22 dispatches): Playbooks for stock on Shopify: the stock count whose variance "\n'
             '              "Shopify overwrites the moment a manager approves it, leaving no undo and no "\n'
             '              "export, the order edits that remove a line item", 1)')
    # llms-full.txt count and anchor
    s = must(s, 's = s.replace("Every one of the 110 is listed", "Every one of the 111 is listed", 1)'
             if 'Every one of the 110 is listed", "Every one of the 111' in s else
             's = s.replace("Every one of the 109 is listed", "Every one of the 110 is listed", 1)',
             's = s.replace("Every one of the 110 is listed", "Every one of the 111 is listed", 1)')
    s = must(s, 'anchor = "# How to catch Shopify orders that blow past their fulfill by date\\n"',
             'anchor = "# How to stop staff refunding Shopify orders without approval\\n"')
    # topic guide masthead
    s = must(s, '''    ('<span style="color: var(--cream-dim);">8 DISPATCHES</span>',
     '<span style="color: var(--cream-dim);">9 DISPATCHES</span>'),
    ("JUN 09 &rarr; NOV 25 2026", "JUN 09 &rarr; DEC 06 2026"),
    ("&#9670; 8 DISPATCHES IN THIS GUIDE", "&#9670; 9 DISPATCHES IN THIS GUIDE"),''',
             '''    ('<span style="color: var(--cream-dim);">21 DISPATCHES</span>',
     '<span style="color: var(--cream-dim);">22 DISPATCHES</span>'),
    ("JUN 05 &rarr; DEC 04 2026", "JUN 05 &rarr; DEC 07 2026"),
    ("&#9670; 21 DISPATCHES IN THIS GUIDE", "&#9670; 22 DISPATCHES IN THIS GUIDE"),''')
    # author archive counts
    s = must(s, 's = s.replace("108 dispatches", "109 dispatches")',
             's = s.replace("109 dispatches", "110 dispatches")')
    s = must(s, 's = s.replace("108 DISPATCHES", "109 DISPATCHES")',
             's = s.replace("109 DISPATCHES", "110 DISPATCHES")')
    s = must(s, 's = s.replace("MAY 28 2026 &rarr; DEC 05 2026", "MAY 28 2026 &rarr; DEC 06 2026")',
             's = s.replace("MAY 28 2026 &rarr; DEC 06 2026", "MAY 28 2026 &rarr; DEC 07 2026")')
    # question index
    s = must(s, '''    ("571 QUESTIONS", "577 QUESTIONS"),
    ("108 DISPATCHES", "109 DISPATCHES"),
    ("SHOPIFY RETURNS AND REFUNDS AUTOMATION &middot; 43 QUESTIONS",
     "SHOPIFY RETURNS AND REFUNDS AUTOMATION &middot; 49 QUESTIONS"),
    ('<p class="qa-guide-link"><a href="shopify-returns-and-refunds-automation.html">'
     'Read the Shopify returns and refunds automation guide &rarr;</a></p>\\n',
     '<p class="qa-guide-link"><a href="shopify-returns-and-refunds-automation.html">'
     'Read the Shopify returns and refunds automation guide &rarr;</a></p>\\n' + qa),''',
             '''    ("577 QUESTIONS", "583 QUESTIONS"),
    ("109 DISPATCHES", "110 DISPATCHES"),
    ("SHOPIFY INVENTORY AUTOMATION &middot; 111 QUESTIONS",
     "SHOPIFY INVENTORY AUTOMATION &middot; 117 QUESTIONS"),
    ('<p class="qa-guide-link"><a href="shopify-inventory-automation.html">'
     'Read the Shopify inventory automation guide &rarr;</a></p>\\n',
     '<p class="qa-guide-link"><a href="shopify-inventory-automation.html">'
     'Read the Shopify inventory automation guide &rarr;</a></p>\\n' + qa),''')
    # llms.txt source note: thirteen new references, eleven previously uncited urls
    s = must(s, '''    ("472 of the 485 references", "487 of the 500 references"),
    ("All 336 distinct cited urls", "All 346 distinct cited urls"),
    ("most recently on 2026-12-05", "most recently on 2026-12-06"),''',
             '''    ("487 of the 500 references", "500 of the 513 references"),
    ("All 346 distinct cited urls", "All 357 distinct cited urls"),
    ("most recently on 2026-12-06", "most recently on 2026-12-07"),''')
    # guide comment header
    s = s.replace("# ---------------------------------------------------- topic guide (9 now)",
                  "# --------------------------------------------------- topic guide (22 now)")
    s = must(s, '[("across 108 Dugong field dispatches", "across 109 Dugong field dispatches")], count=6)',
             '[("across 109 Dugong field dispatches", "across 110 Dugong field dispatches")], count=6)')
    return s


# ------------------------------------------------------------------ 04
def p04(s):
    s = must(s,
             'PREV = "how-to-catch-shopify-orders-that-miss-their-fulfill-by-date.html"',
             'PREV = "how-to-stop-staff-refunding-shopify-orders-without-approval.html"')
    s = must(s, 'resub(r"\\d+ NEW DISPATCH(?:ES)? THIS MONTH", "3 NEW DISPATCHES THIS MONTH", 2)',
             'resub(r"\\d+ NEW DISPATCH(?:ES)? THIS MONTH", "4 NEW DISPATCHES THIS MONTH", 2)')
    s = must(s, 'r"\\g<1>DEC 6 \\g<2> 2026\\g<3>")', 'r"\\g<1>DEC 7 \\g<2> 2026\\g<3>")')
    s = must(s, "resub(r'(<span class=\"stat-num\">)155(</span>)', r\"\\g<1>%d\\g<2>\" % C.ISSUE)",
             "resub(r'(<span class=\"stat-num\">)156(</span>)', r\"\\g<1>%d\\g<2>\" % C.ISSUE)")
    s = must(s, 'sub("lists all 571 questions", "lists all 577 questions")',
             'sub("lists all 577 questions", "lists all 583 questions")')
    s = must(s, 'sub("all 108 dispatches by Priya Singh", "all 109 dispatches by Priya Singh")',
             'sub("all 109 dispatches by Priya Singh", "all 110 dispatches by Priya Singh")')
    # featured card mock
    s = must(s, "<span class=\"pb-file\">refund-policy.playbook</span>",
             "<span class=\"pb-file\">stock-count.playbook</span>")
    s = must(s,
             '<div class="pb-node-title">Trigger &middot; a refund requested, not yet issued</div>',
             '<div class="pb-node-title">Trigger &middot; a count opened, not yet approved</div>')
    s = must(s,
             '<div class="pb-node-sub">the only gate Shopify ships is who holds the button</div>',
             '<div class="pb-node-sub">approve it and the variance is gone for good</div>')
    s = must(s,
             '<div class="pb-node-title">Read the policy, the ticket and the history</div>',
             '<div class="pb-node-title">Read what moved inside the count window</div>')
    s = must(s,
             '<div class="pb-node-sub">damage photo, carrier scan, past refunds, clause</div>',
             '<div class="pb-node-sub">orders, refunds with no restock, transfers, edits</div>')
    s = must(s,
             '<div class="pb-branch-arm">IF inside policy &rarr; &#9989; issued in ten seconds</div>',
             '<div class="pb-branch-arm">IF the gap has a cause &rarr; &#9989; named and owned</div>')
    s = must(s,
             '<div class="pb-branch-arm">ELSE &rarr; &#9888; named approver, evidence attached</div>',
             '<div class="pb-branch-arm">ELSE &rarr; &#9888; held for a recount, not written off</div>')
    s = must(s,
             '<div class="pb-node-title">Refund rate by agent and reason, weekly</div>',
             '<div class="pb-node-title">Variance by SKU, cause and location, every count</div>')
    s = must(s,
             '<div class="pb-node-sub">plus a ledger that leaves the admin as a file</div>',
             '<div class="pb-node-sub">the trend Shopify cannot export for you</div>')
    # card art alternates: Nº 156 used card-art-2
    s = must(s,
             """        '      <div class="card-art card-art-2">\\n'\n"""
             """        '        <span class="art-glyph">&#128274;</span>\\n'""",
             """        '      <div class="card-art card-art-1">\\n'\n"""
             """        '        <span class="art-glyph">&#128290;</span>\\n'""")
    s = must(s, '<span class="art-coord">REFUND SWITCHES 2 &middot; LIMITS 0</span>',
             '<span class="art-coord">COUNTED 2,100 &middot; EXPLAINED 0</span>')
    s = must(s, 'r\'\\n      <div class="card-art card-art-1">.*?\\n      </div>\'',
             'r\'\\n      <div class="card-art card-art-2">.*?\\n      </div>\'')
    # topic cloud
    s = must(s, """sub('    <a href="%s" class="topic" style="--topic-size:2.3rem;">fulfill by date</a>' % PREV,
    '    <a href="%s" class="topic" style="--topic-size:2.3rem;">refund approval</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:1.3rem;">staff permissions</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:2.1rem;">fulfill by date</a>'
    % (PAGE, PAGE, PREV))""",
             """sub('    <a href="%s" class="topic" style="--topic-size:2.3rem;">refund approval</a>' % PREV,
    '    <a href="%s" class="topic" style="--topic-size:2.3rem;">stock counts</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:1.3rem;">stock variance</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:2.1rem;">refund approval</a>'
    % (PAGE, PAGE, PREV))""")
    # dateModified on touched pages
    s = must(s, '''for path, old in (("priya-singh.html", "2026-12-05"),
                  ("shopify-automation-questions.html", "2026-12-05"),
                  (C.GUIDE_SLUG + ".html", "2026-11-25")):''',
             '''for path, old in (("priya-singh.html", "2026-12-06"),
                  ("shopify-automation-questions.html", "2026-12-06"),
                  (C.GUIDE_SLUG + ".html", "2026-12-04")):''')
    s = must(s, 't = t.replace("108 dispatches", "109 dispatches")',
             't = t.replace("109 DISPATCHES", "110 DISPATCHES")')
    s = must(s, 't = t.replace("all 571 of them", "all 577 of them")',
             't = t.replace("all 577 of them", "all 583 of them")')
    s = must(s, 't = t.replace("565 questions", "571 questions")'
             if 't = t.replace("565 questions", "571 questions")' in s else
             't = t.replace("571 questions", "577 questions")',
             't = t.replace("577 QUESTIONS", "583 QUESTIONS")')
    return s


rw("01-build-page.py", p01)
rw("03-wire-site.py", p03)
rw("04-wire-homepage.py", p04)
print("all patched")
