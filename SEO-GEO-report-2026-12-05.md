# SEO/GEO pass, 2026-12-05

`seo-check.py` was green on arrival and green on exit:

```
arrival 10:36   122 rendered pages, 82 redirect stubs, 109 dispatches, 121 sitemap URLs, 109 feed items
                PASS - every invariant holds
exit    11:4x   122 rendered pages, 82 redirect stubs, 109 dispatches, 121 sitemap URLs, 109 feed items
                PASS - every invariant holds
```

Nothing broke overnight and no page was changed today. The counts are
identical at both ends because the publishing run that shipped dispatch
Nº 155 landed at 10:31, five minutes before this pass arrived, rather than in
the middle of it as it did yesterday.

**A green arrival is the condition under which this site's checker is least
trustworthy, and the 12-04 pass left a specific reason to think so.** That
pass found `copyright_year_stale` reading 46 of 119 pages because it matched
only the literal `(c)` and not `&copy;`, and closed with a sweep it did not
have time for: *any check that matches a glyph on this site reads a fraction
of the pages unless it is written for both spellings, and the fraction it
misses is invisible, because the pages it does read pass.* This pass ran that
sweep. It found one real hole, and it is on the most consequential check on
the site rather than a cosmetic one.

## Part 1 - What this pass found

**One. The site writes eight glyphs in two spellings, not one.** The 12-04
pass found the `(c)` split and reasonably assumed it had found a case. It had
found a member of a class with eight members:

```
glyph            literal pages   entity pages   entity
·  U+00B7              121            122        &middot;
◆  U+25C6               36            121        &#9670;
→  U+2192               23            121        &rarr;
©  U+00A9               46             75        &copy;
←  U+2190               34             86        &larr;
º  U+00BA               36             75        &ordm;
✦  U+2726               35             74        &#10022;
↑  U+2191                1              8        &uarr;
```

No rule anywhere decides which spelling a page gets. A further twelve glyphs
appear as entities with no literal twin and six as literals with no entity
twin; those are safe today and are one publishing run from not being.

**Two. The READING callout parity check was reading 75 of 109 dispatches.**
This is the hole, and it matters more than the copyright one did:

```
<span class="callout-mark">&#9670; READING</span>      75 dispatches  <- the check matched this
<span class="callout-mark">◆ READING</span>            34 dispatches  <- walked past, silently
```

The check compares the editorial links in the page's READING callout against
the links in its `/md/` twin. The README's own note on why it exists says the
md alternate is the rendition answer engines are pointed at, and the 10-21
pass added the check after finding three pages whose md had lost its links
entirely. **For 34 of the 109 dispatches that comparison has never run.** The
failure mode was not a wrong answer, it was `continue`: when the regex did not
match, the loop moved to the next page without a word, so the 34 unchecked
dispatches were indistinguishable in the output from 34 that had passed.

The md side turned out to be uniform, 109 of 109 written with the literal
diamond, so the divergence the check looks for was not actually present on
any of the 34. **That is luck, and it is the argument for the check rather
than against it.** The 11-29b lesson on this site is that a head-level change
without a check over it has a one-day half-life; a check with a hole in it has
no half-life at all, because nothing ever tells you.

**Three. A glyph hole does not always silence a check. Sometimes it moves the
blame to another file.** The guide heading check matches
`&#9670; N DISPATCHES IN THIS GUIDE`, and all eight guides happen to use the
entity today, so it reads all eight. Rewriting one guide's heading to the
literal diamond and making its count wrong by five produced this, from
yesterday's checker:

```
guide_count_claim: shopify-automation-questions.html: masthead says 108 dispatches,
                   the eight guides list 87
```

The planted defect is in `shopify-inventory-automation.html`. The guide whose
heading became unreadable dropped out of the aggregate, and the only page that
complained was the question index downstream of it. A pass reading that line
would have gone to the wrong file. Today's checker names the right one:
`list heading says 26, the guide lists 21`.

**Four. Three checks were skipping exactly one dispatch each, in silence, and
it is the same dispatch.** The glyph sweep raised the general question of how
many checks go quiet rather than wrong, so all 38 sites in the checker where a
failed match is followed by a bare `continue` were instrumented and counted.
Most skip a legitimate population: 114 of 122 pages have no guide heading
because only eight are guides. Three skip exactly one of 109:

