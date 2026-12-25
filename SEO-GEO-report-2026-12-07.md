# SEO/GEO pass, 2026-12-07

`seo-check.py` was green on arrival and green on exit:

```
arrival 10:37   124 rendered pages, 82 redirect stubs, 111 dispatches, 123 sitemap URLs, 111 feed items
                PASS - every invariant holds
exit    11:03   124 rendered pages, 82 redirect stubs, 111 dispatches, 123 sitemap URLs, 111 feed items
                PASS - every invariant holds
```

Both of those are true and the second one means something the first did not.
**The arrival PASS was wrong.** Two checks were reading zero pages each, and
behind one of them was a live defect on 74 pages that had been accumulating
for three days: dispatches Nº 155, Nº 156 and Nº 157 were in **none** of the
site's archive-shaped READ NEXT grids, where every other dispatch is in 34 to
75 of them.

The 12-05 pass closed with the prediction that made this findable: *the next
layer under "a claim nothing reads" is "a page no check reads," and anywhere
this checker writes `continue`, the output of a check that skipped a page is
byte-identical to the output of one that approved it.* It counted 3 of its 38
skip sites and left the other 35 as "the highest-value hour left in the
checker." This pass spent that hour. It was worth more than an hour.

## Part 1 - What this pass found

**One. Three dispatches were outside the site's own link graph, and still
would be tomorrow.** This is the defect, and it is the kind that costs real
crawl and ranking signal rather than tidiness:

```
dispatch                                              published   archive grids linking it
how-to-run-a-shopify-stock-count-...-variance.html    2026-12-07        0
how-to-stop-staff-refunding-...-approval.html         2026-12-06        0
how-to-catch-shopify-orders-...-fulfill-by-date.html  2026-12-05        0
how-to-catch-shopify-order-edits-...-restock.html     2026-12-04       75
how-to-ship-shopify-orders-by-requested-...-date.html 2026-11-29       75
  ... every other dispatch                                          34 to 75
```

All 74 archive grids on the site stopped at the 2026-12-04 card. The editorial
inbound-link check did not catch it either, and correctly so: it exempts any
dispatch published within three days of the newest, which all three are.

The cause is a step that fell out of the publishing pipeline.
`blog-run-2026-12-04.md` closes with "74 archive-shaped READ NEXT grids
extended with the new dispatch at the head." No such step exists in
`_tools/dispatch-2026-12-05`, `-12-06` or `-12-07`; each one wires the new
dispatch into the hub grids on its topic guide and the author archive, which
is where its `HUB_CARD` goes, and stops there.

**Two. The check that exists to catch exactly this had been blind for 19
days, and the reason is an attribute.** The 10-21 pass added
`readnext_archive_stale` after finding six dispatches sitting in 2 or 3 grids
against 73 to 82 for everything else. It matches the literal string
`<section class="related">`:

```
<section class="related">                                     0 pages
<section class="related" aria-labelledby="related-heading">   111 dispatches
<section class="related" aria-labelledby="h-dispatches-...">  10 guides and author pages
```

`git log -S` dates the change: commit `7bb14c0`, 2026-11-18, the pass that
gave every landmark section an `aria-labelledby`. It touched the pages and it
touched `seo-check.py`, and it did not touch this pattern. From that day the
check read **0 of 111 dispatches**, and because the failed match was followed
by a bare `continue`, its output was indistinguishable from a clean pass. The
grids happened to keep being extended by hand until 12-04, which is why the
defect is three days old and not nineteen.

**Three. The same shape had already killed the most GEO-consequential check
on the site, and nobody had noticed that either.** The 10-24 pass added the
short-answer check because the short answer is the one paragraph per article
an answer engine is meant to lift whole, so it has to be addressable: in a
`.short-answer` container, named in the article's `speakable`, and carried in
a `BlogPosting.abstract` that appears in the visible page. It keys on the
literal `<h2>The short answer</h2>`. Every page writes
`<h2 id="h-the-short-answer">The short answer</h2>`.

