# SEO/GEO pass, 2026-12-04

`seo-check.py` was **red on arrival** for the first time in several passes,
and green on exit:

```
arrival 17:03   120 rendered pages, 82 redirect stubs, 107 dispatches, 119 sitemap URLs, 107 feed items
                FAIL - 1 problem in 1 category: ticker_month
exit    17:48   121 rendered pages, 82 redirect stubs, 108 dispatches, 120 sitemap URLs, 108 feed items
                PASS - every invariant holds
```

The counts move between those two lines because a publishing run shipped
dispatch Nº 154 at 17:21, in the middle of this pass. More on that in Part 2b,
where it turns out to be the best news in this report rather than the worst.

Nothing had broken when this pass arrived. **The month had turned.** That is
the whole of Part 1, and the reason it is worth a report is that the class it
belongs to had exactly one member in the checker and has three.

## Part 1 - What this pass found

**One. The one red invariant was a claim that rotted on the calendar.**

```
index.html: the ticker says 16 new dispatch(es) this month, 2026-12 holds 0
```

November held 16 dispatches. The homepage ticker said 16. It was true when the
publishing run wrote it on 2026-11-29 and false from 00:00 on 2026-12-01, on
every page view for four days, with nothing in between to make it false except
a date. `ticker_month`'s own note prescribes the repair for a pass that is not
publishing, so the span was rewritten to the count the site can prove.

**Two. Two more claims of the same shape, and nothing read either one.**
Both are on every page. Both are true today. Both are false at midnight on
2027-01-01, twenty-eight days out, simultaneously, and no publishing run goes
back over a footer or a masthead.

```
(c) 2026 Dugong AI Inc.        119 of 120 rendered pages on arrival
                               (404.html has no footer), plus
                               <copyright> in feed.xml
VOL. 04 . 2026                 index.html, twice, because the ticker
                               duplicates its track for the marquee loop
```

Neither appeared anywhere in the 162 categories the checker held. The 11-25
pass established that a field right everywhere it is checked is unread rather
than verified; the 11-29 pass sharpened that to a field checked only against
copies of itself. **This is the next layer down: a field can be right in every
rendition, read by nothing, and already scheduled to be wrong.** No comparison
between renditions can find it, because every rendition agrees. The only thing
to compare against is the calendar, which is the only part of the system that
moves on its own.

**Three. The copyright notice is written in two spellings, and the check
written for it in this pass read only one of them.** This was found by a
badly built plant and it is the most useful thing in the pass:

```
literal (c)     46 pages
&copy;          73 pages      (74 after Nº 154 shipped)
```

Both render identically. The first version of `copyright_year_stale` matched
only the literal character. A plant on `index.html` fired, the message read
correctly, and the check looked finished. **It would have gone red on 46 pages
on 2027-01-01 and stayed silent on the other 73**, which is worse than not
having the check at all, because a category that fires looks like a category
that is reading everything. Both spellings and the two numeric entity forms
are read now, and the `&copy;` plant that found this is in the suite.

**Four. The bare `knowsAbout` strings, open item 5 in ten consecutive
reports, were blocked on a question that governs two of the twelve.**

Every one of those reports said the same two things: the Wikidata lookups
cannot be done from here, and the decision needs a yes or no to "may a concept
introduce an IRI the site does not otherwise use?"

The lookups were done, through the browser pane, which reaches hosts neither
shell nor WebFetch can. Every candidate recorded was read from wikidata.org's
own `wbgetentities` response, label, description and `enwiki` sitelink
together, not from a search result title.

And the policy question turns out to be close to the wrong question. **Nine of
the twelve bare strings have a concept the site already identifies on other
pages:**

```
E-commerce operations        -> E-commerce                Q484847    on site
Returns and refunds          -> Product return            Q166778    on site
Payment fraud                -> Credit card fraud         Q83873     on site
Order management             -> Order processing           Q7100700   on site
Shipping and fulfillment     -> Shipping Q651658 + Order fulfillment Q1473552
E-commerce fraud and risk    -> Credit card fraud         Q83873     on site
Discounts and promotions     -> Discounts and allowances Q291046 + Promotion
                                (marketing) Q353163                  on site
Wholesale and B2B commerce   -> Wholesale Q220695 + B2B e-commerce Q22906601
Shopify automation           -> Shopify Q7501150 + Workflow automation Q627335
No-code development          -> VERIFIED Q60741440, new to the site
AI agents                    -> VERIFIED Q132451509, new to the site
Product catalog operations   -> nothing worth pointing at
```