```
BlogPosting carries no citation            108 read, 1 skipped
isPartOf names no CollectionPage           108 read, 1 skipped
no visible .faq-item on the page           108 read, 1 skipped
```

All three are `the-death-of-the-drag-and-drop-builder.html`, dispatch Nº 47,
the lead essay. It is the one dispatch that is not a how-to: no FAQ, no cited
documentation, and membership of none of the eight topic guides, all three
deliberate. **The exemption was real and it was nowhere written down.** The
README already names this page as a deliberate exception for its `lastmod`,
which is exactly the convention these three skips were not following.

## Part 2 - What was changed

Only `_tools/seo-check.py`. **No page, no sitemap, no feed, no md and no
llms file was touched today**, because the widened checks found no live defect
to repair. 85 insertions, 9 deletions.

**One. A `glyph()` helper, and six checks moved onto it.** The helper builds a
pattern matching every spelling one character can have in this tree: the
literal, the named entity from the stdlib table, and both numeric forms in
both hex cases. It takes the named form from `html.entities.codepoint2name`
rather than a list kept in the file, so a glyph that acquires a named entity
is covered without an edit. Sites moved onto it:

| Check | Was | Now reads |
|---|---|---|
| READING callout parity | `&#9670;` only | 109 of 109 dispatches, up from 75 |
| guide dispatch-count heading | `&#9670;` only | both spellings; names the right guide |
| ticker read-time band | hand-rolled `(?:&#9670;\|◆)` | the same two plus both numeric forms |
| date-range arrow | `&rarr;` only | both spellings; 0 literal instances today |
| copyright year | hand-rolled four-way alternation | the same four, from one source |
| masthead `VOL.` year | `\S{0,4}?` separator | both spellings of `·` |

The `VOL.` one was not a silent hole but a misdiagnosis waiting to happen:
`\S{0,4}?` cannot match `&middot;`, which is eight characters, so a publishing
run writing the separator as an entity would have produced "no parseable
VOL. label" rather than reading the year behind it. Planted, confirmed: the
old check said exactly that, the new one correctly reports the stale year.

