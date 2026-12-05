# SEO/GEO pass, 2026-11-25

`seo-check.py` was green on arrival and green on exit, with the same header line
both times: 117 rendered pages, 82 redirect stubs, 104 dispatches, 116 sitemap
URLs, 104 feed items. That is the 11-24 habit kept, and it is what says no
publishing run shipped underneath this pass. Nº 150 had already shipped before
this pass started, which the header shows as 104 dispatches against yesterday's
102.

This pass went looking for a field the site writes on every page and nothing has
ever read. There were two left. One was right 104 times out of 104 and is worth
recording as correct so nobody re-measures it. The other was right 103 times out
of 104, and the one place it was wrong was the page the site points answer
engines at first.

## Part 1 - What this pass found

**One. The site's only essay was filed as research in all four of its
machine-readable renditions.** Every dispatch states its section four times: the
`<meta property="article:section">`, the `BlogPosting` `articleSection`, the
`<category>` of its feed item, and the `- Section:` line of its Markdown twin.
Nothing had read any of the four since they were written.

Read for the first time, 103 of 104 were correct. `Research` is not drift: it is
the site's content-type pill, 6,437 cards carry `class="tag tag-research">
research<`, and the 10-15 QA pass had already settled three mislabelled cards
*against* `article:section` as the authority. So the uniform value is the
convention, and that is the answer to the obvious suspicion about this field.

The exception is `the-death-of-the-drag-and-drop-builder.html`:

```
both cards that link to it   class="tag tag-essay">essay<
homepage tag filter          all research essays post-mortems tactics interviews
its own four renditions      Research
```

The lead essay is the one piece on this site that is not research. Its `<h1>`,
its dek, its two cards, the homepage tag filter and llms.txt all call it an
essay. `articleSection` is the field that places a document in a publication's
taxonomy for a search engine and an answer engine, so **the one non-research
piece on the site was invisible as one to every machine that reads the field,
while every rendition a human sees called it an essay.** It is also the page the
10-14 pass built specifically so an answer engine could quote the piece instead
of a summary of it.

The replacement was not chosen. It is read off the cards that point at the page
and refused unless those cards agree with each other.

**Two. Priya Singh's archive claimed her last dispatch was 32 days older than it
was.** Nine pages write a date range beside a list of dispatches they own: the
eight topic guides and the two author archives. Read against those lists for the
first time, the eight guides agree exactly. `priya-singh.html` did not:

```
masthead     MAY 28 2026 -> OCT 24 2026
its own list MAY 28 2026 -> NOV 25 2026   (103 dated dispatch links)
first card   NOV 25
```

**15 dispatches were published after the date the masthead named as her last.**
The publishing run had rewritten that page the same morning: its `dateModified`
is 2026-11-25, its grid holds all 103 cards newest first, and the count beside
the range had been moved to 103. The range beside the count had not. That is the
11-24 shape exactly, a number written twice on one page disagreeing with itself,
and it is why the 10-24 rule needed widening: *every count a page writes next to
a list it owns agrees with that list* read integers and never read a date.

**Three. Things that were measured and turned out to be fine**, recorded so the
next pass does not spend itself re-measuring them. `articleSection` is deliberate
on all 104, as above. All 12 `ItemList` nodes' `numberOfItems` match their own
`itemListElement` count, and planting a wrong one proved `llms_guide_count`
already catches it. All 116 sitemap `lastmod` values equal their page's
`dateModified`, and `lastmod_vs_datemodified` already catches that too. All 103
filed dispatches name their guide identically in `isPartOf` and in the
breadcrumb, by both name and url. The homepage ticker's `13 NEW DISPATCHES THIS
MONTH` is exactly right. llms.txt states a dispatch count twice, 103 in the
question index line and 104 in the llms-full line, and **both are correct**: the
question index covers the 103 dispatches that carry an FAQPage and the lead
essay carries none, which is open item 9 showing up as a number.

## Part 2 - What was changed

Three writers in `_tools/seo-2026-11-25/`, tracked rather than in gitignored
`_qa_tmp/`, which is the 11-24 habit kept.

1. `01-fix-essay-section.py` - the lead essay's section in 4 renditions,
   `Research` to `Essay`. Derives the value from the content-type pill on every
   card that links to the page, refuses if those cards disagree or if there are
   none, and refuses if the four renditions disagree among themselves rather
   than all carrying one stale value. Read-back asserts all four now read
   `Essay`, that the whole-site count of `"articleSection": "Research"` fell by
   exactly 1 to 103, that exactly one feed category moved, and that the essay's
   feed `<link>` and `<guid>` did not move.
2. `02-fix-author-date-range.py` - one date on `priya-singh.html`, `OCT 24 2026`
   to `NOV 25 2026`, read off that page's own 103 dated dispatch links. It
   touches only the end of a range and **asserts the start rather than writing
   it**, so a page whose start is also wrong is refused instead of quietly
   rewritten. It walks all 11 range-bearing pages and reports the other 10 as
   already correct. Read-back asserts the start is unmoved, exactly one
   occurrence was replaced, and the file grew by exactly the byte difference of
   the two date strings.
3. `03-add-section-and-range-invariants.py` - installs the three invariants
   below and refuses to write a `seo-check.py` that will not compile.

**The 11-22 idempotence rule**: all three were run twice on a scratch copy
before the live tree was touched, and all three report "nothing to do" or
"already installed" on the second run.

**The 11-16 rule**: all four new failure categories were run against defects
planted in a scratch tree, not reasoned about. Reverting the essay's four
renditions, reverting Priya's range end, breaking a guide range's start,
renaming one breadcrumb guide crumb, pointing another crumb at a different
guide's url, and changing one card's pill produced 10 failures in exactly the 4
expected categories, each message naming the asserted value and the list it
contradicts.

That run also caught a bug in the check itself before it shipped. The card
window was 2,600 characters and the longest card body carrying a pill on this
site is 2,780, so the homepage featured card's pill was silently outside it and
the planted disagreement did not fire. The bound is now 20,000, the match is
still non-greedy to the first `</a>` so it cannot reach into the next card, and
the plant fires. **A check tested only against the defect it was written for
would have shipped with that hole**, which is the 11-20 lesson from the other
side: the planted-defect run is not a formality.

The new invariants:

- `article_section_not_card_tag` ties all four section renditions of all 104
  dispatches to the content-type pill a reader sees, with
  `card_tag_two_labels` and `article_section_no_card_tag` for the two ways the
  authority itself can fail.
- `archive_date_range_claim` holds every date range on the site against the
  dated list on its own page, both ends.
- `breadcrumb_guide_not_collection` holds a dispatch's breadcrumb guide crumb
  against its `isPartOf` CollectionPage by name and by url. This one fixes
  nothing; it holds on all 103 today and was installed because the planted
  version of it went unnoticed.

**On dates.** The essay gained only structured data and machine renditions, so
by the 11-22 reasoning its `dateModified` stays where it was. Priya's masthead
is a number a reader sees, so by the 11-24 reasoning its date should move, and
it already had: the publishing run set it to 2026-11-25 this morning and the
sitemap `lastmod` agrees. Nothing to do in either direction, for once.

**On verification.** This pass has the thing the 11-24 report said it lacked,
and it cost one command. Before anything was touched, the tree was copied to a
scratch directory outside the mounted folder. Diffed against that snapshot at
the end, **exactly 5 lines differ across exactly 4 files** and nothing else in
the tree moved:

```
the-death-of-the-drag-and-drop-builder.html   21  article:section  -> Essay
                                              88  articleSection   -> Essay
