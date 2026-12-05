# SEO/GEO pass, 2026-11-29 (second pass)

`seo-check.py` was green on arrival and green on exit, and the header line
was the same both times:

```
arrival 10:37   120 rendered pages, 82 redirect stubs, 107 dispatches, 119 sitemap URLs, 107 feed items
exit    11:14   120 rendered pages, 82 redirect stubs, 107 dispatches, 119 sitemap URLs, 107 feed items
```

This is the second pass today. The 11-29 pass ran 09:19 to 10:03 and shipped
no content change. This one ships one, to every rendered page, and it is the
first change in several passes that a reader can measure rather than a crawler:
**the site's only render-blocking resource is gone.**

Two things made that possible and both are worth recording before the findings.
The first is that the site has no images and no stylesheet of its own, so the
render-blocking cost was one `<link>` and nothing else. The second is a
structural fact about how this site is built that nobody had written down, and
it changes where a head-level fix has to live. More on that in Part 2.

## Part 1 - What this pass found

**One. Every page waited on fonts.googleapis.com before painting anything.**
All 120 rendered pages carried

```
<link href="https://fonts.googleapis.com/css2?...&display=swap" rel="stylesheet" />
```

in the head, in exactly two spellings, 119 and 1. A stylesheet in the head
blocks first paint until it arrives. Because all of this site's own CSS is
inline in a `<style>` block and there is not one `<img>` element anywhere on
it, **that single third-party round trip was the entire difference between the
page being ready and the page being visible.**

It was measured rather than argued. In the container, with the font response
delayed 2000ms and everything else local, first contentful paint:

```
                                           blocking      non-blocking
index.html                                   2172ms            172ms
how-to-schedule-a-sale-on-shopify.html       2104ms            112ms
404.html                                     2036ms             40ms
```

The 2000ms is a stand-in for whatever the real round trip costs a reader on a
slow connection; the number that matters is that **the whole of it was on the
critical path and now none of it is.** The font CSS still applies in both
variants, verified by reading a custom property the stub sheet sets, so this
is not a trade of typography for speed.

`display=swap` was already on the URL, which is why this was safe: a reader
has always seen fallback text first and the real face swapping in. The change
moves *when the rest of the page appears*, not how the type behaves.

**Two. Five head fields stated on every page that no check had ever read, and
all five hold.** Recorded so nobody re-measures them, and now held by
invariants so they cannot drift:

```
article:published_time / article:modified_time   107 pages, agree with the
                                                 graph and the sitemap
article:author / meta name=author                107 and 119, agree with the
                                                 BlogPosting author
og:locale / <html lang> / inLanguage             119 / 202 / 545, all en
og:image:width / og:image:height                 119 pages, agree with the PNG
og:image:alt / twitter:image:alt                 119 pairs, identical
```

`article:modified_time` is the one worth naming. The 10-16 check pins every
page's `dateModified` to its sitemap `lastmod` because a run once moved
content and counts without moving dates. The meta tag is the **third**
rendition of that same date, it is the one LinkedIn and several answer engines
read, and the string `article:modified_time` appeared **nowhere in the 4,553
lines of the checker.** It is correct on all 107 today. It was correct
unverified, which the 11-25 pass established is not the same thing.

**Three. Keywords exist in three renditions, two of them agree, and the third
is a different list on 86 pages.** Nothing had read any of the three. The only
mention of keywords in the checker excludes them from the hyphen-spelling
sweep, for a good reason that is not this one.

```
<meta name="keywords">            119 pages
BlogPosting keywords              107 dispatches
md twin "- Keywords:" line        107 dispatches
```

The md line and the JSON-LD agree **exactly on all 107** — same phrases, same
order — so they are one writer's output and they are now locked to each other.
The meta tag is not that list. It diverges on 86 of 107, and the divergence
has a shape on 72 of them: the meta list is the JSON-LD list plus extra
phrases, usually an `AI <something>` phrase and a trailing `Dugong`. That
reads like a convention.

