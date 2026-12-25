# -*- coding: utf-8 -*-
"""Stages 04 and 05 of the Nº 158 retarget.

Split out because the first attempt's topic-cloud anchor was wrong: the sub()
call in 04 matches the PREVIOUS dispatch's topic word, not the current one.
01 and 03 were already patched by patch-158.py; do not run that file again.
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
        raise SystemExit("anchor count %d (want %d): %r" % (s.count(old), n, old[:140]))
    return s.replace(old, new)


PREV_OLD = "how-to-stop-staff-refunding-shopify-orders-without-approval"
PREV_NEW = "how-to-run-a-shopify-stock-count-that-explains-the-variance"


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
             '<div class="pb-node-sub">the German page still sells last month&rsquo;s promise</div>')
    s = must(s,
             '<div class="pb-node-title">Read what moved inside the count window</div>',
             '<div class="pb-node-title">Compare the digest the translation was written against</div>')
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
    # topic cloud: the anchor is the PREVIOUS dispatch's own 2.3rem word
    s = must(s, """sub('    <a href="%s" class="topic" style="--topic-size:2.3rem;">refund approval</a>' % PREV,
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


def p05(s):
    head = s[:s.index("HTML_OLD = ")]
    head = must(head, 'PAGE = "how-to-run-a-shopify-stock-count-that-explains-the-variance.html"',
                'PAGE = "how-to-catch-shopify-translations-that-go-stale-after-a-product-edit.html"')
    head = must(head, 'NEIGHBOUR = "how-to-stop-your-shopify-inventory-changing-by-itself"',
                'NEIGHBOUR = "how-to-generate-shopify-product-descriptions-with-ai"')
    blocks = '''HTML_OLD = """      <span class="callout-mark">◆ READING</span>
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
'''
    tail = s[s.index("\n\ndef edit(path, old, new, expect=1):"):]
    return head + blocks + tail


rw("04-wire-homepage.py", p04)
rw("05-inbound-link.py", p05)
print("04 and 05 patched")