```
<h2>The short answer</h2>                              0 of 124 pages
<h2 id="h-the-short-answer">The short answer</h2>      111 of 124 pages
```

**That check has read nothing since the heading gained an id.** Run with a
tolerant pattern it reads 111 of 111 dispatches and reports no defect: all 111
carry the container, the single `id="short-answer"`, `.short-answer` in
`speakable`, and an `abstract` that appears in the page. **That is luck, and
it is the second consecutive pass where the luck held.** The 12-05 pass found
the READING-callout parity check reading 75 of 109 and found the md side
uniform; this one finds the entire speakable-answer check reading 0 of 124 and
finds the pages uniform. A check with a hole has no half-life, because nothing
ever tells you.

**Four. The class was counted before the loud member was fixed, per the 12-05
note.** `glyph()` closed the class where a check matched one spelling of a
*character*. This is the class underneath it: a check that matches one
spelling of a *tag*. Every literal tag-shaped pattern in the checker was swept
against all 124 pages, all 111 md renditions and the four machine files
(`07-attribute-brittleness-sweep.py`). The class has exactly two live members
and both are above. The literals that matched nothing else
(`<article>`, `<header>`, `<style>`, `<h2>`) are all in comments and failure
messages, not patterns; every pattern that reads structure already uses
`<article\b`, `<style[^>]*>` or similar. **Both members are checks added by a
pass that understood exactly why they mattered, which is the point: the
tightest check on this site is one accessibility edit from silence.**

**Five. The remaining 35 silent-skip sites are now audited, not just
counted.** All 156 `continue` statements were instrumented and counted
(`02-instrument.py`, `03-skip-report.py`). 118 are reached by a negative test;
most are type narrowing inside a `@graph` walk and skip no page at all. Every
loop that can drop a *page* was read and judged:

| loop | skipped | reads | judgement |
|---|---|---|---|
| archive READ NEXT grid | 13 then 111 | **0 of 111** | **dead, fixed** |
| short answer speakable/abstract | 124 | **0 of 124** | **dead, fixed** |
| guide dispatch-count heading | 116 | 8 | the 8 guides |
| author expertise line in llms.txt | 122 | 2 | the 2 author pages |
| index freshness vs newest listed | 112 | 12 | the 12 pages that own a list |
| editorial inbound report | 111 | 0 fired | all 111 pass or are exempt |
| playbook step text and count | 15 | 109 | 13 non-dispatch pages + 2 below |
| `<article>` scan for editorial links | 12 | 112 | the 12 pages with no article |
| page name vs headline | 11 | 113 | the 11 pages with no BlogPosting |
| sitemap, orphan, node-date, anchors | 0 to 13 | rest | named `EXCEPTIONS` |

**Six. Two more exemptions were relying on silence.** `best-shopify-automations-to-set-up.html`
and `the-death-of-the-drag-and-drop-builder.html` carry no
`<pre id="playbook">`, the first because it is an index of the playbooks and
the second because it is an essay. Both are deliberate and neither was written
down, which is the same finding the 12-05 pass made about the lead essay's
three skips and the same rule the README states for exceptions.

## Part 2 - What was changed

**74 pages and `_tools/seo-check.py`.** No sitemap, feed, md or llms file was
touched, and no date was moved.

**One. The live defect: 222 cards, three per archive grid.**
`08-extend-archive-grids.py` put Nº 155, Nº 156 and Nº 157 at the head of all
74 archive-shaped grids, newest first, ahead of the 2026-12-04 card. After it:

```
2026-12-07   74 grids      2026-12-06   74 grids      2026-12-05   74 grids
```

The card copy is copy the site already publishes for those three on their
topic guide and author archive (`C.NAME` and `C.META_DESC` from each run's
`content.py`). **Nothing editorial was invented.** Formatting follows the
archive grid rather than the hub grid, which is the dek on its own indented
line and `&nbsp;` in the date, because that is what the other 74 cards in each
of those grids do. The writer is idempotent by slug, per the 11-24 lesson that
a replacement containing its own search text appends twice: a second run
reports `extended 0, already current 74`.