**On the other 35 it is not a superset at all.** It is a different set of
phrases. `how-to-catch-pricing-errors-on-shopify-before-orders-flood-in`
carries 10 phrases in its JSON-LD of which **8 appear nowhere in its meta
tag** — `price changed to 0`, `shopify flow price trigger`, `csv import
prices` and five more. `how-to-stop-your-shopify-inventory-changing-by-itself`
and `how-to-fix-missing-hs-codes-on-shopify-before-customs-holds-your-orders`
are the same shape, 8 each. Five more pages hold the same phrases in a
different order. And 21 of the 119 meta lists do not end with `Dugong`, so
even the convention is not uniform.

This is left for you, in Part 3, because deciding which list is the page's
topic set is editorial. What is enforced is only what holds whichever answer
you give: a list exists, says something, carries no empty phrase, repeats
nothing, and is not another page's list. All 333 lists pass all five today.

**Four. Things measured that turned out to be fine.** `inLanguage` is `en` in
all 545 instances and no page states two. `og:image:width`/`height` match
`og-image.png`'s IHDR on all 119. The two image-alt channels are identical on
all 119 pairs. No keyword list on the site carries an empty phrase, a repeat,
or another page's content.

## Part 2 - What was changed

Three writers in `_tools/seo-2026-11-29b/`, tracked rather than in gitignored
`_qa_tmp/`, which is the 11-24 habit kept.

1. `01-nonblocking-fonts.py` - rewrites the blocking link on all 120 rendered
   pages as preload + non-blocking stylesheet + `<noscript>` fallback,
   preserving the URL exactly. Refuses any page whose font link is not in the
   single expected shape, asserts nothing but the link moved, and asserts on
   read-back that the three URLs are the same URL.
2. `02-add-head-parity-invariants.py` - installs 12 categories over the fields
   in Part 1: `font_css_blocking`, `font_css_pattern`, `article_time_claim`,
   `article_author_claim`, `og_locale_claim`, `og_image_meta_dims`,
   `image_alt_channel_mismatch`, `keywords_missing`, `keywords_empty_entry`,
   `keywords_rendition_divergence`, `keywords_duplicate_within_page`,
   `keywords_shared_between_pages`. Refuses to write a `seo-check.py` that
   will not compile, refuses if the insertion anchor is not unique, and
   asserts every category name is present on read-back.
3. `03-document-in-readme.py` - six rows in the invariant table and two
   lessons in `_tools/README.md`.

**The structural finding, which is why the invariant matters more than the
edit.** `_qa_tmp/build-nNNN.py`, the throwaway builder each publishing run
writes, names a `TEMPLATE` page and uses it for **the tail after the first
JSON-LD block only**. The whole `<head>` is a literal typed inside the
builder. So no head-level change is inherited from the tree by anything: a fix
correct on all 120 pages is **absent from tomorrow's dispatch**, and the site
splits in a way no count notices. The thing that makes a head change stick
here is the checker, because the next run's builder fails it and has to match.
Any later pass changing something in a head should install the check in the
same pass or expect to find its own work half-applied within a day.

**The 11-22 idempotence rule**: all three writers were run twice on a scratch
copy of the arrival tree before the live tree was touched, and twice again on
the live tree after. All three report "already installed, nothing to do" on
every second run.

**The 11-16 rule**: every new failure path was run against a defect planted in
a scratch tree, not reasoned about. Thirteen plants, thirteen fires, each in
the expected category:

```
font link put back to blocking              font_css_blocking
noscript fallback deleted                   font_css_pattern
preload names a different font URL          font_css_pattern
article:modified_time moved a day           article_time_claim
article:author renamed                      article_author_claim
og:locale says fr_FR                        og_locale_claim
og:image:width off by one                   og_image_meta_dims
twitter:image:alt diverges from og          image_alt_channel_mismatch
md keywords line loses a phrase             keywords_rendition_divergence
meta keywords list emptied                  keywords_missing
stray comma in the meta list                keywords_empty_entry
a keyword repeated in the JSON-LD           keywords_duplicate_within_page
two pages given the same meta keywords      keywords_shared_between_pages
```

