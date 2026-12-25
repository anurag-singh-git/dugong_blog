# -*- coding: utf-8 -*-
"""Retarget the Nº 157 dispatch pipeline at Nº 158.

Computes the replacement before opening the file for writing, so a missed
anchor leaves the stage script intact. See the 12-07 run note.
"""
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


PREV_OLD = "how-to-stop-staff-refunding-shopify-orders-without-approval"
PREV_NEW = "how-to-run-a-shopify-stock-count-that-explains-the-variance"
PREV_TITLE_OLD = "How to stop staff refunding Shopify orders without approval"
PREV_TITLE_NEW = "How to run a Shopify stock count that explains the variance"


# ------------------------------------------------------------------ 01
def p01(s):
    s = must(s,
             'TEMPLATE = os.path.join(ROOT, "%s.html")' % PREV_OLD,
             'TEMPLATE = os.path.join(ROOT, "%s.html")' % PREV_NEW)
    s = must(s,
             '"Seven steps. The first three get you to a count you can trust, "\n'
             '                         "the next two turn the gap into causes, and the last two make "\n'
             '                         "it a record."',
             '"Seven steps. The first three find the stale translations and tell "\n'
             '                         "you which ones matter, the next three fix them, and the last "\n'
             '                         "one proves the fix reached the storefront."')
    new_desc = (
        'HOWTO_DESC = ("The AI playbook for Shopify stores whose translated pages keep selling "\n'
        '              "the version of a product you edited last month: listing what is "\n'
        '              "genuinely translated per locale, storing the source digest each "\n'
        '              "translation was written against and comparing it on every product "\n'
        '              "update rather than waiting for the weekly auto-sync, ranking the stale "\n'
        '              "rows by whether the edit moved a fact a buyer acts on, protecting the "\n'
        '              "hand-written translations auto-sync will never refresh, translating the "\n'
        '              "changed paragraph instead of regenerating the description, keeping URL "\n'
        '              "handles, metafield translations and legal policies on a named human "\n'
        '              "list because no automation covers them, and verifying every fix on the "\n'
        '              "published locale URL rather than inside the app.")\n')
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
        'closing_blocks.append(("p", "If you have a version of this story, the German page '
        'that sold "\n'
        '                            "last season\'s lead time for three months, the handle you '
        'translated "\n'
        '                            "once and never again, the refund policy nobody noticed was '
        'still in "\n'
        '                            "English, the inbox is open: '
        '<code>field-notes@dugong.live</code>. We "\n'
        '                            "are collecting case studies for the next issue."))\n')
    s = s[:old_tail.start()] + new_tail + s[old_tail.end():]
    return s