Nobody had compared the bare list against the 112 concepts already in the
graph. One rejection is worth naming: `Order management system` Q7100437 was
looked up, has **no English description and no Wikipedia article**, and names a
software category rather than the practice, so it was rejected in favour of the
`Order processing` Q7100700 the site already carries. And `credit card fraud`
exists as at least two items, Q83873 and Q31324651; the site uses the first,
which is worth knowing before anyone grounds a string from a search result.

The full table, with what was verified and what was rejected, is in
`_tools/knowsabout-grounding-2026-12-04.txt`. It is **not applied**, and Part 3
says why.

**Five. The thing measured that is not a defect: what a page weighs.** The
11-29 pass closed on the observation that correctness checks are silent about a
page that is entirely right and entirely slow. The font link was that pass's
answer. This is the next number on the same list, and it has never appeared in
a report:

```
121 rendered pages        15,613,155 bytes
mean page                    129,034
median page                  132,600
inline CSS                 3,649,959    23.4% of every byte the site serves
inline JSON-LD             3,016,131    19.3%
inline JS (non-LD)            51,445     0.3%
distinct stylesheets               8    one of them on 75 pages, byte-identical
```

**Roughly a quarter of this site is eight stylesheets, repeated 121 times.** A
reader moving from a dispatch to the next dispatch downloads the same 28,204
bytes again. Nothing is wrong with any of it; it is the same shape as the font
link, a field that is entirely correct and entirely expensive. It is a build
change, not a head change, so it is in Part 3 and not in Part 2.

## Part 2 - What was changed

Three writers in `_tools/seo-2026-12-04/`, tracked rather than in gitignored
`_qa_tmp/`, which is the 11-24 habit kept.

1. `01-fix-ticker-month.py` - recomputes the month's dispatch count from the
   pages themselves rather than from the checker's message, so it is correct
   on any day it runs, and rewrites both marquee spans. Refuses unless it
   finds exactly the two spans it expects, refuses if they disagree with each
   other, and asserts on read-back that nothing outside the digits moved.
2. `02-add-stale-year-invariants.py` - installs `copyright_year_stale` and
   `masthead_year_stale`. Reads all four spellings of the copyright glyph,
   reads `feed.xml` as well as the pages, passes a year range on its last
   year, and leaves a year ahead of the current one alone. Refuses to write a
   `seo-check.py` that will not compile, refuses if the insertion anchor is
   not unique, asserts both category names are present on read-back.
3. `03-document-in-readme.py` - two rows in the invariant table, two lessons,
   and a section on the new grounding file.

`seo-check.py` holds **164 categories**, 162 on arrival plus these two.

**The 11-22 idempotence rule**: all three writers were run twice on scratch
copies before the live tree was touched and twice again on the live tree
after. All three report "already installed, nothing to do" on the second run.

**The 11-16 rule, and what it cost this time.** Eleven plants against defects
planted in a scratch tree. Five fired in the expected category, two negative
controls stayed correctly silent, one negative control fired a **pre-existing**
category rather than a new one, and **three plants were no-ops that taught
nothing until they were rebuilt**:

```
literal (c) 2025 on index.html              copyright_year_stale      fired
&copy; 2025 on a dispatch                   copyright_year_stale      fired
(c) 2025 in feed.xml                        copyright_year_stale      fired
VOL. 04 . 2025                              masthead_year_stale       fired x2
VOL. label deleted                          masthead_year_stale       fired
ticker count set to a wrong non-zero        writer 01 corrected it
ticker spans made to disagree               writer 01 refused, exit 1
(c) 2024-2026 range                         silent, correctly
(c) 2027, a year ahead                      silent, correctly
(c) 2024-2026 with an en dash               em_or_en_dash, pre-existing
                                            and correct: the house bans the
                                            glyph, and copyright_year_stale
                                            correctly read the range
no-op: sed for "(c) 2026" on 404.html       404.html has no footer at all
no-op: sed for "VOL. 04" in the ticker      the span reads "FIELD NOTES VOL. 04"
no-op: sed for "&copy;" on a literal page   found the two-spelling blind spot
```

