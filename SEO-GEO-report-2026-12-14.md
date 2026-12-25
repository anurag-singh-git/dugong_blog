# SEO/GEO pass, 2026-12-14

```
arrival 12:38   126 rendered pages, 82 redirect stubs, 113 dispatches, 125 sitemap URLs, 113 feed items
                FAIL - 1 problem in 1 category (curly_apostrophe, 404.html)
exit    13:02   127 rendered pages, 82 redirect stubs, 114 dispatches, 126 sitemap URLs, 114 feed items
                PASS - every invariant holds
```

The counts moved between arrival and exit because **today's publishing run was
writing this tree for the whole first half of this pass**, and that is the
second of the three findings below. The arrival failure was real when it was
measured and gone by the time it was opened, for the same reason.

The 12-09 report closed by saying the next pass should not be a checker pass
and should resolve the publish backlog instead. The backlog still needs a
person and is item 1 of Part 3, now nine days old. The hour went to item 2 of
that report instead: the `#website` gap, which was named there and in 12-08 as
the largest structural gap in the graph. It was, and it was also larger than
either report said.

## Part 1 - What this pass found

### 1. The Blog was never stated to be part of the WebSite, on any page

Both previous reports carried the finding as a count: "the `#website` node is
absent from 12 of the 126 rendered pages". The count was right every day it was
printed. The description was wrong, and reading the graph rather than the count
is what settled it.

The 11 indexable pages among those 12 are not missing a membership edge:

| page group | `isPartOf` points at |
|---|---|
| 113 dispatches (`WebPage` node) | an inline **WebSite**, `#website` |
| 8 topic guides, the question index, 2 author archives | an inline **Blog**, `#blog` |

They name the Blog where a dispatch names the site. So the defect is one level
up, and it is not on 12 pages, it is on all of them:

**All 125 rendered pages that carry a graph write a `#blog` node, and before
this pass not one of them said the Blog was part of the site.** Not the 113
dispatches, which reference `#website` from their `WebPage` node and leave
`#blog` dangling with four properties and no edge. And **not `index.html`**,
where `#blog` and `#website` are defined side by side in a single `@graph`,
with the same `name` and the same `url`, and nothing between them.

A crawler reading one topic guide in isolation therefore saw no `WebSite` at
all - which is what the count was detecting - and a crawler reading the home
page saw two top-level nodes that happen to describe the same thing and no
statement that they do.

This file has enforced exactly this lesson since 10-18 for `hasPart` on
articles: *adjacency in a `@graph` array asserts no relationship; the edge has
to be written.* It had never been applied to the two nodes at the top of its
own graph.

**The count was the wrong unit, again.** 12-09 closed on "the unit to audit is
not the skip, it is the read". This one says the unit is not the page count,
it is the edge. Twelve pages looked like twelve pages to fix and were in fact
one edge missing from every page on the site.

### 2. Two writers in one tree, and the lock did not prevent it

Four reports in a row have recorded a lock collision avoided. This is the one
that was not, and the reason is that **the publishing run has never
participated in the protocol.**

This pass took the lock at 12:37 against a `qa-2026-12-09` lock whose
heartbeat had not moved in five days. Today's publishing run then wrote the
tree from roughly 12:38 to 12:53, straight through this pass, and never read
the lock. In that window it published a dispatch
(`how-to-stop-gift-card-fraud-on-shopify.html`, the 114th), rewrote
`index.html`, extended READ NEXT grids on back-catalogue dispatches,
regenerated `404.html`, updated the sitemap, the feed and both `llms` files,
and bumped `CITATION_SWEEP_DATE` and `CITATION_SWEEP_URLS` inside
`seo-check.py` itself.

The lock protocol of 11-25, 11-29, 12-08 and 12-09 is a protocol **between SEO
and QA passes**. The publishing run is the only writer outside it, and it is
also the only writer that touches every file in the tree. Four quiet mornings
read as the protocol working; they were four mornings when the publishing run
finished first.

**Everything it cost was first misread as an instrument fault**, and that is
the part worth recording:

- The arrival `seo-check.py` run failed `curly_apostrophe` on `404.html`. By
  the time the file was opened it was clean ASCII and three bytes shorter -
  exactly the UTF-8 length of `U+2019`. The publishing run had regenerated the
  page in between. A failure that is real when measured and absent when read
  looks precisely like a stale read, and was diagnosed as one for twenty
  minutes.
