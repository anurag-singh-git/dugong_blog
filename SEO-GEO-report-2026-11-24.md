# SEO/GEO pass, 2026-11-24

`seo-check.py` was green on arrival and green on exit, with the same header line
both times: 115 rendered pages, 82 redirect stubs, 102 dispatches, 114 sitemap
URLs, 102 feed items. That comparison is the cheap half of open item 10 from the
11-23 report, done for the first time here, and it is what says no publishing
run shipped a dispatch into the middle of this pass the way one did yesterday.

So this pass went looking for a fact the site states in more than one place and
nothing has ever read. It found two, and the larger one was sitting in the one
string a search result shows for the page this site points answer engines at.

## Part 1 - What this pass found

**One. The question index understated itself by 13 dispatches and 78 questions,
for a month, in six places.** `shopify-automation-questions.html` states its own
size three times:

```
masthead   529 QUESTIONS . 101 DISPATCHES      correct
dek        across 88 Dugong field dispatches   13 short
body       collects all 451 of them            78 short
```

The masthead is right. The dek and the body sentence are not, and the dek is not
only visible prose: the same string is the page's **meta description, its
`og:description`, its `twitter:description`, the `description` of its
`CollectionPage` and the `description` of its `ItemList`**. One stale number was
therefore the title-and-snippet text a search result shows, and the description
an answer engine reads, for the single page on this site whose entire purpose is
to index every question the archive answers. 529 questions over 101 dispatches
were being advertised as 451 over 88.

The 10-24 pass added *every count a page writes next to a list it owns agrees
with that list*, and it is the reason the masthead beside the dek is correct. It
read the mastheads and the `N DISPATCHES IN THIS GUIDE` headings and **it never
read a dek or a sentence of body prose**, which is the 11-20 lesson a fourth
time: a check reading the right file can still be blind to the defect in it. The
dek had been wrong since the pass that corrected the masthead sitting four lines
above it.

Both true values are read off the page's own list rather than chosen: the
dispatch count from the distinct pages its 529 `#faq-N` links reach, the
question count from its own `ItemList`.

**Two. Nine page nodes named their document something the document does not call
itself.** The 11-16 pass gave every dispatch a `WebPage` node, and set its
`name` from the page's `<title>`. `<title>` is capped at 60 characters for the
search result and on this site is often written as a short keyword form, so on
94 of 102 dispatches the two strings happen to be equal and nothing showed. On
**8 they were not**:

```
headline   How to catch the Shopify orders stuck in progress that never ship
name       Fix Shopify orders stuck in progress
```

Two nodes on one page, naming one document, and the one a consumer reads first
disagreed with the article, the visible `<h1>`, the `og:title`, the Markdown
rendition and the feed item all at once. The other three were
`Credit limits on Shopify B2B orders`, `Find Shopify products in no collection`
and `Rebalance Shopify stock between locations`, each a tab title standing in for
a document's name.

The ninth is the same cause in its other shape. `aanya-rao.html` carried its
`ProfilePage` name as its `<title>` **verbatim, suffix and all**: `Aanya Rao,
workflow automation research | Dugong`, while `priya-singh.html` carried the
same name without it. On 2026-10-25 this site settled that the ` | Dugong`
suffix "belongs to the browser tab, never to a headline rendered inside the
page", after 404.html built a list of headlines out of `<title>` strings. The
same mistake was in the graph, on the page of the author with one dispatch and
the lowest inbound link count on the site.

**Three. Three of the twelve `ItemList` nodes said nothing about what they
collect.** Raised unchanged on the 11-16, 11-17, 11-20, 11-21, 11-22 and 11-23
reports. The nine that carry a `description` all carry the page's own
description verbatim, the same string as the `CollectionPage` description and
the meta description, so the convention existed and the three outside it were
**the two author archives and the 529-question index**, which are the site's
three largest lists and the three pages an engine is most likely to read as a
collection rather than as an article.

**Four. One `headline` names the article something the page never says, and it
is right to leave it alone.** A dispatch's `headline` is the visible `<h1>` with
its `<em>` tail removed: 97 headlines carry no emphasis and equal the `<h1>`
exactly, and 5 carry an italic tail, which the Markdown rendition has always
written out on both its `# ` line and its `- Full headline on page:` line. On 4
of those 5 the relation is exact. On the fifth it is not:
`how-to-chase-overdue-shopify-b2b-invoices` carries `headline` *How to chase
overdue Shopify B2B invoices by company*, and *by company* appears nowhere in
its `<h1>`, which reads *How to chase overdue Shopify B2B invoices without
emailing one order at a time*.

