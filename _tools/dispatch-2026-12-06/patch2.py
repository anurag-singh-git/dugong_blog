# -*- coding: utf-8 -*-
"""Finish retargeting 04-wire-homepage.py at Nº 156."""
import os

D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, "04-wire-homepage.py")
s = open(P, encoding="utf-8").read()


def must(s, old, new, n=1):
    if s.count(old) != n:
        raise SystemExit("anchor count %d (want %d): %r" % (s.count(old), n, old[:140]))
    return s.replace(old, new)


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

s = must(s, '<span class="pb-file">fulfill-by.playbook</span>',
         '<span class="pb-file">refund-policy.playbook</span>')
s = must(s, '<div class="pb-node-title">Trigger &middot; the fulfill by date, approaching</div>',
         '<div class="pb-node-title">Trigger &middot; a refund requested, not yet issued</div>')
s = must(s, '<div class="pb-node-sub">the deadline none of Flow&rsquo;s 84 triggers watches</div>',
         '<div class="pb-node-sub">the only gate Shopify ships is who holds the button</div>')
s = must(s, '<div class="pb-node-title">Read the real promise, then name the hold-up</div>',
         '<div class="pb-node-title">Read the policy, the ticket and the history</div>')
s = must(s, '<div class="pb-node-sub">product turnaround, hold reason, 3PL last reply</div>',
         '<div class="pb-node-sub">damage photo, carrier scan, past refunds, clause</div>')
s = must(s, '<div class="pb-branch-arm">IF 75%% of the window gone &rarr; &#9888; owner paged</div>',
         '<div class="pb-branch-arm">IF inside policy &rarr; &#9989; issued in ten seconds</div>')
s = must(s, '<div class="pb-branch-arm">ELSE &rarr; &#9989; customer told before they ask</div>',
         '<div class="pb-branch-arm">ELSE &rarr; &#9888; named approver, evidence attached</div>')
s = must(s, '<div class="pb-node-title">Late rate by cause and location, weekly</div>',
         '<div class="pb-node-title">Refund rate by agent and reason, weekly</div>')
s = must(s, '<div class="pb-node-sub">so the checkout promise is a checked number</div>',
         '<div class="pb-node-sub">plus a ledger that leaves the admin as a file</div>')

# the card-art block inside `tall` only; the demotion regex below it keeps card-art-1
s = must(s,
         r'''      <div class="card-art card-art-1">\n'
        '        <span class="art-glyph">&#9201;</span>''',
         r'''      <div class="card-art card-art-2">\n'
        '        <span class="art-glyph">&#128274;</span>''')
s = must(s, '<span class="art-coord">FILTERS 24 &middot; FOR FULFILL BY 0</span>',
         '<span class="art-coord">REFUND SWITCHES 2 &middot; LIMITS 0</span>')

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

open(P, "w", encoding="utf-8").write(s)
print("patched 04-wire-homepage.py")