priya-singh.html                            1754  OCT 24 -> NOV 25
feed.xml                                    1038  <category>       -> Essay
md/the-death-of-...-builder.md                 9  - Section:       -> Essay
```

`git diff` cannot show this, because the last commit is 11-22 and six days of
other people's work sit uncommitted on top of it. An arrival snapshot can.

## Part 3 - For you

1. **The homepage tells every reader and every crawler that 150 dispatches are
   published. 104 are.** `index.html`'s first hero stat reads `150` over the
   label `dispatches published`, and 150 is the issue number, which the hero
   beside it states correctly as `ISSUE Nº 150`. The archive starts at Nº 47, so
   the two have never been the same thing, and the gap is now 46. Unchanged from
   11-24 except that it got worse by two. Both honest repairs are still one word
   or one number: relabel it `issues published`, or set it to the 104 the site
   can count. **This is still the most prominent false claim on the site**, and
   `hero_masthead` deliberately does not read it, because enforcing either
   direction is an editorial decision.
2. **The homepage featured card cuts the author's job title in half, and fixing
   it costs 20 to 40px on phones.** `index.html` renders
   `<span class="byline-role">Commerce Research</span>`. The same page's own
   `Person` node says `Commerce Research, Dugong`, her author page's dek says
   it, and 103 dispatch bylines say it. One against 104, on the most-crawled
   page on the site. **This pass measured the fix rather than guessing at it**:
   with `, Dugong` added, Chromium at 320, 360, 390, 414, 768, 1024, 1280 and
   1440 shows no page overflow and no clipping at any width, but the byline row
   grows from 20px to 40px at 360 and 390 and from 40px to 60px at 320, because
   the role wraps. It is zero SEO value, since the crawler already reads the
   correct string from the node, against a real layout cost on phones. That
   trade is yours, which is why the string is untouched.
3. **The two author pages give the same pill two different colours.**
   `aanya-rao.html` carries `class="tag tag-essay">author<` and
   `priya-singh.html` carries `class="tag tag-research">author<`. Same label,
   same kind of page, lime against green. Every other page-kind pill on the site
   uses `tag-research`, the 8 topic guides and the question index included, so
   the convention is 10 to 1. The plausible reading the other way is that Aanya
   is the site's essayist, which is exactly why it is here and not in Part 2.
4. **`Organization.sameAs` still resolves nothing.** Eighth pass to raise it.
   111 concepts, 246 cited documents and every citation publisher are
   identified; the site's own publisher lists `https://dugong.live`, its own
   `url`. **Needs you to supply LinkedIn, X, GitHub or Crunchbase URLs**, and
   `twitter:site` and `twitter:creator` are absent on all 117 pages for the same
   reason and the same handles answer both.