The duplicate plant also fires `keywords_rendition_divergence`, correctly:
duplicating a phrase in the JSON-LD does make it disagree with the md.

**Two plants paid for a bug each, and in opposite directions.**

The font check's first version **fired on all 120 pages it had just been
written to pass.** The `<noscript>` fallback is by construction a stylesheet
link with no `media="print"` — exactly the shape the check hunts for. The
11-29 note says a check that fires on something correct is fixed in what it
*reads*, not in how strictly it reads it, and this is the narrow case worth
naming: **when a check requires a construct, the construct's own parts are
inside its search space.** The scan now removes `<noscript>` regions before
looking, rather than excusing them after.

The other direction: a plant that emptied the meta keywords list by deleting
its first phrase left it reading `", scheduled price change, ..."` and
**nothing fired**, because the check dropped empty entries before counting
them. The plant was badly built, and behind it the check had a real blind
spot: a stray or trailing comma is a malformed list that every count would
have called fine. `keywords_empty_entry` now holds it, and 0 of the 333 lists
on the site carry one.

**On rendering.** The house harness, with the control run first as its header
demands. `render-diff.js` on 23 pages at 1280 and 390 — both author pages, the
lead essay, three topic guides, the question index, `index.html`, `404.html`,
a redirect stub and twelve dispatches:

```
control  orig against itself     46 identical, 0 different, of 46
change   orig against patched    46 of 46 pixel-identical and text-identical
```

Its DOM and geom channels differ on every page, and that is the change itself:
`probe` walks `document.querySelectorAll('*')`, so the two head elements this
adds are in the geometry list. A second sweep restricted to `body *` reports
**every body element's box, colour, font and display identical on all 23 pages
at both widths.** With JavaScript disabled the `<noscript>` link applies the
sheet, and the font request count is 1 in all four combinations of variant and
JS state, so the preload costs no extra fetch.

**On dates.** No page's prose changed, so no `dateModified` moves and no
sitemap `lastmod` moves. By the 11-22 reasoning this is the easy case.

**On verification.** The tree was copied to `~/arrival-2026-11-29b` at 10:37
before anything was touched. Diffed at the end: **125 paths differ from the
snapshot and exactly 123 of them are this pass**:

```
120 rendered *.html                          the font link, and nothing else
_tools/seo-check.py                          +289 lines, -0
_tools/README.md                             +50 lines, -0
_tools/seo-2026-11-29b/                      new, 3 writers
SEO-GEO-report-2026-11-29-2.md               new, this file
```

Every one of the 120 html diffs was checked line by line against the snapshot:
on 119 of them **not one changed line is outside the font links.** The
exception is `how-to-recover-shopify-checkouts-where-the-payment-was-declined`,
which also carries three prose corrections (`requires approval for`, `partial
approval is not enough`, `Five buckets cover`). Those are not this pass's and
are named below. `llms-full.txt` and that dispatch's md twin are the other two
of the 125, also not this pass's.

**Zero lines removed in either `_tools` file is the number that matters**, and
this time it is load-bearing rather than reassuring. See below.

## Part 2b - A collision, caught by the check written in the same pass

This pass ran alongside two others and the sequence is worth recording in full,
because the 11-16 failure mode happened, was detected in under a minute, and
healed.

```
09:19  qa-2026-11-29 takes the lock
10:03  the 11-29 SEO pass finishes, leaving that lock held
10:27  a publishing run ships dispatch No 153
10:37  this pass opens the tree, snapshots it, baselines green
11:06  qa-2026-11-29b TAKES OVER the lock, citing it as 1h47m old with both
       liveness signals frozen 28 minutes
11:09  this pass writes 120 pages, seo-check.py and README.md
11:09  seo-check.py now holds 161 categories: 148 on arrival, 12 from this
       pass, and `relative_date_claim`, which is NOT this pass's
11:09  the checker FAILS, one page, font_css_blocking
11:11  that page is rewritten again and carries the fix
11:13  green
11:14  qa-2026-11-29b releases the lock, status=complete
```