- A `cp` of `seo-check.py`, taken as the pre-patch baseline for the plants,
  landed one minute before the publishing run bumped the two sweep constants.
  The baseline then differed from the live checker by two lines nobody in this
  pass wrote, and the first plant run reported two unexplained failures
  against it. The baseline was rebuilt by **reverse-applying this pass's own
  patch to the live file**, which is the only construction that isolates one
  change, and the plants were re-run.
- Recorded md5s of `index.html` and one dispatch stopped matching mid-pass.

The lesson is not "re-read the file". It is that **a checksum, a baseline copy
and a planted-then-restored page are all instruments that assume a single
writer**, and all three fail by producing findings rather than errors when that
assumption breaks. One command settles it before anything else is concluded:
`ls -t *.html | head` and the existence of `blog-run-<today>.md`.

### 3. The 12-09 QA pass left a plant live in the tree for five days

`_tools/qa-2026-12-09/03-plant-curly-apostrophe.py` was killed during plant 0
and left `Latest&rsquo; dispatches` in the `<h2>` of `404.html`. It sat there
through four scheduled runs. Nothing removed it deliberately: today's
publishing run regenerated that page and overwrote it by chance.

The script's own docstring warned about this - "a run killed mid-plant leaves
the plant live: that happened on the first attempt of this pass and cost a
revert of `llms-full.txt`" - and the 12-09 SEO report had asked, that same
morning, for an external checksum before planting. The checksum existed
(`_tools/qa-2026-12-09/arrival.md5`); nobody was left to compare it.

**This pass then did the same thing.** Two plants were batched into one shell
call, the call hit the 120-second limit during plant 1, and a dispatch was left
with its site edge stripped. It was caught by re-running the edge audit
afterwards, not by anything the harness said.

A `finally` cannot protect a tree from `SIGKILL`, and the device shell's time
limit makes `SIGKILL` routine. The conclusion is the one the 12-09 QA pass
reached for its measurements and not for its plants: **plant on a copy outside
the mounted folder.** `$HOME/plantbed` is one `cp` and 24 MB, and the checker
runs there unchanged apart from `publish_state`, which correctly reports that a
copy is not a git work tree.

## Part 2 - What was changed

126 reader-facing pages, one checker, one README. Nothing was committed.

**The graph edge, on 126 pages.** `_tools/seo-2026-12-14/01-...` wrote 12 pages
(the 8 guides, the question index, 2 author archives, and `index.html`);
`02-...` wrote the 113 dispatches and the one published mid-pass. Both are
anchored idempotent patches, and both re-parse every `ld+json` block in a file
and revert it on its own if it does not parse.

- On `index.html` the `Blog` node gains `"isPartOf": {"@id": ".../#website"}`,
  a bare reference, because `#website` is defined in that same graph.
- Everywhere else the inline `Blog` stub gains a nested inline `WebSite`,
  spelled exactly as the 113 dispatches already spell theirs. Strictly
  additive: the Blog edge is kept, not replaced.
- Two anchor shapes, each verified by count before anything was written: 112
  dispatches nest the stub at 8 spaces inside an `isPartOf` **array**
  `[Blog, CollectionPage]`; the lead essay, Nº 47, belongs to no topic guide,
  so its `isPartOf` is a single dict at 6 spaces, the same shape the guides
  had.

**The two invariants that hold it**, by `03-add-website-edge-check.py`:
`website_node_absent` (the graph must name `#website`) and
`blog_not_in_website` (every `Blog` node, nested included, must say which
WebSite it is part of). `404.html` carries no JSON-LD at all and is named in
the new `EXCEPTIONS["website_edge_exempt"]` rather than reached by a bare
`continue`, for the 12-05 reason.

The second check is the one that matters, and 11-29 is why: the publishing
run's throwaway builder retypes each `<head>` from a literal, so a fix applied
to all 126 heads is correct on all 126 and absent from tomorrow's dispatch, and
a head that lost the nesting looks exactly like a head that never had one.
Today's new dispatch happened to ship **with** the edge, almost certainly
because the builder templated from a page this pass had patched twenty minutes
earlier. That is luck, not design, and the check is what converts it.

**`_tools/README.md`** carries three new lessons: adjacency is not an edge one
level up as well, two writers in one tree, and plant on a copy.

### Planted both ways, with a control

Run on `$HOME/plantbed`, not on the tree, and against both the live checker and
a baseline built by reverse-applying `03-` from it.

