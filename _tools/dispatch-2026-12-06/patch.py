# -*- coding: utf-8 -*-
"""Retarget the Nº 155 dispatch pipeline at Nº 156."""
import re, os, sys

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
             'TEMPLATE = os.path.join(ROOT, "how-to-catch-shopify-order-edits-that-never-restock-the-item.html")',
             'TEMPLATE = os.path.join(ROOT, "how-to-catch-shopify-orders-that-miss-their-fulfill-by-date.html")')
    s = must(s,
             '"Seven steps. The first two set the promise, the next three "\n'
             '                         "defend it, and the last two keep it honest."',
             '"Seven steps. The first two change who holds the button, the "\n'
             '                         "next three run the decision, and the last two keep the record."')
    new_desc = (
        'HOWTO_DESC = ("The AI playbook for Shopify stores where any account that may refund may "\n'
        '              "refund anything: writing the refund policy down as numbers instead of "\n'
        '              "prose, moving the refund and cancel permissions off the accounts that "\n'
        '              "handle requests and into one credential a playbook holds, approving and "\n'
        '              "issuing whatever sits inside policy in seconds so the new path is faster "\n'
        '              "than the admin button, sending every exception to a named approver with "\n'
        '              "the evidence already assembled, reconciling the refunds that landed "\n'
        '              "through apps the permission does not reach, keeping an exportable ledger "\n'
        '              "of who asked and who approved, and reading the refund rate by agent every "\n'
        '              "week so the concentration shows up before the quarter does.")\n')
    s2, n = re.subn(r"HOWTO_DESC = \(.*?\)\n", new_desc, s, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("HOWTO_DESC not replaced")
    s = s2
    old_tail = re.search(
        r'closing_blocks\.append\(\("p", "If you have a version of this story.*?\n'
        r'[^\n]*studies for the next issue\."\)\)\n', s, re.S)
    if not old_tail:
        raise SystemExit("closing paragraph not found")
    new_tail = (
        'closing_blocks.append(("p", "If you have a version of this story, the refund nobody '
        'can explain, "\n'
        '                            "the agent who meant well, the month end spreadsheet with '
        'eleven of "\n'
        '                            "them in it, the inbox is open: "\n'
        '                            "<code>field-notes@dugong.live</code>. We are collecting '
        'case studies "\n'
        '                            "for the next issue."))\n')
    s = s[:old_tail.start()] + new_tail + s[old_tail.end():]
    return s


# ------------------------------------------------------------------ 03
def p03(s):
    s = must(s,
             'PREV = "how-to-catch-shopify-order-edits-that-never-restock-the-item.html"',
             'PREV = "how-to-catch-shopify-orders-that-miss-their-fulfill-by-date.html"')
    # feed.xml pubDate / lastBuildDate
    s = must(s, '"      <pubDate>Sat, 05 Dec 2026 10:20:00 +0000</pubDate>\\n"',
             '"      <pubDate>Sun, 06 Dec 2026 11:20:00 +0000</pubDate>\\n"')
    s = must(s, '"<lastBuildDate>Sat, 05 Dec 2026 10:25:00 +0000</lastBuildDate>"',
             '"<lastBuildDate>Sun, 06 Dec 2026 11:25:00 +0000</lastBuildDate>"')
    s = must(s,
             '("    <item>\\n      <title>How to catch Shopify order edits", item +\n'
             '     "    <item>\\n      <title>How to catch Shopify order edits"),',
             '("    <item>\\n      <title>How to catch Shopify orders that blow past", item +\n'
             '     "    <item>\\n      <title>How to catch Shopify orders that blow past"),')
    # llms.txt previous-dispatch anchors
    s = must(s,
             'prev_md = "- [How to catch Shopify order edits that never restock the item](%smd/%s.md)" % (BASE, PREV[:-5])',
             'prev_md = "- [How to catch Shopify orders that blow past their fulfill by date](%smd/%s.md)" % (BASE, PREV[:-5])')
    s = must(s,
             'prev_full = "- [How to catch Shopify order edits that never restock the item](%s%s)" % (BASE, PREV)',
             'prev_full = "- [How to catch Shopify orders that blow past their fulfill by date](%s%s)" % (BASE, PREV)')
    # llms.txt guide line
    s = must(s,
             's = s.replace("(22 dispatches): Playbooks for getting orders out the door: the delivery date",\n'
             '              "(23 dispatches): Playbooks for getting orders out the door: the Fulfill by date "\n'
             '              "Shopify calculates for every order and then never watches, the delivery date", 1)',
             's = s.replace("(8 dispatches): Playbooks for the reverse side of the order: refunds paid in cash",\n'
             '              "(9 dispatches): Playbooks for the reverse side of the order: the refund any staff "\n'
             '              "account can issue with no approval and no cap, refunds paid in cash", 1)')
    # llms-full.txt count and anchor
    s = must(s, 's = s.replace("Every one of the 108 is listed", "Every one of the 109 is listed", 1)',
             's = s.replace("Every one of the 109 is listed", "Every one of the 110 is listed", 1)')
    s = must(s, 'anchor = "# How to catch Shopify order edits that never restock the item\\n"',
             'anchor = "# How to catch Shopify orders that blow past their fulfill by date\\n"')
    # topic guide masthead
    s = must(s, '''    ('<span style="color: var(--cream-dim);">22 DISPATCHES</span>',
     '<span style="color: var(--cream-dim);">23 DISPATCHES</span>'),
    ("JUN 04 &rarr; NOV 29 2026", "JUN 04 &rarr; DEC 05 2026"),
    ("&#9670; 22 DISPATCHES IN THIS GUIDE", "&#9670; 23 DISPATCHES IN THIS GUIDE"),''',
             '''    ('<span style="color: var(--cream-dim);">8 DISPATCHES</span>',
     '<span style="color: var(--cream-dim);">9 DISPATCHES</span>'),
    ("JUN 09 &rarr; NOV 25 2026", "JUN 09 &rarr; DEC 06 2026"),
    ("&#9670; 8 DISPATCHES IN THIS GUIDE", "&#9670; 9 DISPATCHES IN THIS GUIDE"),''')
    # author archive counts
    s = must(s, 's = s.replace("107 dispatches", "108 dispatches")',
             's = s.replace("108 dispatches", "109 dispatches")')
    s = must(s, 's = s.replace("107 DISPATCHES", "108 DISPATCHES")',
             's = s.replace("108 DISPATCHES", "109 DISPATCHES")')
    s = must(s, 's = s.replace("MAY 28 2026 &rarr; DEC 04 2026", "MAY 28 2026 &rarr; DEC 05 2026")',
             's = s.replace("MAY 28 2026 &rarr; DEC 05 2026", "MAY 28 2026 &rarr; DEC 06 2026")')
    # question index
    s = must(s, '''    ("565 QUESTIONS", "571 QUESTIONS"),
    ("107 DISPATCHES", "108 DISPATCHES"),
    ("SHOPIFY SHIPPING AND FULFILLMENT AUTOMATION &middot; 118 QUESTIONS",
     "SHOPIFY SHIPPING AND FULFILLMENT AUTOMATION &middot; 124 QUESTIONS"),
    ('<p class="qa-guide-link"><a href="shopify-shipping-and-fulfillment-automation.html">'
     'Read the Shopify shipping and fulfillment automation guide &rarr;</a></p>\\n',
     '<p class="qa-guide-link"><a href="shopify-shipping-and-fulfillment-automation.html">'
     'Read the Shopify shipping and fulfillment automation guide &rarr;</a></p>\\n' + qa),''',
             '''    ("571 QUESTIONS", "577 QUESTIONS"),
    ("108 DISPATCHES", "109 DISPATCHES"),
    ("SHOPIFY RETURNS AND REFUNDS AUTOMATION &middot; 43 QUESTIONS",
     "SHOPIFY RETURNS AND REFUNDS AUTOMATION &middot; 49 QUESTIONS"),
    ('<p class="qa-guide-link"><a href="shopify-returns-and-refunds-automation.html">'
     'Read the Shopify returns and refunds automation guide &rarr;</a></p>\\n',
     '<p class="qa-guide-link"><a href="shopify-returns-and-refunds-automation.html">'
     'Read the Shopify returns and refunds automation guide &rarr;</a></p>\\n' + qa),''')
    # guide comment header
    s = s.replace("# --------------------------------------------------- topic guide (23 now)",
                  "# ---------------------------------------------------- topic guide (9 now)")
    return s


# ------------------------------------------------------------------ 04
def p04(s):
    s = must(s,
             'PREV = "how-to-catch-shopify-order-edits-that-never-restock-the-item.html"',
             'PREV = "how-to-catch-shopify-orders-that-miss-their-fulfill-by-date.html"')
    s = must(s, 'resub(r"\\d+ NEW DISPATCH(?:ES)? THIS MONTH", "2 NEW DISPATCHES THIS MONTH", 2)',
             'resub(r"\\d+ NEW DISPATCH(?:ES)? THIS MONTH", "3 NEW DISPATCHES THIS MONTH", 2)')
    s = must(s, 'r"\\g<1>DEC 5 \\g<2> 2026\\g<3>")', 'r"\\g<1>DEC 6 \\g<2> 2026\\g<3>")')
    s = must(s, "resub(r'(<span class=\"stat-num\">)154(</span>)', r\"\\g<1>%d\\g<2>\" % C.ISSUE)",
             "resub(r'(<span class=\"stat-num\">)155(</span>)', r\"\\g<1>%d\\g<2>\" % C.ISSUE)")
    s = must(s, 'sub("lists all 565 questions", "lists all 571 questions")',
             'sub("lists all 571 questions", "lists all 577 questions")')
    s = must(s, 'sub("all 107 dispatches by Priya Singh", "all 108 dispatches by Priya Singh")',
             'sub("all 108 dispatches by Priya Singh", "all 109 dispatches by Priya Singh")')
    # featured card mock
    s = must(s, "<span class=\"pb-file\">fulfill-by.playbook</span>",
             "<span class=\"pb-file\">refund-policy.playbook</span>")
    s = must(s,
             '<div class="pb-node-title">Trigger &middot; the fulfill by date, approaching</div>',
             '<div class="pb-node-title">Trigger &middot; a refund requested, not yet issued</div>')
    s = must(s,
             '<div class="pb-node-sub">the deadline none of Flow&rsquo;s 84 triggers watches</div>',
             '<div class="pb-node-sub">the only gate Shopify has is who holds the button</div>')
    s = must(s,
             '<div class="pb-node-title">Read the real promise, then name the hold-up</div>',
             '<div class="pb-node-title">Read the policy, the ticket and the history</div>')
    s = must(s,
             '<div class="pb-node-sub">product turnaround, hold reason, 3PL last reply</div>',
             '<div class="pb-node-sub">damage photo, carrier scan, past refunds, clause</div>')
    s = must(s,
             '<div class="pb-branch-arm">IF 75%% of the window gone &rarr; &#9888; owner paged</div>',
             '<div class="pb-branch-arm">IF inside policy &rarr; &#9989; issued in ten seconds</div>')
    s = must(s,
             '<div class="pb-branch-arm">ELSE &rarr; &#9989; customer told before they ask</div>',
             '<div class="pb-branch-arm">ELSE &rarr; &#9888; named approver, evidence attached</div>')
    s = must(s,
             '<div class="pb-node-title">Late rate by cause and location, weekly</div>',
             '<div class="pb-node-title">Refund rate by agent and reason, weekly</div>')
    s = must(s,
             '<div class="pb-node-sub">so the checkout promise is a checked number</div>',
             '<div class="pb-node-sub">plus a ledger that leaves the admin as a file</div>')
    # card art alternates: Nº 155 used card-art-1
    s = must(s, '<div class="card-art card-art-1">\\n'
                "        '        <span class=\"art-glyph\">&#9201;</span>\\n'",
             '<div class="card-art card-art-2">\\n'
             "        '        <span class=\"art-glyph\">&#128274;</span>\\n'")
    s = must(s, '<span class="art-coord">FILTERS 24 &middot; FOR FULFILL BY 0</span>',
             '<span class="art-coord">REFUND SWITCHES 2 &middot; LIMITS 0</span>')
    # topic cloud
    s = must(s, """sub('    <a href="%s" class="topic" style="--topic-size:2.3rem;">order edit restocking</a>' % PREV,
    '    <a href="%s" class="topic" style="--topic-size:2.3rem;">fulfill by date</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:1.3rem;">late fulfillment</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:2.1rem;">order edit restocking</a>'
    % (PAGE, PAGE, PREV))""",
             """sub('    <a href="%s" class="topic" style="--topic-size:2.3rem;">fulfill by date</a>' % PREV,
    '    <a href="%s" class="topic" style="--topic-size:2.3rem;">refund approval</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:1.3rem;">staff permissions</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:2.1rem;">fulfill by date</a>'
    % (PAGE, PAGE, PREV))""")
    # dateModified on touched pages
    s = must(s, '''for path, old in (("priya-singh.html", "2026-12-04"),
                  ("shopify-automation-questions.html", "2026-12-04"),
                  (C.GUIDE_SLUG + ".html", "2026-11-29")):''',
             '''for path, old in (("priya-singh.html", "2026-12-05"),
                  ("shopify-automation-questions.html", "2026-12-05"),
                  (C.GUIDE_SLUG + ".html", "2026-11-25")):''')
    s = must(s, 't = t.replace("107 dispatches", "108 dispatches")',
             't = t.replace("108 dispatches", "109 dispatches")')
    s = must(s, 't = t.replace("all 565 of them", "all 571 of them")',
             't = t.replace("all 571 of them", "all 577 of them")')
    s = must(s, 't = t.replace("565 questions", "571 questions")',
             't = t.replace("571 questions", "577 questions")')
    return s


rw("01-build-page.py", p01)
rw("03-wire-site.py", p03)
rw("04-wire-homepage.py", p04)
print("all patched")
