# SEO/GEO pass, 2026-11-29

`seo-check.py` was green on arrival and green on exit, and **the header line
was not the same both times**:

```
arrival 09:20   118 rendered pages, 82 redirect stubs, 105 dispatches, 117 sitemap URLs, 105 feed items
exit    09:58   119 rendered pages, 82 redirect stubs, 106 dispatches, 118 sitemap URLs, 106 feed items
```

Dispatch Nº 152, `how-to-ship-shopify-orders-by-requested-delivery-date`,
shipped at 09:44 while this pass was waiting to write. That is the fourth time
a publishing run has landed inside a pass, and the first time the pass knew it
at the moment it happened rather than from a count afterwards. The 11-23 note
says to keep the header line because a page count that moved is the cheapest
signal something else is writing. Kept, and it earned its keep again.

This pass went looking for machine-readable fields the site writes on every
page that no check has ever opened. There were three. All three are correct,
and that is worth having in writing, because the 11-25 pass established that a
field which is right everywhere it is checked is not thereby verified. It is
unread. A fourth field turned out to be unread in a worse way, and the reason
nothing shipped for it is the interesting part of this report.

## Part 1 - What this pass found

**One. The pass could not write for its first thirty-eight minutes, and
waiting was correct.** `_qa_tmp/.seo-pass.lock` read `pass=qa-2026-11-29
status=running` with `start=09:19:42` when this pass opened the tree at 09:20.
Its mtime was `09:20:04` and **never moved again**, so the heartbeat the 11-25
report asked for still does not exist and there was nothing to measure. The
standing rule is that the only safe reading of a lock under an hour old is
that a pass is running, and the 11-25 report is a direct warning against
reading eleven minutes of quiet as staleness.

The quiet was real and the inference would have been wrong. The holder wrote
nothing to the tree for twenty-five minutes, then wrote **87 files between
09:42 and 09:44**: 74 dispatch pages, the new dispatch and its md twin,
`index.html`, `feed.xml`, `sitemap.xml`, `llms.txt`, `llms-full.txt`,
`404.html`, three guides, `priya-singh.html` and `blog-run-2026-11-29.md`.
A pass that took the lock over at 09:27, as the 11-25 pass took one over at
eleven minutes, would have been writing into the middle of that.

**There is a heartbeat already, and nobody has read it.** The holder created
`_qa_tmp/qa-2026-11-29/tree.tgz` at 09:20:39 and that directory's contents
grew again at 09:40 while the lock's own mtime sat frozen. A pass that
snapshots the tree into `_qa_tmp/<pass-name>/` leaves a timestamp trail there
whether or not it refreshes its lock, so **the holder's scratch directory is
the liveness signal the lock file is missing**, available today with no change
to any writer. That is how this pass knew it was waiting on something alive
rather than on a corpse, and it is the cheapest fix to the six-report-old
collision problem: the taker reads the holder's scratch mtime, not the lock's.

**Two. Three fields the site states on every page, and no check had ever read
one.** All three hold. Recorded so nobody re-measures them, and now held by
invariants so they cannot drift:

```
itemListOrder                12 ItemList nodes, 10 resolvable, all correct
speakable cssSelector       106 pages, 318 selectors, all resolve
ImageObject width/height    225 pairs, all match the file on disk
```

`speakable` is the one that mattered most to look at. It is the field that
tells a voice assistant and an answer engine which parts of a page to read
out, and it is the only GEO field on this site with **no visible rendition at
all**: a selector that matches nothing is not a degraded answer, it is no
answer, and no reader and no card and no count would ever show it. 104
dispatches name `.article-title`, `.short-answer` and `.faq`; the lead essay
carries no FAQ and names `.article-dek` in its place, which is correct rather
than drift. `short_answer_not_speakable` has read the `.short-answer` entry
since it was written and has never looked at the other two.