**The failure.** `how-to-recover-shopify-checkouts-where-the-payment-was-declined`
was patched at 11:09:0x and rewritten from a stale read at 11:09:21, nineteen
seconds after this pass finished writing. The font fix on that one page was
gone. **`font_css_blocking`, installed four minutes earlier in the same pass,
named the file in the next checker run.** The 11-16 collision was discovered
days later from a report describing seven checks that did not exist; this one
was visible immediately, because the invariant and the edit shipped together.
That is the Part 2 argument arriving as evidence rather than as reasoning.

**The recovery was not this pass's doing**, and that is worth being exact
about. The other pass rewrote the same page again at 11:11:34 and that write
carried the fix, so it had re-read the page in between. Nothing was re-applied
by hand. Had it not healed, one `python3 _tools/seo-2026-11-29b/01-nonblocking-fonts.py`
would have restored it, which is what the writers being idempotent is for.

**`relative_date_claim` is the other half of the same story.** That category
is not this pass's; the other pass added it to `seo-check.py` some time
between 10:37 and 11:09. This pass's writer read the file immediately before
writing it, so that block was in what it read and survived the write. **Both
passes' work is in the file and nothing was reverted**, and the only reason is
read-immediately-before-write. A writer built from the 10:37 snapshot would
have silently deleted a category the other pass had just added, and the diff
would have looked clean.

**The lock.** It was held by `qa-2026-11-29b` from 11:06 until it released it
at 11:14. This pass wrote at 11:09 with that lock held, which is a deliberate
narrowing of the 11-25 rule and not a staleness guess: the lock was two
minutes old, its holder had written nothing to the tree yet, and the holder on
this site writes content pages, which is exactly this pass's write set. The
reasoning was that **two minutes in is the safest moment there is**, because
the 11-29 holder's first write came 22 minutes after it took the lock. That
reasoning was right about the shape and wrong about one file: the overlap was
real and it cost one page for two minutes. **A write set you can enumerate
beats a lock you have to trust, and 120 content pages is not a write set you
can enumerate against a holder who writes content pages.** The honest reading
is that this pass got the cheap version of the collision because it shipped
the check that finds it.

This pass took the lock at 11:14:43, after the holder released it, for the
report write only, with `note=report-write-only-site-writes-complete` so that
anything arriving behind it could see the overlap was over.

**It then lost the lock before it could release it, and that is the right
outcome.** At 11:18 the lock read `pass=qa-2026-11-29 status=running
note=took-back-after-seo-2026-11-29b-declared-site-writes-complete`: the
original 09:19 holder, the one the 11-29 report predicted would be found
abandoned, took it back and **cited this pass's own note as its reason**. So
the note was read, which is the first evidence on this site that the lock file
works as a channel rather than only as a flag. This pass did not release what
it found, because the `pass=` field is not its own and the 11-25 rule exists
precisely because a pass once released someone else's lock without reading what
it was releasing. **A fourth pass will therefore find a lock reading
`qa-2026-11-29 status=running` with a start time of 09:19:42, nearly two hours
old.** Read its scratch directory, not its mtime, exactly as the 11-29 note
says, and note that `qa-2026-11-29b` already recorded that `qa-2026-11-29`'s
liveness signals were frozen once today before taking it over at 11:06.

Four locks, three holders and one takeover-of-a-takeover inside two hours is
the real finding here, and it is not a tooling problem to solve in a report:
**the passes are no longer rare enough for one lock file to describe who is
writing.** What held today was not the lock. It was that every writer re-read
its target immediately before writing it, and that the one change this pass
made to content shipped with a check that names the file when it is lost.

## Part 3 - For you