# ------------------------------------------------------------------ 03
def p03(s):
    s = must(s, 'PREV = "%s.html"' % PREV_OLD, 'PREV = "%s.html"' % PREV_NEW)
    # feed.xml pubDate / lastBuildDate, both behind the real build time
    s = must(s, '"      <pubDate>Mon, 07 Dec 2026 10:15:00 +0000</pubDate>\\n"',
             '"      <pubDate>Tue, 08 Dec 2026 10:40:00 +0000</pubDate>\\n"')
    s = must(s, '"<lastBuildDate>Mon, 07 Dec 2026 10:20:00 +0000</lastBuildDate>"',
             '"<lastBuildDate>Tue, 08 Dec 2026 10:45:00 +0000</lastBuildDate>"')
    s = must(s,
             '("    <item>\\n      <title>How to stop staff refunding Shopify orders", item +\n'
             '     "    <item>\\n      <title>How to stop staff refunding Shopify orders"),',
             '("    <item>\\n      <title>How to run a Shopify stock count", item +\n'
             '     "    <item>\\n      <title>How to run a Shopify stock count"),')
    # llms.txt previous-dispatch anchors
    s = must(s,
             'prev_md = "- [%s](%%smd/%%s.md)" %% (BASE, PREV[:-5])' % PREV_TITLE_OLD,
             'prev_md = "- [%s](%%smd/%%s.md)" %% (BASE, PREV[:-5])' % PREV_TITLE_NEW)
    s = must(s,
             'prev_full = "- [%s](%%s%%s)" %% (BASE, PREV)' % PREV_TITLE_OLD,
             'prev_full = "- [%s](%%s%%s)" %% (BASE, PREV)' % PREV_TITLE_NEW)
    # llms.txt guide line
    s = must(s,
             's = s.replace("(21 dispatches): Playbooks for stock on Shopify: the order edits that remove a line item",\n'
             '              "(22 dispatches): Playbooks for stock on Shopify: the stock count whose variance "\n'
             '              "Shopify overwrites the moment a manager approves it, leaving no undo and no "\n'
             '              "export, the order edits that remove a line item", 1)',
             's = s.replace("(10 dispatches): Playbooks for the catalog itself: the Google Merchant Center",\n'
             '              "(11 dispatches): Playbooks for the catalog itself: the translated pages that keep "\n'
             '              "selling the version of a product you edited last month, the Google Merchant Center", 1)')
    # llms-full.txt count and anchor
    s = must(s, 's = s.replace("Every one of the 110 is listed", "Every one of the 111 is listed", 1)',
             's = s.replace("Every one of the 111 is listed", "Every one of the 112 is listed", 1)')
    s = must(s, 'anchor = "# %s\\n"' % PREV_TITLE_OLD,
             'anchor = "# %s\\n"' % PREV_TITLE_NEW)
    # topic guide masthead
    s = must(s, '''    ('<span style="color: var(--cream-dim);">21 DISPATCHES</span>',
     '<span style="color: var(--cream-dim);">22 DISPATCHES</span>'),
    ("JUN 05 &rarr; DEC 04 2026", "JUN 05 &rarr; DEC 07 2026"),
    ("&#9670; 21 DISPATCHES IN THIS GUIDE", "&#9670; 22 DISPATCHES IN THIS GUIDE"),''',
             '''    ('<span style="color: var(--cream-dim);">10 DISPATCHES</span>',
     '<span style="color: var(--cream-dim);">11 DISPATCHES</span>'),
    ("JUN 17 &rarr; NOV 26 2026", "JUN 17 &rarr; DEC 08 2026"),
    ("&#9670; 10 DISPATCHES IN THIS GUIDE", "&#9670; 11 DISPATCHES IN THIS GUIDE"),''')
    # author archive counts
    s = must(s, 's = s.replace("109 dispatches", "110 dispatches")',
             's = s.replace("110 dispatches", "111 dispatches")')
    s = must(s, 's = s.replace("109 DISPATCHES", "110 DISPATCHES")',
             's = s.replace("110 DISPATCHES", "111 DISPATCHES")')
    s = must(s, 's = s.replace("MAY 28 2026 &rarr; DEC 06 2026", "MAY 28 2026 &rarr; DEC 07 2026")',
             's = s.replace("MAY 28 2026 &rarr; DEC 07 2026", "MAY 28 2026 &rarr; DEC 08 2026")')
    # question index
    s = must(s, '''    ("577 QUESTIONS", "583 QUESTIONS"),
    ("109 DISPATCHES", "110 DISPATCHES"),
    ("SHOPIFY INVENTORY AUTOMATION &middot; 111 QUESTIONS",
     "SHOPIFY INVENTORY AUTOMATION &middot; 117 QUESTIONS"),
    ('<p class="qa-guide-link"><a href="shopify-inventory-automation.html">'
     'Read the Shopify inventory automation guide &rarr;</a></p>\\n',
     '<p class="qa-guide-link"><a href="shopify-inventory-automation.html">'
     'Read the Shopify inventory automation guide &rarr;</a></p>\\n' + qa),''',
             '''    ("583 QUESTIONS", "589 QUESTIONS"),
    ("110 DISPATCHES", "111 DISPATCHES"),
    ("CATALOG AND STOREFRONT OPERATIONS &middot; 54 QUESTIONS",
     "CATALOG AND STOREFRONT OPERATIONS &middot; 60 QUESTIONS"),
    ('<p class="qa-guide-link"><a href="shopify-catalog-and-storefront-operations.html">'
     'Read the Shopify catalog and storefront operations guide &rarr;</a></p>\\n',
     '<p class="qa-guide-link"><a href="shopify-catalog-and-storefront-operations.html">'
     'Read the Shopify catalog and storefront operations guide &rarr;</a></p>\\n' + qa),''')
    # llms.txt source note: fifteen new references, thirteen previously uncited urls
    s = must(s, '''    ("487 of the 500 references", "500 of the 513 references"),
    ("All 346 distinct cited urls", "All 357 distinct cited urls"),
    ("most recently on 2026-12-06", "most recently on 2026-12-07"),''',
             '''    ("500 of the 513 references", "512 of the 528 references"),
    ("All 357 distinct cited urls", "All 370 distinct cited urls"),
    ("most recently on 2026-12-07", "most recently on 2026-12-08"),''')
    # the "other thirteen" in the same sentence becomes sixteen: three of this
    # run's fifteen citations are community threads, which name a publisher
    # without an identifier
    s = must(s, '    ("most recently on 2026-12-07", "most recently on 2026-12-08"),',
             '    ("most recently on 2026-12-07", "most recently on 2026-12-08"),\n'
             '    ("and the other thirteen name their publisher",\n'
             '     "and the other sixteen name their publisher"),')
    # guide comment header
    s = s.replace("# --------------------------------------------------- topic guide (22 now)",
                  "# --------------------------------------------------- topic guide (11 now)")
    s = must(s, '[("across 109 Dugong field dispatches", "across 110 Dugong field dispatches")], count=6)',
             '[("across 110 Dugong field dispatches", "across 111 Dugong field dispatches")], count=6)')
    return s