That is the 10-18 shape, a structured field naming something the visible page
does not say. It is also editorially grounded: the body argues *by company* 18
times and the name is apt. Changing the graph drops a true keyword from five
renditions; changing the `<h1>` is editorial wording. **This is the 11-21 lesson
rather than a defect to fix unattended**: a name a page's prose reasons about is
not a mechanical substitution. It is in Part 3.

**Five. Things that were measured and turned out to be fine**, recorded so the
next pass does not re-measure them. The breadcrumb leaf names the dispatch's
tagline rather than its headline on 99 of 102, which is the published convention
the 82 tagline stubs encode, not drift. The eight per-guide question counts on
the question index sum to exactly 529. The author archives' three counts agree
at 101 and 1, and 101 plus 1 is the 102 dispatches. `robots.txt` already names
45 crawler groups including every current answer engine. Font preconnects are
already on all 115 pages. The site has **no `<img>` element at all**, so there is
no image weight, lazy-loading or CLS work to do here.

## Part 2 - What was changed

Five writers, numbered in the order they must run, and this pass puts them in
**`_tools/seo-2026-11-24/` rather than `_qa_tmp/`**, which closes open item 11
from the last two reports: `_qa_tmp/` is gitignored, so every previous pass's
writers exist on one disk and in no commit. The README's own remedy was "one
line of `.gitignore`, or passes put their writers in `_tools/`".

1. `01-fix-question-index-counts.py` - 5 occurrences of the dispatch count and 1
   of the question count, in the dek, the meta description, the `og:` and
   `twitter:` descriptions and both node descriptions. Reads both true values
   off the page's own list, refuses to write if the meta description leaves the
   70-165 band, and reads back that no stale spelling survived.
2. `02-align-node-name-to-document.py` - 9 page-node names, 8 to the article's
   own `headline` and 1 to its own name without the tab suffix. Every
   replacement is a string the same page already asserts, so **no new string is
   published**. Read-back asserts the node's `url` and `@id` did not move, and a
   final sweep asserts no page node anywhere still ends in ` | Dugong`.
3. `03-add-itemlist-descriptions.py` - 3 `ItemList` descriptions, each the
   page's own description, and each refused unless the page node already carries
   that exact string, so there is a single source and not a fourth copy to
   drift. Runs after 01 so the question index gets the corrected one.
4. `04-add-name-and-count-invariants.py` - installs `page_node_name_not_headline`,
   `node_name_with_site_suffix`, `itemlist_without_description` and
   `question_index_count_claim`, and refuses to write a `seo-check.py` that will
   not compile.
5. `05-refresh-question-index-date.py` - `dateModified` and the sitemap
   `lastmod` for the question index, together, 11-23 to 11-24.

**The 11-22 idempotence rule**: every writer was run twice on a scratch copy
before the live tree was touched, and all five report "nothing to do" or
"already installed" on the second run. The 11-23 report's own writers earned
this rule and it earned its keep again, since three of these five hold their
output in place by read-back rather than by guard.

**The 11-16 rule**: all four new checks were run **against planted defects in
the tree**, not reasoned about. One page-node name reverted to the tab title,
one tab suffix put back, one `ItemList` description removed and both question
index counts reverted produced 10 failures in exactly the 4 expected categories,
each message naming the asserted value and the list it contradicts.

**On dates.** The 11-22 and 11-23 passes left `dateModified` alone after
correcting structured data, reasoning that an edit to a graph is not an edit to
the page a reader reads. That reasoning covers the nine name alignments and the
two author archives, which gained only structured data and keep their dates. It
does not cover the question index, where **two numbers a reader sees changed**,
so that one page's date moved and its sitemap `lastmod` moved with it. The 11-23
report raised this exact distinction and did not act on it; this is the decision
it left.

**On verification.** No render diff was run, and the reason is honest rather
than good: there is no pristine tree on this disk to diff against, since the
last commit is 11-22 and two days of work sit uncommitted on top of it. What
stands in for it is narrower and is what the writers themselves assert: 02 and
03 read their own output back and fail unless the node's `url`, `@id` and item
count are byte-identical to what they were, so the only visible change anywhere
in the tree is the two numbers on one page.

`seo-check.py` is green on the live tree, 115 rendered pages and 102 dispatches,
with the four new invariants running.

## Part 3 - For you

1. **The homepage tells every reader and every crawler that 148 dispatches are
   published. 102 are.** `index.html`'s first hero stat reads `148` over the
   label `dispatches published`. 148 is the issue number, which the hero beside
   it states correctly as `ISSUE Nº 148`, and `hero_masthead` has enforced
   `.stat-num == the issue number` since 10-31, so the check currently holds the
   number against the label. The archive starts at Nº 47, so the two have never
   been the same thing. Both honest repairs are yours to pick: relabel it
   `issues published`, or set it to the 102 the site can count. **This is the
   most prominent false claim on the site and it is one word or one number from
   being true.** The new check deliberately does not read it, because enforcing
   either direction is an editorial decision.
