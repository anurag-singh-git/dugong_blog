# -*- coding: utf-8 -*-
"""Three findings from the sandbox checker run, fixed in the pipeline.

1. The feed times were written an hour ahead of the build, which
   feed_date_in_future catches.
2. The llms.txt `Source citations:` paragraph states three counts the corpus
   contradicts once this dispatch adds fifteen references and ten new urls.
   The 2026-12-05 QA pass moved those counts into the checker, so the
   paragraph is rewritten from what llms_source_note() now returns.
3. The question index states its dispatch count in a sixth place the 12-05
   pipeline never touched, `across N Dugong field dispatches`, which is what
   question_index_count_claim reads.
"""
import os

D = os.path.dirname(os.path.abspath(__file__))


def must(s, old, new, n=1):
    if s.count(old) != n:
        raise SystemExit("anchor count %d (want %d): %r" % (s.count(old), n, old[:140]))
    return s.replace(old, new)


# ---------------------------------------------------------------- 03
P = os.path.join(D, "03-wire-site.py")
s = open(P, encoding="utf-8").read()
s = must(s, '"      <pubDate>Sun, 06 Dec 2026 11:20:00 +0000</pubDate>\\n"',
         '"      <pubDate>Sun, 06 Dec 2026 10:20:00 +0000</pubDate>\\n"')
s = must(s, '"<lastBuildDate>Sun, 06 Dec 2026 11:25:00 +0000</lastBuildDate>"',
         '"<lastBuildDate>Sun, 06 Dec 2026 10:25:00 +0000</lastBuildDate>"')

tail = '''

# ------------------------------ llms.txt: the three counts in the source note
# The counts live in the checker since the 2026-12-05 QA pass, and this
# dispatch adds fifteen references and ten previously uncited urls, every one
# of them fetched through WebFetch this run and checked against its own
# rel=canonical. CITATION_SWEEP_URLS and CITATION_SWEEP_DATE move with them.
print("llms.txt source note")
edit("llms.txt", [
    ("472 of the 485 references", "487 of the 500 references"),
    ("All 336 distinct cited urls", "All 346 distinct cited urls"),
    ("most recently on 2026-12-05", "most recently on 2026-12-06"),
])

# ---------------- the question index's sixth copy of its own dispatch count
# question_index_count_claim reads this phrase in six places: the visible dek,
# meta description, og and twitter descriptions, the CollectionPage node and
# the ItemList node. The 12-05 pipeline updated the masthead and the question
# totals and never this one.
print("shopify-automation-questions.html dispatch count")
edit("shopify-automation-questions.html",
     [("across 108 Dugong field dispatches", "across 109 Dugong field dispatches")], count=6)
'''
if tail.strip() not in s:
    s = s.rstrip("\n") + "\n" + tail
open(P, "w", encoding="utf-8").write(s)
print("patched 03-wire-site.py")