5. **Five of the twelve `knowsAbout` entries on the two author nodes are bare
   strings.** This is new, and it is the author-authority version of open item 3.
   Priya's node grounds Shopify, Order fulfillment, Inventory management and
   Workflow automation in Wikidata and leaves `E-commerce operations`,
   `Returns and refunds` and `Payment fraud` as plain text; Aanya's grounds
   three and leaves `No-code development` and `AI agents`. `knowsAbout` is the
   field that connects an author to the topics an answer engine will trust them
   on, and the site grounds concepts everywhere else. **The lookups could not be
   done this pass**: `wikidata.org` is not on the egress allow list in either
   the container or the device shell, both refused with 403, and no Q-id is
   written here that was not verified. None of the five matches an IRI the site
   already uses, so this needs the same yes or no as item 3: *may a concept
   introduce an IRI the site does not otherwise use?* If yes, one writer grounds
   all five plus the two publishers from 11-24.
6. **The newsletter form still tells the reader they subscribed when nothing
   happened.** Eighth pass. `index.html` carries an `onsubmit` that calls
   `preventDefault()`, writes `subscribed`, clears the field and sends the
   address nowhere, beside fine print claiming `4,200 readers`. Still the most
   reader-facing content defect on the site, and still the one thing no
   unattended pass should decide.
7. **Priya's date range is the only one on the site written in a different
   format.** Hers reads `MAY 28 2026 &rarr; NOV 25 2026`, the eight guides read
   `JUN 04 &rarr; NOV 20 2026` with the year once. The new check accepts both
   deliberately, because normalising the wording is an editorial change and
   correcting a false date was not.
8. **One `headline` names its article something the article never says.**
   Unchanged from 11-24. `how-to-chase-overdue-shopify-b2b-invoices` carries
   *by company* in its `headline`, `WebPage` name, md `# ` line, feed title and
   llms.txt, and nowhere in its `<h1>`. The body earns the phrase 18 times.
   Either make the `<h1>` say it or drop it from five renditions.
9. **Thirteen dispatches carry a second name in one to ten cards**, and on four
   of them the tagline stub and the card grids disagree about which name is the
   name. Unchanged from 11-23.
10. **886 internal links inside article bodies, 0 with a fragment.** Unchanged.
    Not one of the 886 anchor texts matches a section heading on its target, so
    there is no mechanical subset. 886 editorial judgments, and a real lever.
11. **Nº 137 is filed in returns and refunds; its own cross-links point at
    shipping.** Unchanged since 10-31. **The lead essay still has no `FAQPage`,
    no `HowTo` and no `citation`**, the only one of 104 without any of them, and
    it is the reason llms.txt correctly says 103 in one place and 104 in another.
12. **A byte-compiled copy of the checker is still tracked in git**,
    `_tools/__pycache__/seo-check.cpython-310.pyc`. One `git rm --cached` fixes
    it permanently, and it needs a shell where deletion works. Google Fonts is
    still render-blocking, `og:image` is still the same banner on every page, no
    page carries an `@media print` block, and the operational markdown reports
    are still served from the site root.
13. **Today's work is uncommitted, and so is the work of the six days before
    it.** Dispatches Nº 147 through Nº 150, the 11-20 through 11-24 passes and
    this one. **No autonomous run has ever pushed, by deliberate precedent, and
    none should start without you saying so.** One
    `git add -A && git commit && git push` from a normal shell publishes all of
    it, and **none of this pass is live until that happens.**

## Note for the next run

**Copy the tree before you touch it.** `cp -r` to a directory outside the
mounted folder takes seconds, and at the end it gives you the one thing six
reports have wished for: proof that the only lines that moved are the lines you
meant to move. `git diff` cannot tell you that while a week of other work sits
uncommitted, and this pass could say "exactly 5 lines in exactly 4 files"
instead of reasoning about read-backs because the snapshot was there.

**Run the checker first and keep its header line.** Kept again, free again, and
again the only signal that a dispatch shipped underneath you. Nº 150 had already
landed when this pass started and the header is how that was known rather than
guessed.

**When you plant a defect and the check does not fire, suspect the check before
you suspect the plant.** That is how this pass found a 2,600-character window
that could not reach the homepage featured card. The plant was correct and the
check was blind, and the only reason the check shipped sound is that the plant
was run at all.

And the thing worth carrying: the 11-24 pass found that a count written twice on
one page can disagree with itself with no outside authority needed to notice.
**This pass found the version of that where the field is right everywhere it is
checked and wrong on the one page where it carries meaning.** `articleSection`
was correct 104 times out of 104 by the only test worth applying, uniformity, and
that uniformity was the defect: the site's one essay was filed as research
precisely because every other page was research and nobody had asked whether any
page was not. A field that is identical everywhere is not thereby verified. It is
unread.