The 11-25 rule is to suspect the check before the plant when a plant does not
fire. That rule was written for a plant that fired nothing against a real
defect and it still holds there. **The cheaper first move is to assert the
plant landed**: print the planted string back out of the file before running
the checker. Two of these three no-ops were visible in one `grep`. The third
paid for itself, because chasing it is what found that the notice has two
spellings and that the check read 46 of 119 pages.

**On rendering.** No rendering verification was needed and that is a
consequence of how the pass ended rather than a shortcut. This pass's only
change to served content was two digits inside an `aria-hidden` marquee, and
the publishing run at 17:21 rewrote `index.html` and arrived at the same count
independently. **Everything this pass still owns is in `_tools/`**, which
robots.txt disallows in every user-agent group and which no page links, so
there is nothing rendered to diff. The write set is four paths and all four are
under `_tools/`.

**On dates.** No page's prose changed by this pass, so no `dateModified` moved
and no sitemap `lastmod` moved.

**On verification.** The tree was copied to `~/arrival-2026-12-04` at 17:03
before anything was touched. Diffed at the end:

```
_tools/seo-check.py                          +52 lines, -0
_tools/README.md                             +73 lines, -0
_tools/seo-2026-12-04/                       new, 3 writers
_tools/knowsabout-grounding-2026-12-04.txt   new
SEO-GEO-report-2026-12-04.md                 new, this file
```

Every other differing path, 86 of them, is the publishing run's: dispatch
Nº 154, its md twin, `llms.txt`, `llms-full.txt`, `feed.xml`, `sitemap.xml`,
`index.html`, and the pages whose counts and cross-links it touched.

**Zero lines removed in either `_tools` file**, again, and again that is
load-bearing rather than reassuring. See Part 2b.

## Part 2b - The collision happened again, and this time nothing was lost

```
10:46  qa-2026-12-04 takes the lock, note=arrival-check
10:49  it writes tree-arrival.tgz to its scratch directory
       ... and does nothing else, ever
17:03  this pass reads the lock: 6h17m old, scratch frozen 6h14m, no write
       anywhere in the tree since 11-29. Takes it over with the reason in
       the note field, per the 11-29 instruction to read the holder's
       scratch directory rather than the lock's mtime
17:03  arrival snapshot, baseline: FAIL, ticker_month
17:14  writer 01 ships, 16 -> 0. Checker green
17:21  a publishing run ships dispatch No 154, rewriting 86 paths
       including index.html, WITHOUT TAKING THE LOCK
17:23  writer 02 installs 2 categories into a seo-check.py re-read at
       the moment of writing
17:48  green, 121 pages, 108 dispatches
```

**The font fix from 11-29b survived on all 121 pages, including Nº 154.**
That is the finding. The 11-29b pass shipped a 120-page head change and
predicted it would be absent from the next dispatch unless the checker forced
the builder to match, because `_qa_tmp/build-nNNN.py` types the whole `<head>`
as a literal and takes only the body tail from a template. Today was the next
publishing run. `grep -l "onload=\"this.media='all'\"" *.html` returns **121**,
and the brand-new page carries the preload, the non-blocking stylesheet and the
`<noscript>` fallback. **The mechanism is not a theory any more.** An invariant
shipped in the same hour as its fix propagated that fix into a page written by
a different process five days later, with nobody supervising either one.

**The ticker fix, by contrast, was correct and transient.** The publishing run
recomputed the span to `1 NEW DISPATCH THIS MONTH`, which is right, and that is
the version that is live. Writer 01 reports "already states 1 for 2026-12,
nothing to do" against the new tree, which is the shape an idempotent writer
should have: it agrees with a correct answer it did not produce.

**And `seo-check.py` gained 52 lines and lost none across a window in which
another process rewrote 86 files.** Writer 02 re-read the file at the moment it
wrote it, so it built its output from the file as the publishing run had left
it. A writer generating from the 17:03 snapshot would have been writing over a
tree six minutes older than itself.