Dates were left alone, following the 11-22, 11-23, 11-25 and 12-04 precedent
that a structural or navigational repair is not an editorial modification.
`lastmod_vs_datemodified` and `index_date_before_newest_listed` both still
pass.

**Two. A `tag_open()` helper, the structural twin of `glyph()`.** It builds a
pattern matching one tag's opening form whatever attributes it carries, with
`class` matched as a whole word so that `class="related"` and
`class="related hub-grid"` both match and `class="related-grid"` does not. It
is named `tag_open` rather than `tag` because `tag` is already a loop variable
in `main()`; the first version shadowed it and died on the first page. Both
dead checks now read through it.

**Three. Both repaired checks now assert their own coverage.** This is the
12-05 lesson applied rather than restated: a widened check that reads
everything and a check that still reads nothing print the same line, so each
one counts what it considered and what it parsed, and a section or heading
that exists and cannot be parsed is a **failure** rather than a skip:
`readnext_section_unparseable` and `short_answer_heading_unparseable`. A third
spelling cannot make either check go quiet again. Measured on exit:

```
readnext       considered 111   parsed 111     (was 0)
short answer   considered 124   parsed 111     (was 0; the 13 are the non-dispatch pages)
```

**Four. The two playbook-free pages are named in `EXCEPTIONS`**
(`playbook_exempt`), paired with a new `dispatch_without_playbook` category
for any other dispatch that loses its playbook block.

### Every change was planted and asserted, both ways

On a copy of the tree, against today's checker and against yesterday's.

```
plant                                            12-07 checker              12-06 checker
three newest cards cut from one archive grid     readnext_archive_stale,    PASS, silent
                                                 names the page and the
                                                 3 missing dispatches
section tag rewritten so the pattern misses      readnext_section_           PASS, silent
                                                 unparseable, named
speakable stops naming .short-answer             short_answer_not_          PASS, silent
                                                 speakable, named
short-answer heading text changed                short_answer_heading_       heading_id_not_slug
                                                 unparseable, named          (blames the slug)
playbook block renamed on a dispatch             howto_without_playbook      same
playbook_exempt narrowed by one page             dispatch_without_playbook   n/a (new category)
```

**Row one is the pass in one row.** Three dispatches in zero of 74 grids was a
clean PASS yesterday morning, and would have been a clean PASS tomorrow
morning, and the morning after.

Row five is honest about a plant that proved nothing new: a dispatch that
loses its playbook while keeping its `HowTo` node is already caught by
`howto_without_playbook`, so the new category only covers a dispatch with
neither. Row six confirms it does cover that, which is the case the two
exempt pages occupy. The 12-04 pass found three of eleven plants were no-ops
reporting PASS, so each plant here was asserted to have landed before its run
and each was run against both checkers.

## Part 3 - For you

**New at the top, and it is the one thing on this list that will cost you
again tomorrow if it is left:**

0. **The publishing pipeline lost its "extend the 74 archive grids" step
   between 12-04 and 12-05.** Today's repair is retroactive and covers Nos
   155 to 157. **Nº 158 will land tomorrow and be in zero grids again**, and
   the checker will now say so loudly instead of passing in silence, but it
   will say so after the fact every single day until the step is back in
   `03-wire-site.py`. The step belongs there and not in an SEO pass. Today's
   writer, `_tools/seo-2026-12-07/08-extend-archive-grids.py`, is the logic;
   it is idempotent and takes the card copy from `content.py`, so it can be
   called from the publishing run as-is or folded into it.

Items 1 to 13 of the 12-04 report and 1 to 6 of the 12-05 report are unchanged
and still need you. By number, with what moved:

1. **The two New Year failures are now 25 days out.** `copyright_year_stale`
   and `masthead_year_stale` both go red on every page on 2027-01-01. Note
   for whoever does it: the check is `stated < this_year`, so a *future* year
   passes it, which means the copyright half **can** be shipped early and
   would then be a false claim on the page for 25 days. It should not be
   shipped early for that reason, not because the checker would object. The
   masthead half still needs the decision nothing on the site records:
   whether `VOL. 04 · 2026` becomes Vol. 05 or Vol. 01 in January.
