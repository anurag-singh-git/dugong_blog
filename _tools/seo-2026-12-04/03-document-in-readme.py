#!/usr/bin/env python3
"""Two rows in the invariant table, two lessons, and one file section."""
import os
import sys

TARGET = "_tools/README.md"
TABLE_ANCHOR = "\n### A writer that is not idempotent fails on its second run, not its first\n"
LESSON_ANCHOR = "\n### Deliberate exceptions\n"
FILE_ANCHOR = "\n## render-diff.js\n"
SENTINEL = "copyright_year_stale"

ROWS = """| the copyright year is not behind the current year (`copyright_year_stale`) | Added 2026-12-04. The footer notice on 119 of 120 rendered pages (`404.html` has no footer) and `<copyright>` in `feed.xml`. True on arrival, false at 00:00 on 2027-01-01 on every page at once, and no publishing run goes back over a footer. The footer year is the current-year convention on this site, not the year of first publication: every page says 2026 whatever month it shipped in. **The first version of this check read only 46 of the 119 pages**, because the notice is written in two spellings, a literal `©` on 46 and `&copy;` on 73, both rendering identically; a plant on a literal page fired and the check looked finished. Both spellings and the two numeric entity forms are read now. A range (`© 2024-2026`) is read by its last year, and a year ahead of the current one is left alone |
| the masthead's volume year is not behind the current year (`masthead_year_stale`) | Added 2026-12-04. `◆ FIELD NOTES VOL. 04 · 2026`, on `index.html` twice because the ticker duplicates its track for the marquee loop. Only the year is read: the volume number is an editorial series label and nothing on the site says what increments it. Same rot date as the row above, and the two of them plus `ticker_month` are the whole of this class as far as a sweep of the corpus can find it |
"""

LESSONS = '''
### A claim can be true when it is written and false on a date nobody schedules

2026-12-04. The pass arrived with exactly one red invariant and nothing had
broken: `ticker_month` went red because the month turned. November held 16
dispatches, the homepage ticker said 16, and it had been false on every page
view since 00:00 on 2026-12-01.

That is a class and the checker held one member of it. A sweep for the rest
found two more, both on every page, both unread by any of the then 162
categories: the footer copyright year and the masthead's `VOL. NN · YYYY`
label. Neither is wrong today. Both are wrong at midnight on 2027-01-01, on
202 pages and in `feed.xml`, simultaneously, with no publishing run between
them and the reader.

The 11-25 lesson is that a field right everywhere it is checked is unread
rather than verified. This is the sharper version: **a field can be right
everywhere, read by nothing, and already scheduled to be wrong.** The test
that finds this class is not a comparison between renditions, because every
rendition agrees. It is a comparison against the calendar, which is the only
thing in the system that moves on its own.

Worth saying what this does not cover. These checks fire *after* the claim
goes false, which on 2027-01-01 means a red checker on 202 pages until one sed
runs. That is the `ticker_month` bargain and it is deliberate: the alternative
is a check that predicts the rot date, and a check that fires early is a check
that gets switched off.

### A plant that does not fire has two explanations and the boring one is likelier

2026-12-04. Four of eleven plants in this pass failed to fire and **three of
them were the plant's fault, not the check's**. One `sed` targeted `◆ VOL. 04`
when the span reads `◆ FIELD NOTES VOL. 04`. One targeted a `©` on `404.html`,
which carries no footer at all. One targeted `&copy;` on a page that spells it
`©`. Each was a no-op that reported PASS, and PASS after a plant reads exactly
like a check with a hole in it.

The 11-25 rule says to suspect the check before the plant. That rule was
written for a plant that fired nothing while the defect was real, and it still
holds there. The cheaper first move is to **assert the plant landed**: print
the planted string back out of the file before running the checker. Two of the
three no-ops here were visible in one `grep`.

And the third was worth the detour. Chasing the `&copy;` no-op is what found
that the copyright notice has two spellings on this site, 46 literal against
73 as the entity, and that the check written minutes earlier read only the
first group. It would have gone red on 46 pages on 2027-01-01 and stayed
silent on the other 73, and that is **worse than not having the check, because a category
that fires looks like a category that is reading everything.** A badly built
plant is cheap to fix and sometimes pays for itself on the way.
'''

FILE_SECTION = '''
## knowsabout-grounding-2026-12-04.txt

The verified Wikidata candidates for the 12 bare-string `knowsAbout` entries
on the two author nodes and the `Organization` node, which ten reports have
raised as open item 5 and left for a person.

Two things in it change the shape of that item. The lookups are done, through
the **browser pane**, which reaches hosts neither shell nor WebFetch can; every
candidate marked VERIFIED was read from wikidata.org's own `wbgetentities`
response, label, description and `enwiki` sitelink together, not from a search
result title. And the policy question those reports kept asking, may a concept
introduce an IRI the site does not otherwise use, turns out to govern **two
of the twelve**. Nine of them have a close concept the site already identifies
on other pages (`E-commerce` Q484847, `Product return` Q166778, `Order
processing` Q7100700, `Wholesale` Q220695, and so on), and nobody had compared
the bare list against the 112 concepts already in the graph.

Still a person's call, and the file says why: five of the twelve are compounds
that honestly ground as two entities rather than one, four narrow or widen what
the author node means, and one has nothing worth pointing at.
'''


def main():
    if not os.path.exists(TARGET):
        sys.exit("run me from the repository root")
    with open(TARGET, encoding="utf-8") as handle:
        before = handle.read()
    if SENTINEL in before:
        print("03-document-in-readme: already installed, nothing to do")
        return 0
    for anchor in (TABLE_ANCHOR, LESSON_ANCHOR, FILE_ANCHOR):
        if before.count(anchor) != 1:
            sys.exit("anchor %r appears %d times, expected once"
                     % (anchor[:48], before.count(anchor)))
    after = before.replace(TABLE_ANCHOR, ROWS + TABLE_ANCHOR)
    after = after.replace(LESSON_ANCHOR, LESSONS + LESSON_ANCHOR)
    after = after.replace(FILE_ANCHOR, FILE_SECTION + FILE_ANCHOR)
    assert len(after) - len(before) == len(ROWS) + len(LESSONS) + len(FILE_SECTION)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(after)
    with open(TARGET, encoding="utf-8") as handle:
        back = handle.read()
    for token in ("copyright_year_stale", "masthead_year_stale",
                  "knowsabout-grounding-2026-12-04.txt",
                  "A plant that does not fire has two explanations"):
        assert token in back, "%s missing after write" % token
    assert len(back) - len(before) == len(ROWS) + len(LESSONS) + len(FILE_SECTION)
    print("03-document-in-readme: 2 rows, 2 lessons, 1 file section (+%d lines)"
          % (ROWS + LESSONS + FILE_SECTION).count("\n"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