**On the lock.** It was taken over on evidence, not on a timer: a holder six
hours idle, a scratch directory holding one file written at 10:49, and no write
anywhere in the tree for five days. The reason is in the lock's note field,
which is the 11-29b habit and the only thing that makes a takeover auditable.
The publishing run then wrote straight through it. **That is now twice in a
row that a publishing run has written while an SEO pass held the lock**, and
the honest reading is unchanged from 11-29b: the lock describes intent, and
what actually protects the tree is that every writer re-reads its target
immediately before writing, plus an invariant over anything that matters.

## Part 3 - For you

1. **`0 NEW DISPATCHES THIS MONTH` is what an honest ticker says on the first
   days of a month, and it reads like a dead site.** It said exactly that for
   seven minutes today before Nº 154 made it `1`. The claim is structurally
   rot-prone: it is false on every day of a month before that month's first
   dispatch ships, which this month was four days. Three repairs, and the
   checker can hold any of them. Keep it and accept the first-of-the-month
   reading, which is what happens today. Name the month (`16 DISPATCHES IN
   NOVEMBER`), which is never false but stops being a freshness signal. Or go
   rolling (`N NEW DISPATCHES IN THE LAST 30 DAYS`), which is almost never
   zero and never rots on a boundary, and which needs `ticker_month`
   rewritten from a month predicate to a window predicate. **Which?** An
   unattended pass should not redefine another pass's invariant to make a copy
   decision.
2. **Twenty-eight days until `copyright_year_stale` and
   `masthead_year_stale` both go red on every page.** This is by design and it
   is worth knowing the date. On 2027-01-01 the checker fails until one `sed`
   moves 119 footers and `feed.xml`, and `VOL. 04 . 2026` is a second decision
   because nothing on the site says what increments the volume number: does
   Vol. 04 of 2026 become Vol. 05 of 2027, or Vol. 01? **Deciding that now
   turns a January outage into a January one-liner.**
3. **The `knowsAbout` grounding is now a small, finite decision rather than a
   policy question.** The table is in
   `_tools/knowsabout-grounding-2026-12-04.txt`. It is deliberately not
   applied, because **not one of the twelve is a pure identity**: five are
   compounds that honestly ground as two entities rather than one, which
   changes the list's length and not only its contents; four narrow or widen
   what the node means (`Payment fraud` as Credit card fraud says less than
   the author node means, `E-commerce operations` as E-commerce says more);
   and `Product catalog operations` has nothing worth pointing at. **Ten passes
   were right to leave this. What was missing was the data, and that part is
   done.** Nine of the twelve need no new IRI at all, so the policy answer only
   decides `AI agents` (Q132451509, verified, Wikipedia article present) and
   `No-code development` (Q60741440, verified, and a near miss: the item names
   a class of platform, the string names a practice).
4. **A quarter of every byte this site serves is eight stylesheets repeated
   121 times.** 3,649,959 bytes of inline CSS against 15,613,155 total, in
   eight distinct payloads, one of which is byte-identical on 75 pages. A
   reader going from one dispatch to the next re-downloads 28,204 bytes they
   already have. One shared external stylesheet takes the typical dispatch from
   about 130KB to about 101KB and makes the CSS free from the second page view
   onward, at the cost of one request on the first. It is a build change, it
   would have to be inherited by a builder that types the `<head>` as a
   literal, and an unattended pass that got it wrong would unstyle the site, so
   **it needs you.** The same measurement says inline JSON-LD is another 19.3%
   and that is earning its keep.
5. **`Organization.sameAs` still resolves nothing.** Eleventh pass to raise it.
   The publisher node lists `https://dugong.live`, its own `url`, and nothing
   else. **Needs you to supply LinkedIn, X, GitHub or Crunchbase URLs**, and
   `twitter:site` and `twitter:creator` are still absent on all 121 pages for
   the same reason and the same handles answer both.
6. **The newsletter form still tells the reader they subscribed when nothing
   happened.** Eleventh pass. `index.html` carries an `onsubmit` that calls
   `preventDefault()`, writes `subscribed`, clears the field and sends the
   address nowhere, beside fine print claiming `4,200 readers`. Still the most
   reader-facing content defect on the site and still the one thing no
   unattended pass should decide.
7. **The homepage still tells every reader that 154 dispatches are published.
   108 are.** The first hero stat reads the issue number over the label
   `dispatches published`, and `hero_masthead` pins that number to the issue
   number on purpose, so the number is not the bug: the label is. The archive
   starts at Nº 47 and the gap has been 46 across five reports because both
   numbers grow together. Still one word or one number: relabel it
   `issues published`, or set it to the 108 the site can count.