2. **The ticker month question is still open** and recurs on 2027-01-01.
   Keep `0 NEW DISPATCHES THIS MONTH`, name the month, or go rolling.
3. **Seventeen days of work is uncommitted and none of this is live.**
   `git status` shows 147 entries against last commit `7fd1f48`, 131 files
   changed, and that now includes Nos 155 to 157, the 11-29b font change, the
   12-06 pass and today's 74 pages. **Today's repair in particular does
   nothing for the site until it ships**: the three newest dispatches are
   still in zero grids on the live domain. No autonomous run has ever pushed,
   by deliberate precedent, and none should start without you saying so.
4. **The 12-06 pass left no report.** `_tools/seo-2026-12-06/` holds five
   scripts, all of them applied: the homepage's 440 `blogPost` restatements
   aligned to each dispatch's own `#article` node, `mainEntityOfPage` nodes,
   feed titles, stub names, and four new invariant classes in the checker.
   There is no `SEO-GEO-report-2026-12-06.md`. The work is good and legible
   from the scripts' own docstrings; the record of why is missing, and this
   pass did not invent one.
5. **`Organization.sameAs` resolves nothing** (13th pass), **the newsletter
   form still claims a subscription that never happened** (13th pass), and
   **the homepage still says 154-plus dispatches published where 111 are**
   (one word or one number). Unchanged.
6. **The archive grids and the curated grids now disagree about card titles,
   and that predates today.** The 74 archive grids use essay-style titles
   written at publication ("The unit you took off the order and never got
   back"). The 12-06 and 12-07 runs wrote their own three-card grids with
   h1-style titles ("How to refund to store credit on Shopify instead of
   cash"), and the 12-05 run used essay titles. Today's three cards use the
   h1 titles the site already publishes for them, because inventing three
   essay titles is not a call an unattended pass should make. **Whether the
   READ NEXT card title is the essay title or the headline is a one-line
   convention nobody has written down**, and until it is, each run picks.
7. The CSS duplication, the `knowsAbout` grounding table
   (`_tools/knowsabout-grounding-2026-12-04.txt`), the keyword-list
   disagreement, `totalTime`, the font origin and `og:image`, the tracked
   `.pyc` and the editorial items are all unchanged. Running the checker
   dirtied `_tools/__pycache__/seo-check.cpython-310.pyc` again, as every
   pass does.

## Note for the next run

**An attribute added to a tag is a checker outage.** This is the lesson, and
it is narrower and more useful than the glyph one. `aria-labelledby` was the
right edit, made by a pass doing the right thing, and it silently retired the
check guarding the site's internal link graph. Any check that reads structure
should go through `tag_open()`, and a check whose target exists but cannot be
parsed should fail rather than skip. Both of today's repairs do both.

**Two passes in a row found that the previous pass's parting note was bigger
than the thing that pass fixed.** 12-04 noticed a glyph split in passing;
12-05 found the class had eight members and one was guarding the md
renditions. 12-05 noticed that 35 skip sites were counted and not audited;
today that audit found two dead checks and 222 missing internal links. **The
note at the bottom of these reports has a better hit rate than the top of
them.** This one is: the publishing pipeline has steps that exist only in one
day's scripts and are never carried forward, and the grid step is one of 
them. **Diff `_tools/dispatch-2026-12-07/` against `_tools/dispatch-2026-12-04/`
if it can be recovered from git, and ask which other steps went missing on
12-05.** That is the same question this pass asked about checks, asked about
the writer instead, and the writer has no coverage assertion at all.

**And the counting rule stands, with a sharper edge.** Count what a check
read; do not infer it from PASS. On this site that distinction has now been
worth 46 pages once, 34 pages once, and today 111 pages twice over plus a
three-day defect on 74 of them. The two checks repaired today now print their
coverage. **Nothing else in the file does.**