2. **`Organization.sameAs` still resolves nothing**, and it is still the only
   node in the graph grounded in nothing: 111 concepts, 246 cited documents and
   every citation publisher are identified, and the site's own publisher lists
   `https://dugong.live`, its own `url`. **Needs you to supply LinkedIn, X,
   GitHub or Crunchbase URLs**; `twitter:site` and `twitter:creator` are absent
   on all 115 pages for the same reason and the same handles answer both.
   Seventh pass to raise it.
3. **May a citation publisher introduce an IRI the site does not otherwise
   use?** Unchanged from 11-23, where the lookups were done: National Retail
   Federation is `Q6978097` and Klaviyo is `Q106631196`, both clean. If yes, two
   of the ten bare third-party publishers can be grounded in one writer.
4. **The newsletter form still tells the reader they subscribed when nothing
   happened.** Seventh pass. `index.html` carries an `onsubmit` that calls
   `preventDefault()`, writes `subscribed`, clears the field and sends the
   address nowhere, beside fine print claiming `4,200 readers`. Still the most
   reader-facing content defect on the site, and still the one thing no
   unattended pass should decide, because all three honest repairs are product
   decisions.
5. **One `headline` names its article something the article never says**, item
   four in Part 1. Two ways to settle it, both editorial: make the `<h1>` read
   *How to chase overdue Shopify B2B invoices by company without emailing one
   order at a time*, which is long but makes every rendition true, or drop *by
   company* from the `headline`, the `WebPage` name, the md `# ` line, the feed
   title and llms.txt, which is five renditions and loses a keyword the body
   earns 18 times.
6. **Thirteen dispatches carry a second name in one to ten cards**, and on four
   of them the tagline stub and the card grids disagree about which name is the
   name. Unchanged from 11-23, which fixed the one case where a name pointed at
   two documents and left this direction to a person on purpose.
7. **886 internal links inside article bodies, 0 with a fragment.** Unchanged,
   and 11-23 established why it stays: not one of the 886 anchor texts matches a
   section heading on its target page, so there is no mechanical subset. It is
   886 editorial judgments and it is a real lever.
8. **Nº 137 is filed in returns and refunds; its own cross-links point at
   shipping.** Unchanged since 10-31. A one-guide edit plus four counts.
9. **The lead essay still has no `FAQPage`, no `HowTo` and no `citation`**, the
   only one of 102 without any of them.
10. **A byte-compiled copy of the checker is still tracked in git**,
    `_tools/__pycache__/seo-check.cpython-310.pyc`. One `git rm --cached` fixes
    it permanently, and it needs a shell where deletion works.
11. **Google Fonts is still a render-blocking third-party stylesheet**, og:image
    is still the same banner on every page, no page carries an `@media print`
    block, and the operational markdown reports are still served from the site
    root. All unchanged. The preconnects are already in place, so the remaining
    win is the `media="print" onload` swap or self-hosting, and both change what
    a reader sees before the fonts land.
12. **Today's work is uncommitted, and so is the work of the five days before
    it.** Dispatches Nº 146, 147 and 148, the 11-20 through 11-23 passes and
    this one. **No autonomous run has ever pushed, by deliberate precedent, and
    none should start without you saying so.** One `git add -A && git commit &&
    git push` from a normal shell publishes all of it, and **none of this pass
    is live until that happens**.

## Note for the next run

**Run the checker first, keep its header line, and compare it to the header line
at the end.** It is one command, it needs no coordination with the publishing
run, and it is the only free signal that a dispatch shipped underneath you. Four
reports asked for a lock file; this one just did the cheap half. A lock is still
worth having, and `_qa_tmp/.seo-pass.lock` is where this pass put one.

**Put your writers in `_tools/`.** `_qa_tmp/` is gitignored, so every writer
from 11-17 to 11-23 exists on one laptop and in no commit, including the four
that corrected 84 entity addresses yesterday. Today's five are tracked.

And the thing worth carrying: the 11-23 pass proved a graph can be perfectly
self-consistent and still point at the wrong world, and the only thing that
finds that is a fetch. **This pass found the mirror of it. Nothing here needed a
fetch at all.** The question index had the right number in its masthead and the
wrong number in its own meta description, four lines apart, for a month. The
dispatch names were wrong against a string sitting in the same JSON-LD block. A
count written twice on one page can disagree with itself, and no outside
authority is required to notice, only a check that reads the second place.