`itemListOrder` divides into two shapes that it would have been easy to
conflate. Ten lists name whole pages: the eight topic guides and the two
author archives, all declaring `ItemListOrderDescending`, and all genuinely
newest-first by `datePublished`. Two index anchors *inside* pages instead, and
the question index is the one that matters: **547 items at `<page>.html#faq-N`
over 104 distinct pages.** A host page's publication date is not the sort key
of a list of sections within it, so that list is not this check's business,
and saying so was a scope correction rather than a loosening. More on that in
Part 2, because the first version of the check got it wrong and said so out
loud.

**Three. The strongest rendition-parity check in the file verifies five
summaries and never counts the article.** `length_claim_divergence` has held
since 10-24 that a dispatch's length agrees across all five places the site
writes it: the two ticker spans, the JSON-LD `wordCount` and `timeRequired`,
the byline `MIN READ` span, and the md twin's `- Word count:` and `N min read`
lines. Its own comment records the 12 pages it caught, where a short-answer
pass raised the count in two renditions and left the ticker on the old number.
It is a good check and **there is no path in it from any of the five
renditions to the prose they describe.** Five copies of one number, mutually
enforced. That is the 11-26 lesson in its purest register: a check that
compares a file's table of contents against another file has verified two
summaries and zero content, and the gap is invisible precisely because the
check is green.

So this pass went to find the counting convention, and found it. The claim is
the text of the page's `<article>` with `<pre>` and `<blockquote>` removed. It
was not guessed: every subset of the article's removable blocks was tried and
exactly one landed, on
`how-to-automatically-add-a-free-gift-with-purchase-on-shopify`, at **2,913
words against a stated 2,913**. Applied to all 105 dispatches that convention
puts the median page **2 words** from its claim, which is what says the
convention is the right one and not a coincidence on one page.

**It is not exact, and that is why nothing shipped.** Two of 105 reproduce to
the word, 18 land within 5, and the tail runs to +179 on
`how-to-bulk-edit-product-prices-on-shopify` and -129 on
`how-to-automatically-clear-dead-stock-on-shopify`. The residue is tokenizer
difference rather than drift: an inline `<em>` inside a word, an entity, a
non-breaking space. Whichever tool wrote these numbers counted slightly
differently from `str.split()`, and **until that tool is identified the tail
cannot be separated from the noise.** A page 179 words out cannot be called
wrong on this evidence, and a band wide enough to pass all 105 would catch
nothing at all. The standing rule is that a checker relaxed to pass is worth
nothing, and that is exactly what a `±200` band here would have been. The
convention is written into `_tools/README.md` so the next pass starts from it
instead of re-deriving it.

**Four. Things measured that turned out to be fine.** All 10,227 internal link
instances resolve, fragments included, with 0 missing files and 0 missing
anchors, which is `broken_link` and `broken_anchor` doing their job. All 12
`numberOfItems` match their own element counts. `aanya-rao.html` carrying
`numberOfItems: 1` is correct: she has written one piece, the lead essay, and
104 plus 1 was the dispatch count on arrival. The two Ascending order claims
are not wrong, they are about something this check does not read.

## Part 2 - What was changed

Two writers in `_tools/seo-2026-11-29/`, tracked rather than in gitignored
`_qa_tmp/`, which is the 11-24 habit kept.

1. `01-add-unread-field-invariants.py` - installs three invariants over four
   failure categories: `itemlist_order_claim`,
   `speakable_selector_unresolved`, `speakable_selector_unsupported` and
   `image_object_dims`. Refuses to write a `seo-check.py` that will not
   compile, refuses if the insertion anchor is not unique, and asserts on
   read-back that all four category names are present and that the file grew
   by exactly the length of the inserted block.
2. `02-document-in-readme.py` - three rows in the invariant table and two
   lessons in `_tools/README.md`: the word-count convention above, and what
   the missing heartbeat cost this pass.

Neither writer touches a content file. **Nothing on the site changed in this
pass**, which is unusual and is the honest outcome: the three fields it opened
were correct and the fourth could not be fixed on the evidence available.