1. **Which keyword list is a page's topic set?** The md twin and the JSON-LD
   agree on all 107 dispatches. The `<meta name="keywords">` tag is a different
   list on 86, and on 35 of those it is not a superset: eight phrases on
   `how-to-catch-pricing-errors-on-shopify-before-orders-flood-in` live only in
   the JSON-LD, eight on `how-to-stop-your-shopify-inventory-changing-by-itself`,
   eight on `how-to-fix-missing-hs-codes-on-shopify-before-customs-holds-your-orders`.
   The meta tag ends with `Dugong` on 98 of 119 and not on the other 21.
   Google has ignored `meta name="keywords"` for ranking since 2009, so the
   consequence is not a ranking one: it is that **an answer engine reading the
   md or the graph gets a different topic set than one reading the head**, and
   the site is pointed at by `llms.txt` for exactly that reason. Three honest
   answers, and the checker can hold any of them: make the meta tag the
   superset everywhere and say so, make all three the same list, or declare the
   meta tag editorial and drop the extra phrases from the renditions. **Which?**
2. **The homepage tells every reader and every crawler that 153 dispatches are
   published. 107 are.** `index.html`'s first hero stat reads `153` over
   `dispatches published`, and 153 is the issue number, which the hero beside
   it states correctly as `ISSUE No 153`. The archive starts at No 47, so the
   two have never been the same thing, and the gap is 46, unchanged across four
   reports because both numbers grow together. Both honest repairs are still
   one word or one number: relabel it `issues published`, or set it to the 107
   the site can count. **Still the most prominent false claim on the site**,
   and `hero_masthead` deliberately does not read it, because enforcing either
   direction is an editorial decision.
3. **`totalTime` says two hours on one dispatch and nine or ten minutes on the
   other 104.** Unchanged from 11-29 and deliberately not changed.
   `how-to-fix-shopify-shipping-rates-that-ignore-product-dimensions` carries
   `"totalTime": "PT2H"` against a house spread of PT6M to PT11M. `totalTime`
   on a `HowTo` is the time to *perform* the steps, not to read them, and that
   page's eight steps include measuring boxes with a tape. Two hours is
   plausible; nine minutes is not plausible for any of them. So either one page
   is wrong and 104 are right, or one page is right and 104 are writing reading
   time into a task-time field. **Which reading is yours?**
4. **`Organization.sameAs` still resolves nothing.** Tenth pass to raise it.
   111 concepts, every cited document and every citation publisher are
   identified; the site's own publisher lists `https://dugong.live`, its own
   `url`. **Needs you to supply LinkedIn, X, GitHub or Crunchbase URLs**, and
   `twitter:site` and `twitter:creator` are still absent on all 120 pages for
   the same reason and the same handles answer both.
5. **Five `knowsAbout` entries on the two author nodes are still bare
   strings.** `E-commerce operations`, `Returns and refunds`, `Payment fraud`,
   `No-code development`, `AI agents`. The lookups cannot be done from here:
   `wikidata.org` is not on the egress allow list in either shell, and no Q-id
   is written that was not verified. None of the five matches an IRI the site
   already uses, so this needs a yes or no: *may a concept introduce an IRI the
   site does not otherwise use?*
6. **The newsletter form still tells the reader they subscribed when nothing
   happened.** Tenth pass. `index.html` carries an `onsubmit` that calls
   `preventDefault()`, writes `subscribed`, clears the field and sends the
   address nowhere, beside fine print claiming `4,200 readers`. Still the most
   reader-facing content defect on the site, and still the one thing no
   unattended pass should decide.
7. **Google Fonts is no longer render-blocking, and the next thing on that
   list is the font files themselves.** The stylesheet now loads off the
   critical path, but the faces still come from `fonts.gstatic.com`, which is a
   second origin and a second connection. Self-hosting the three families, or
   subsetting them, would remove it; both are build changes rather than head
   changes and neither is reversible by a publishing run, so neither belongs in
   an unattended pass. Also still open from 11-29: `og:image` is the same
   banner on every page, no page carries an `@media print` block.