**Two. An unparseable READING callout is now a failure.** The ticker check has
carried the right comment since 10-25 ("a check that reports nothing because
it found nothing to read is the same as no check at all") and the rule was
never generalised. It is now applied to the callout, which is the check that
most needed it. A `reading_callout_unparseable` failure names the page and
says why it matters, so a third spelling cannot make this check go quiet
again.

**Three. The lead essay's three exemptions are named in `EXCEPTIONS`.**
`citation_exempt`, `guide_membership_exempt` and `faq_exempt`, each with the
reason in a comment, and each paired with a new failing category for any
*other* page that falls out: `dispatch_without_citation`,
`dispatch_without_guide`, `faq_not_on_page`. This is the README's own rule for
exceptions, applied to three places that were relying on silence instead.

### Every change was planted and asserted, both ways

The 12-04 pass found three of its eleven plants were no-ops reporting PASS, so
each plant here was grepped after the `sed` to confirm it landed, run against
the new checker to confirm it fires, and run against yesterday's checker to
confirm the hole was real. Done on a copy of the tree, so the live tree was
never dirtied.

```
plant                                           new checker          12-04 checker
broken md link set, literal-◆ page              divergence, named    PASS, silent
callout mark stripped, entity page              unparseable, named   PASS, silent
guide heading literal-◆, count wrong by 5       right guide named    wrong file named
copyright as &#xA9;, year behind                fires                fires (covered 12-04)
VOL. separator as &middot;, year behind         stale year reported  "no parseable VOL. label"
dispatch citation removed                       fires                PASS, silent
CollectionPage dropped from isPartOf            fires                PASS, silent
visible .faq-item id broken                     fires                caught by anchor checks
```

The first line is the pass in one row. A dispatch whose page and md disagree
about what the article links to, on any of 34 pages, was a clean PASS
yesterday.

Coverage was asserted rather than assumed: the callout check was instrumented
to count what it considered and what it parsed, and reported `109 considered,
109 parsed` against 75 before. A PASS from a widened check and a PASS from a
check still reading nothing look identical, which is the whole lesson of this
pass, so the count was taken rather than inferred.

## Part 3 - For you

Items 1 to 13 of the 12-04 report are unchanged and still need you; none of
them is a thing an unattended pass should decide. Repeated here only by
number, in priority order, with what moved:

1. **The two New Year failures are now 27 days out.** `copyright_year_stale`
   and `masthead_year_stale` both go red on every page on 2027-01-01. The
   copyright half is one `sed` over 119 footers plus `feed.xml` and needs no
   decision. The masthead half needs one: nothing on the site says whether
   `VOL. 04 · 2026` becomes Vol. 05 or Vol. 01 in January. **Deciding that
   now turns a January outage into a January one-liner**, and the checker will
   hold whichever answer you give.
2. **The ticker month question (12-04 item 1) is still open and is the one
   decision with a deadline that already passed once.** `0 NEW DISPATCHES
   THIS MONTH` was true and reading like a dead site for four days this month
   before Nº 155 and Nº 154 fixed it by arriving. It recurs on 2027-01-01.
   Keep it, name the month, or go rolling.
3. **Fifteen days of work is still uncommitted and none of this is live.**
   `git status` shows well over 200 entries against last commit `7fd1f48`,
   and that now includes Nº 155, this pass and the 11-29b font change, which
   remains the one change in weeks a reader would feel. No autonomous run has
   ever pushed, by deliberate precedent, and none should start without you
   saying so.
4. **`Organization.sameAs` resolves nothing** (12th pass), **the newsletter
   form still claims a subscription that never happened** (12th pass), and
   **the homepage still says 154-plus dispatches published where 109 are**
   (one word or one number). Unchanged.
5. **35 of the 38 silent-skip sites were counted, not audited.** The three
   single-dispatch skips are fixed and the date-meta one was checked by hand
   and is legitimately covered: all 109 dispatches carry
   `article:published_time` and `article:modified_time`, and the 95 pages
   without them are the 82 redirect stubs and the 13 non-dispatch pages. The
   rest skip populations between 4 and 1,705 and each needs a judgement about
   whether its skipped population is the intended one. **That is an hour of
   reading, not a sweep**, and it is the highest-value hour left in the
   checker.
6. The CSS duplication (12-04 item 4), the `knowsAbout` grounding table
   (item 3, data now in `_tools/knowsabout-grounding-2026-12-04.txt`), the
   keyword-list disagreement (item 8), `totalTime` (item 9), the font origin
   and `og:image` (item 10), the tracked `.pyc` (item 11) and the editorial
   items (item 13) are all unchanged. Running the checker dirtied
   `_tools/__pycache__/seo-check.cpython-310.pyc` again, as every pass does.

## Note for the next run

**When a sweep for a class finds members, count the class before fixing the
loud one.** 12-04 found one glyph written two ways and said so. The class has
eight members and the loud one was not the dangerous one: `(c)` was a footer,
the diamond was the check guarding what answer engines read. This is the
second consecutive pass where the thing the previous pass noticed in passing
turned out to be bigger than the thing it fixed.

**Count what a check read. Do not infer it from PASS.** A widened check that
reads everything and a check that still reads nothing produce the same line of
output. One print statement and one run distinguishes them, and on this site
that distinction has now been worth 34 pages once and 46 pages once.

**The next layer under "a claim nothing reads" is "a page no check reads."**
12-04 found claims every rendition agreed on that nothing verified. This pass
found pages that checks walked past in silence. Both are invisible for the
same reason: **the output of a check that skipped a page is byte-identical to
the output of a check that approved it.** Anywhere this checker writes
`continue`, that equivalence holds. There are 38 of them and three are now
named exemptions.

**And the glyph lesson has one more edge.** Six glyphs appear on this site as
literals with no entity twin and twelve as entities with no literal twin. Every
one of those is safe today only because no publishing run has yet written it
the other way, and the builder types the `<head>` and the callout as literals.
Any new check matching a glyph should use `glyph()` whether or not the site
currently needs it to.