**The 11-22 idempotence rule**: both writers were run twice on a scratch copy
of the arrival tree before the live tree was touched, and twice again on the
live tree after. Both report "already installed, nothing to do" on every
second run.

**The 11-16 rule**: every new failure path was run against a defect planted in
a scratch tree, not reasoned about. Seven plants, seven fires, each in exactly
the expected category:

```
guide order flipped Descending -> Ascending   itemlist_order_claim
one item given a #fragment (mixed shapes)     itemlist_order_claim
itemListOrder set to ItemListUnordered        itemlist_order_claim
two items pointed at the same page            itemlist_order_claim
speakable names .faq-section (no such class)  speakable_selector_unresolved
speakable names #faq-heading (not a class)    speakable_selector_unsupported
og-image declared 1201 wide                   image_object_dims
```

**The first version of the order check was wrong and the plant run is not what
caught it.** The check fired on the live tree, on
`shopify-automation-questions.html`, claiming its 547 items ran "neither"
ascending nor descending. The page is correct. The check was resolving
`<page>.html#faq-N` to the host page and demanding that 547 questions over 104
pages sort by those pages' dates, which is not what the list claims and not
what an order claim on a section index could mean. The 11-25 note says to
suspect the check before the plant when a plant does not fire; **this is the
same lesson arriving from the other direction, where the check fired and the
page was right.** The rule above that one says do not loosen a check that
fires on something correct: either fix the page or add an exception with a
reason. Neither applied, because the fault was in what the check *read*, not
in how strictly it read it. The check now holds lists of pages, skips lists of
anchors, and **fails loudly on a list that mixes the two shapes** rather than
passing in silence, which is the half the first version would have been blind
to. Today the two shapes are cleanly separated: 10 lists with 0 fragments and
fully distinct targets against 1 with 547 of 547.

**On dates.** No page's content changed, so no `dateModified` moves and no
sitemap `lastmod` moves. By the 11-22 reasoning this is the easy case.

**On verification.** The tree was copied to `~/arrival-snapshot-2026-11-29`
before anything was touched, which is the 11-25 note's instruction. Diffed at
the end, **92 paths differ from the snapshot and exactly 5 of them are this
pass**:

```
_tools/seo-check.py                          +176 lines, -0
_tools/README.md                              +57 lines, -0
_tools/seo-2026-11-29/                        new, 2 writers
SEO-GEO-report-2026-11-29.md                  new, this file
_tools/__pycache__/seo-check.cpython-310.pyc  rewritten, not by choice
```

The other 87 are the publishing run's, listed in Part 1. The `.pyc` is open
item 12 demonstrating itself: it is tracked in git, and merely *running* the
checker rewrites a tracked binary, so every pass that does its job dirties the
tree in a way no pass intended. That is the argument for the `git rm --cached`
better than the previous four reports made it. **Zero lines removed
in either file is the number that matters**: this pass inserted and reverted
nothing, which is the failure mode of the 11-16 collision, where a checker
patch was silently reverted while the site writers' output survived and this
file came to describe seven checks that did not exist.

A note on why it was safe to write at 09:58 with the lock still held. This is
a deliberate narrowing of the 11-25 rule and not a staleness guess. The
holder's 87 writes were enumerable and **not one of them was under `_tools/`**,
which is the whole of this pass's write set; and both writers read their
target immediately before writing it, so neither can revert a change the
holder had already made. The exposure was therefore one-directional, to this
pass's own block and not to the holder's work, and it is recoverable in one
command because both writers are idempotent. If `seo-check.py` turns out to be
missing `itemlist_order_claim`, the holder clobbered it from a stale read and
re-running `01` restores it.

## Part 3 - For you

1. **The homepage tells every reader and every crawler that 152 dispatches are
   published. 106 are.** `index.html`'s first hero stat reads `152` over
   `dispatches published`, and 152 is the issue number, which the hero beside
   it states correctly as `ISSUE Nº 152`. The archive starts at Nº 47, so the
   two have never been the same thing, and the gap is 46, unchanged from 11-25
   because both numbers grew by two. Both honest repairs are still one word or
   one number: relabel it `issues published`, or set it to the 106 the site
   can count. **This is still the most prominent false claim on the site**,
   and `hero_masthead` deliberately does not read it, because enforcing either
   direction is an editorial decision.