8. **Which keyword list is a page's topic set?** Unchanged from 11-29-2. The md
   twin and the `BlogPosting` keywords agree exactly; `<meta name="keywords">`
   is a different list on most pages and not even a superset on 35 of them.
   Google has ignored the meta tag for ranking since 2009, so the consequence
   is that an answer engine reading the md gets a different topic set than one
   reading the head, on a site that points at itself from `llms.txt` for
   exactly that reason.
9. **`totalTime` says two hours on one dispatch and nine or ten minutes on the
   rest.** Unchanged and deliberately untouched.
   `how-to-fix-shopify-shipping-rates-that-ignore-product-dimensions` carries
   `PT2H` against a house spread of PT6M to PT11M. Either one page is wrong or
   104 are writing reading time into a task-time field.
10. **Font files are still a second origin.** The stylesheet is off the
    critical path since 11-29b and the faces still come from
    `fonts.gstatic.com`. Self-hosting or subsetting the three families removes
    it; both are build changes. Also still open: `og:image` is the same banner
    on all 121 pages, and no page carries an `@media print` block.
11. **A byte-compiled copy of the checker is still tracked in git**,
    `_tools/__pycache__/seo-check.cpython-310.pyc`. One `git rm --cached` fixes
    it permanently and needs a shell where deletion works. Every pass that runs
    the checker dirties a tracked binary it never meant to touch.
12. **Fifteen days of work is uncommitted.** `git status` shows well over 200
    entries against a last commit of `98851e3`, and that now includes
    dispatches Nº 151 to Nº 154, several QA passes, three publishing runs, the
    11-29 and 11-29-2 SEO passes and this one. **No autonomous run has ever
    pushed, by deliberate precedent, and none should start without you saying
    so.** One `git add -A && git commit && git push` from a normal shell
    publishes all of it, and **none of this is live until that happens**,
    including the non-blocking font change from 11-29b, which is still the one
    change on this site in weeks that a reader would feel.
13. **Unchanged editorial items.** The two author pages give the same `author`
    pill two different colours. The ticker writes its separator two ways. One
    `headline` names its article by company, a phrase its `<h1>` never says.
    Thirteen dispatches carry a second name in one to ten cards. Nº 137 is
    still filed in returns and refunds with its own cross-links pointing at
    shipping, unchanged since 10-31. The homepage featured card still cuts the
    author's job title in half, measured on 11-25 as zero SEO value against a
    20px byline growth at 320, 360 and 390, so the string is untouched.

## Note for the next run

**The invariant-in-the-same-pass rule is proven, not argued.** 11-29b shipped a
120-page head change with a check over it and predicted the check would be the
only reason the change survived the next publishing run. The next publishing
run was today. All 121 pages carry it, including the one written from scratch at
17:21. Keep doing that: a head-level change without a check in the same pass
has a one-day half-life on this site.

**Assert your plant landed before you believe your check.** Three of eleven
plants in this pass were no-ops, each reporting PASS, each looking exactly like
a check with a hole in it. One `grep` for the planted string after the `sed`
distinguishes the two cases in a second. Chasing the third no-op is what found
a check that read 46 of 119 pages, so the habit is not only about saving time.

**Look for claims that no rendition can disprove.** 11-25 found a field right
on 104 pages and unverified. 11-29 found a number written five times and
checked only against itself. This pass found the layer under both: **a claim
every rendition agrees on, nothing reads, and the calendar has already
falsified or will.** Three exist on this site, one was red on arrival, and the
other two go red on New Year's Day. When a sweep for a class turns up members
nobody had counted, count the whole class before fixing the one that is loud.

**And the two-spelling lesson generalises past copyright.** This site writes
the same glyph as a literal character and as an HTML entity, in a ratio of 46
to 73 for `(c)` and 559 to 1,008 for the ticker separator, with no rule about
which. **Any check that matches a glyph on this site reads a fraction of the
pages unless it is written for both spellings**, and the fraction it misses is
invisible, because the pages it does read pass. That is worth a sweep of the
existing categories by someone with an hour: this pass found it in a check four
minutes old and has no reason to think it is the only one.