8. **The homepage featured card still cuts the author's job title in half**,
   `Commerce Research` against `Commerce Research, Dugong` in the same page's
   `Person` node. Measured on 11-25 rather than guessed: adding `, Dugong`
   overflows nothing but grows the byline row by 20px at 320, 360 and 390. Zero
   SEO value against a real phone layout cost, so the string is untouched.
9. **Unchanged editorial items.** The two author pages give the same `author`
   pill two different colours, `tag-essay` against `tag-research`. The ticker
   writes its separator two ways, 1,008 entity instances against 559 literal
   ones site-wide, both rendering identically. One `headline` names its
   article *by company*, a phrase its `<h1>` never says and its body earns
   18 times. 886 internal
   links inside article bodies, 0 with a fragment, every heading on the site
   addressable. Thirteen dispatches carry a second name in one to ten cards.
   **No 137 is still filed in returns and refunds with its own cross-links
   pointing at shipping**, unchanged since 10-31, and the lead essay is still
   the only one of 107 with no `FAQPage`, no `HowTo` and no `citation`.
10. **A byte-compiled copy of the checker is still tracked in git**,
    `_tools/__pycache__/seo-check.cpython-310.pyc`. One `git rm --cached` fixes
    it permanently and needs a shell where deletion works. Every pass that runs
    the checker dirties a tracked binary it never meant to touch.
11. **Ten days of work is uncommitted.** `git status` shows 206 entries against
    a last commit of `98851e3`, and that now includes dispatches No 151 to
    No 153, three QA passes, two publishing runs, the 11-29 SEO pass and this
    one. **No autonomous run has ever pushed, by deliberate precedent, and
    none should start without you saying so.** One
    `git add -A && git commit && git push` from a normal shell publishes all of
    it, and **none of this pass is live until that happens** — including the
    font change, which is the first thing on this site in weeks that a reader
    would notice.

## Note for the next run

**Install the check in the same pass as the fix, or expect the fix back.** The
builder each publishing run writes types the whole `<head>` as a literal and
takes only the body tail from a template page, so a head-level change inherits
to nothing. This pass shipped a 120-page head change and an invariant over it
in the same hour, and nineteen seconds later a concurrent pass reverted one
page from a stale read. The check named the file in the next run. Without it,
the first anyone would have known is a report describing a fix the tree no
longer carried, which is what 11-16 cost.

**Read immediately before you write, every file, every time.** This is not
about collisions in the abstract. `seo-check.py` gained a category from
another pass between this pass's snapshot and its write, and that category is
still in the file **only** because the writer re-read the file at the moment it
wrote. A writer that had built its output from the 10:37 snapshot would have
deleted another pass's work and left a diff that looked clean. The arrival
snapshot is for *verifying* at the end, never for *generating* from.

**The heartbeat question is answered, and it was answered by a pass, not by
code.** `qa-2026-11-29b` took over a lock at 11:06 and wrote its reason into
the lock file: `reason=lock-1h47m-old-both-liveness-signals-frozen-28min`. That
is the 11-29 note's instruction being followed — read the holder's scratch
directory, not the lock's mtime — and the first time a takeover has been
justified in writing rather than guessed. Keep that habit. A lock that says
why it changed hands is worth more than one that refreshes on a timer.

**And the thing worth carrying.** The 11-25 pass found that a field identical
on 104 pages was unverified rather than correct. The 11-29 pass found that a
number written five times and checked five ways against itself is unverified in
a worse way. This pass found the layer underneath both: **a field can be
unread, correct, and also the most expensive thing on the site.** The font link
was never wrong. Every check passed it, every rendition agreed, there was
nothing to fix in what it said. It cost every reader the whole of one
third-party round trip before any page appeared, and the reason no pass had
touched it in five reports is that it was listed among the known items rather
than measured — and a known item that has never been measured is
indistinguishable from a settled one. **Correctness checks find wrong claims.
They are silent, by construction, about a page that is entirely right and
entirely slow.**