# ------------------------------------------------------------------ 04
def p04(s):
    s = must(s, 'PREV = "%s.html"' % PREV_OLD, 'PREV = "%s.html"' % PREV_NEW)
    s = must(s, 'resub(r"\\d+ NEW DISPATCH(?:ES)? THIS MONTH", "4 NEW DISPATCHES THIS MONTH", 2)',
             'resub(r"\\d+ NEW DISPATCH(?:ES)? THIS MONTH", "5 NEW DISPATCHES THIS MONTH", 2)')
    s = must(s, 'r"\\g<1>DEC 7 \\g<2> 2026\\g<3>")', 'r"\\g<1>DEC 8 \\g<2> 2026\\g<3>")')
    s = must(s, "resub(r'(<span class=\"stat-num\">)156(</span>)', r\"\\g<1>%d\\g<2>\" % C.ISSUE)",
             "resub(r'(<span class=\"stat-num\">)157(</span>)', r\"\\g<1>%d\\g<2>\" % C.ISSUE)")
    s = must(s, 'sub("lists all 577 questions", "lists all 583 questions")',
             'sub("lists all 583 questions", "lists all 589 questions")')
    s = must(s, 'sub("all 109 dispatches by Priya Singh", "all 110 dispatches by Priya Singh")',
             'sub("all 110 dispatches by Priya Singh", "all 111 dispatches by Priya Singh")')
    # featured card mock
    s = must(s, "<span class=\"pb-file\">stock-count.playbook</span>",
             "<span class=\"pb-file\">stale-translations.playbook</span>")
    s = must(s,
             '<div class="pb-node-title">Trigger &middot; a count opened, not yet approved</div>',
             '<div class="pb-node-title">Trigger &middot; a product edited, translations not</div>')
    s = must(s,
             '<div class="pb-node-sub">approve it and the variance is gone for good</div>',
             '<div class="pb-node-sub">the German page keeps selling last month&rsquo;s promise</div>')
    s = must(s,
             '<div class="pb-node-title">Read what moved inside the count window</div>',
             '<div class="pb-node-title">Compare the digest each translation was written against</div>')
    s = must(s,
             '<div class="pb-node-sub">orders, refunds with no restock, transfers, edits</div>',
             '<div class="pb-node-sub">old value against new, per field, per locale</div>')
    s = must(s,
             '<div class="pb-branch-arm">IF the gap has a cause &rarr; &#9989; named and owned</div>',
             '<div class="pb-branch-arm">IF the edit moved a fact &rarr; &#9989; paragraph retranslated</div>')
    s = must(s,
             '<div class="pb-branch-arm">ELSE &rarr; &#9888; held for a recount, not written off</div>',
             '<div class="pb-branch-arm">ELSE &rarr; &#9888; queued, not pushed to eight languages</div>')
    s = must(s,
             '<div class="pb-node-title">Variance by SKU, cause and location, every count</div>',
             '<div class="pb-node-title">Verified on the published locale URL, not in the app</div>')
    s = must(s,
             '<div class="pb-node-sub">the trend Shopify cannot export for you</div>',
             '<div class="pb-node-sub">handles, metafields and policies to a human list</div>')
    # card art alternates: Nº 157 used card-art-1
    s = must(s,
             """        '      <div class="card-art card-art-1">\\n'\n"""
             """        '        <span class="art-glyph">&#128290;</span>\\n'""",
             """        '      <div class="card-art card-art-2">\\n'\n"""
             """        '        <span class="art-glyph">&#127760;</span>\\n'""")
    s = must(s, '<span class="art-coord">COUNTED 2,100 &middot; EXPLAINED 0</span>',
             '<span class="art-coord">LANGUAGES 6 &middot; OUTDATED 1,184</span>')
    s = must(s, 'r\'\\n      <div class="card-art card-art-2">.*?\\n      </div>\'',
             'r\'\\n      <div class="card-art card-art-1">.*?\\n      </div>\'')
    # topic cloud
    s = must(s, """sub('    <a href="%s" class="topic" style="--topic-size:2.3rem;">stock counts</a>' % PREV,
    '    <a href="%s" class="topic" style="--topic-size:2.3rem;">stock counts</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:1.3rem;">stock variance</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:2.1rem;">refund approval</a>'
    % (PAGE, PAGE, PREV))""",
             """sub('    <a href="%s" class="topic" style="--topic-size:2.3rem;">stock counts</a>' % PREV,
    '    <a href="%s" class="topic" style="--topic-size:2.3rem;">stale translations</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:1.3rem;">store languages</a>\\n'
    '    <a href="%s" class="topic" style="--topic-size:2.1rem;">stock counts</a>'
    % (PAGE, PAGE, PREV))""")
    # dateModified on touched pages
    s = must(s, '''for path, old in (("priya-singh.html", "2026-12-06"),
                  ("shopify-automation-questions.html", "2026-12-06"),
                  (C.GUIDE_SLUG + ".html", "2026-12-04")):''',
             '''for path, old in (("priya-singh.html", "2026-12-07"),
                  ("shopify-automation-questions.html", "2026-12-07"),
                  (C.GUIDE_SLUG + ".html", "2026-11-26")):''')
    s = must(s, 't = t.replace("109 DISPATCHES", "110 DISPATCHES")',
             't = t.replace("110 DISPATCHES", "111 DISPATCHES")')
    s = must(s, 't = t.replace("all 577 of them", "all 583 of them")',
             't = t.replace("all 583 of them", "all 589 of them")')
    s = must(s, 't = t.replace("577 QUESTIONS", "583 QUESTIONS")',
             't = t.replace("583 QUESTIONS", "589 QUESTIONS")')
    return s


# ------------------------------------------------------------------ 05
def p05(s):
    s = must(s, 'PAGE = "how-to-run-a-shopify-stock-count-that-explains-the-variance.html"',
             'PAGE = "how-to-catch-shopify-translations-that-go-stale-after-a-product-edit.html"')
    s = must(s, 'NEIGHBOUR = "how-to-stop-your-shopify-inventory-changing-by-itself"',
             'NEIGHBOUR = "how-to-generate-shopify-product-descriptions-with-ai"')
    body = s[:s.index("HTML_OLD = ")] + '''HTML_OLD = """      <span class="callout-mark">◆ READING</span>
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
''' + s[s.index("\n\ndef edit(path, old, new, expect=1):"):]
    return body


rw("01-build-page.py", p01)
rw("03-wire-site.py", p03)
rw("04-wire-homepage.py", p04)
rw("05-inbound-link.py", p05)
print("all patched")