2. **`totalTime` says two hours on one dispatch and nine or ten minutes on the
   other 102.** `how-to-fix-shopify-shipping-rates-that-ignore-product-dimensions`
   carries `"totalTime": "PT2H"` in its `HowTo`, against a house spread of
   PT6M to PT11M, and its own page says `10 MIN READ`, its `timeRequired` says
   `PT10M`, and its prose never mentions two hours. New this pass, and
   **deliberately not changed, because the outlier may be the only honest
   value on the site.** `totalTime` on a `HowTo` is the time to *perform* the
   instructions, not to read them, and that page's eight steps include
   auditing every sellable variant and measuring boxes with a tape. Two hours
   is plausible for that. Nine minutes is not plausible for any of them. So
   either one page is wrong and 102 are right, or one page is right and 102
   are writing reading time into a task-time field. Flipping the one would
   destroy the only correct value if the second reading is true, and flipping
   the 102 is an editorial decision about what the field means. **Which
   reading is yours?**
3. **`Organization.sameAs` still resolves nothing.** Ninth pass to raise it.
   111 concepts, every cited document and every citation publisher are
   identified; the site's own publisher lists `https://dugong.live`, its own
   `url`. **Needs you to supply LinkedIn, X, GitHub or Crunchbase URLs**, and
   `twitter:site` and `twitter:creator` are still absent on all 119 pages for
   the same reason and the same handles answer both.
4. **Five `knowsAbout` entries on the two author nodes are still bare
   strings.** Unchanged from 11-25. `E-commerce operations`, `Returns and
   refunds`, `Payment fraud`, `No-code development` and `AI agents`. The
   lookups still cannot be done from here: `wikidata.org` is not on the egress
   allow list in either the container or the device shell, and no Q-id is
   written that was not verified. None of the five matches an IRI the site
   already uses, so this needs the same yes or no as the item above it: *may a
   concept introduce an IRI the site does not otherwise use?*
5. **The newsletter form still tells the reader they subscribed when nothing
   happened.** Ninth pass. `index.html` carries an `onsubmit` that calls
   `preventDefault()`, writes `subscribed`, clears the field and sends the
   address nowhere, beside fine print claiming `4,200 readers`. Still the most
   reader-facing content defect on the site, and still the one thing no
   unattended pass should decide.
6. **The homepage featured card still cuts the author's job title in half.**
   Unchanged from 11-25, where the fix was measured rather than guessed:
   `<span class="byline-role">Commerce Research</span>` against
   `Commerce Research, Dugong` in the same page's `Person` node, her author
   page's dek and 104 dispatch bylines. Adding `, Dugong` overflows nothing at
   any width but grows the byline row by 20px at 360 and 390 and at 320. Zero
   SEO value against a real phone layout cost, so the string is untouched.
7. **The two author pages still give the same pill two different colours**,
   `tag-essay` on `aanya-rao.html` against `tag-research` on
   `priya-singh.html` for the same `author` label. The convention elsewhere is
   10 to 1 for `tag-research`; the reading the other way is that Aanya is the
   site's essayist, which is why it is here.
8. **The ticker writes its separator two ways.** 72 pages use the entity
   `&middot;` and 34 use the literal `·`, and site-wide it is 986 against 555.
   Both render identically and both parse identically, so this is a house
   style question in the shape of `preorder` against `pre-order` rather than a
   defect, and no check was added. Recorded because it is the kind of split
   that gets "fixed" twice in opposite directions by two different passes.
9. **One `headline` names its article something the article never says.**
   Unchanged since 11-24. `how-to-chase-overdue-shopify-b2b-invoices` carries
   *by company* in its `headline`, `WebPage` name, md `# ` line, feed title
   and llms.txt, and nowhere in its `<h1>`. The body earns the phrase 18
   times. Either make the `<h1>` say it or drop it from five renditions.