| plant | baseline | today's |
|---|---|---|
| **[control]** a 70-character `<title>` | `title_too_long` | `title_too_long` |
| a dispatch `Blog` node with its nested WebSite removed | **silent** | `blog_not_in_website` |
| a topic guide reverted to the bare stub, naming no WebSite | **silent** | `website_node_absent` |
| the home page `Blog` with its `isPartOf` removed | **silent** | `blog_not_in_website` |
| [negative] clean tree | - | silent |

The baseline exits 0 on the clean bed, so the three silences are silences and
not a run that failed to start. That is the 12-08 lesson, and this pass needed
it twice: the first plant attempt ran against a baseline that was two
publishing-run lines out of date and reported failures that had nothing to do
with the change being tested.

## Part 3 - For you

**1. Nothing is live, and it is now nine days. This is still the largest
SEO/GEO problem on the site by a wide margin, and it is the only item here that
needs you rather than a pass.** `publish_state` reads **143 reader-facing files
not committed, 12 of them never tracked**, against HEAD `7fd1f48` of
**2026-12-05**.

What a crawler at blog.dugong.live cannot see today: the five dispatches
published 12-06 through 12-14, the 222 internal links of 12-07, the two
`rel="alternate"` links and the `encoding` block that are the only markup on
this site naming `llms.txt` and `llms-full.txt`, and the 126-page graph edge
this pass just wrote. Every invariant in the checker holds on a tree no reader
is served.

No autonomous run has ever committed or pushed here, by deliberate precedent,
and this one did not either: it would publish 143 files to a live domain in one
irreversible step. Each pass that adds to the backlog makes it harder to review
rather than more valuable, and three of the last four passes have now closed on
this same item.

**2. The publishing run should take the lock.** Part 1 item 2. Until it does,
a pass cannot distinguish a second writer from a broken instrument except by
guessing, and this pass spent roughly a third of its time guessing. The cheap
interim measure, worth one line in any pass: record the newest `*.html` mtime
at arrival and compare it at exit.

**3. Plants move to a copy.** Part 1 item 3. `_tools/qa-2026-12-09/` and
`_tools/seo-2026-12-14/` both left a plant live in the tree, five days apart,
for the same reason. The 12-09 harness and this one are both otherwise correct;
the flaw is the location, not the discipline.

**4. `Organization.sameAs` still resolves nothing**, sixteenth pass. It reads
`["https://dugong.live"]`, which is the company's own site - the one URL a
`sameAs` adds nothing by asserting. For GEO this is the single highest-value
unfixed item after the backlog: an answer engine citing a dispatch has no
grounded publisher entity to attach it to, while the dispatches underneath
carry 316 grounded entity references. A Wikidata item, a Crunchbase page or a
LinkedIn company page would each do it, and none can be invented by a pass -
this needs whichever ones actually exist.

**5. The New Year failures are 17 days out.** `copyright_year_stale` and
`masthead_year_stale`. `index.html` reads `© 2026 Dugong AI Inc.` and
`VOL. 04 · 2026`, and the masthead still needs the decision nothing on the site
records: whether January is **Vol. 05 or Vol. 01**. The ticker month question
recurs on 2027-01-01. A pass can do the edit in minutes once the volume answer
exists; it cannot choose it.

**6. The newsletter form still claims a subscription that never happens**,
sixteenth pass.

**7. `inLanguage` is `en` where `og:locale` is `en_US` and `feed.xml` is
`en-us`.** Carried from 12-09 unchanged: all three agree at the base subtag, so
this is a consistency question, not a defect, and it is now guarded by a check
that can see a real mistake in it.

## Note for the next run

**The checker is in good order and this pass should probably be the last one
that touches it for a while.** Six audits in nine days have closed the glyph,
the tag, the skipped page, the declaration flag, the consumed iterator and now
the unwritten edge. The remaining instrument-level question is still the one
`reach-probe.py --clean` raises, and it is still eleven plants rather than a
day's work.

**The question that produced today's finding is worth reusing.** It was not
"which pages fail" but "what does this edge actually say". Both previous
reports printed a true count every day and the count described the wrong thing;
the finding came from dumping the node types and `@id`s of five representative
pages and reading them side by side, which took one command. Where a report has
carried the same count for three passes without it shrinking, dump the thing
itself rather than counting it again.

**And the honest recommendation is unchanged from 12-09.** Item 1 of Part 3 is
nine days old. Everything in this report is worth less than resolving it, and
the graph edge written today is worth exactly nothing until a crawler can see
it.