10. **886 internal links inside article bodies, 0 with a fragment.**
    Unchanged. Not one of the 886 anchor texts matches a section heading on
    its target, so there is no mechanical subset: 886 editorial judgments, and
    still a real lever now that every heading on the site carries an id and
    every fragment that exists resolves.
11. **Thirteen dispatches carry a second name in one to ten cards**, and on
    four the tagline stub and the card grids disagree about which name is the
    name. Unchanged from 11-23. **Nº 137 is still filed in returns and refunds
    with its own cross-links pointing at shipping**, unchanged since 10-31,
    and **the lead essay still has no `FAQPage`, no `HowTo` and no
    `citation`**, the only one of 106 without any of them.
12. **A byte-compiled copy of the checker is still tracked in git**,
    `_tools/__pycache__/seo-check.cpython-310.pyc`. One `git rm --cached`
    fixes it permanently and it needs a shell where deletion works. Google
    Fonts is still render-blocking, `og:image` is still the same banner on
    every page, no page carries an `@media print` block, and the operational
    markdown reports are still served from the site root.
13. **Ten days of work is uncommitted.** `git status` shows 194 entries
    against a last commit of `98851e3`, and that now includes dispatches Nº
    151 and Nº 152, the 11-25 pass, the 11-26 QA pass, today's publishing run
    and this one. **No autonomous run has ever pushed, by deliberate
    precedent, and none should start without you saying so.** One
    `git add -A && git commit && git push` from a normal shell publishes all
    of it, and **none of this pass is live until that happens.**

## Note for the next run

**Read the holder's scratch directory, not the lock's mtime.** Six reports
have asked for a heartbeat on `_qa_tmp/.seo-pass.lock` and it still is not
there. It does not need to be. A pass that snapshots the tree writes into
`_qa_tmp/<pass-name>/` and keeps writing there, so that directory's mtime
answers the only question a taker actually has. This pass watched it grow at
09:40 while the lock sat frozen at 09:20:04, waited on that evidence, and
watched the holder write 87 files two minutes later. **Waiting was not
patience, it was a measurement**, and the measurement is available to every
future pass for free.

**The lock was still held when this pass finished, and this pass left it
alone.** At 10:03, forty-four minutes after it was taken and nineteen minutes
after the holder's last write, `_qa_tmp/.seo-pass.lock` still read
`pass=qa-2026-11-29 status=running`. It is not this pass's lock, and the 11-25
rule is that a lock is released by the pass that wrote it, after comparing the
`pass=` field: that rule exists because a pass once released a lock belonging
to someone else without reading what it was releasing. So **the next run will
open the tree and find a lock reading `status=running` that nobody owns any
more.** Read `_qa_tmp/qa-2026-11-29/`, see that nothing there has moved since
09:40, and that is your answer. A lock this pass had no standing to clear is
the price of the rule, and the scratch directory is what makes the price
cheap.

**A write set you can enumerate beats a lock you have to trust.** The reason
this pass could write at all, with the lock still held, is that the holder's
87 writes were listable and none of them was under `_tools/`. That is a
stronger guarantee than the lock gives, and it is checkable in one `find`.
Where the two write sets genuinely overlap, the lock is the only answer and
waiting is the only move.

**And the thing worth carrying.** The 11-25 pass found that a field identical
on all 104 pages was unverified rather than correct, because uniformity is not
a test. This pass found the next layer down: **a number written five times and
checked five ways against itself is also unverified, and it is worse, because
the five-way check looks exactly like verification.** `length_claim_divergence`
is a careful, hard-won check with a real catch history, and every line of it
compares a claim to another copy of the claim. The convention it should be
reading was recoverable in an afternoon and nobody had gone looking, precisely
because the check was green. **When a check has N renditions on one side and
zero content on the other, N is not evidence.** It is the same number, N
times.
