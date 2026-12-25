# SEO/GEO pass, 2026-12-16

Lock taken 10:31 UTC against a released `qa-2026-12-15` lock, released at the
end of this file. Today's publishing run had written the tree until 10:30, one
minute before this pass opened it, so the tree was polled until it held still
before anything was measured, which is the 11-24 rule. Derived files and the
page count were byte-identical across two intervals totalling 95 seconds.

Newest `*.html` mtime at arrival `1797416928`. At exit it is `1797418099`, and
that is **this pass's own write**: exactly 116 files are newer than arrival,
they are the 116 this pass edited, and all 116 differ from the proven scratch
copy by zero bytes. Exactly one file under `md/` is newer, and it is the one
this pass edited. **No second writer was in the tree during this pass.**

Arrival and exit header lines are identical:

```
seo-check: 129 rendered pages, 82 redirect stubs, 116 dispatches, 128 sitemap URLs, 116 feed items
```

Arrival: **PASS**, every invariant holds. Exit: **PASS**, every invariant
holds, with six new invariants and two new coverage notes.

## Part 1 - What this pass found

### 1. The page node named no publisher and said nothing about its page

This came out of the 12-15 instruction to dump the node rather than count it,
applied one level up: instead of dumping one node, this pass dumped the whole
graph as a type-by-property inventory across all 129 rendered pages.

The first measurement was wrong and worth recording, because it was wrong in
the way the last five reports have each warned about. It keyed on `@type` and
reported `publisher` present on **115 of 116** `WebPage` pages, which reads
like a one-page drift of the sort this file has found before. `WebPage` is
restated on every page that references one, 704 instances across 129 pages, so
that count was over restatements. Measured against **each page's own node**,
the one whose `url` is that page's own canonical url:

```
CollectionPage    9 of 9     carry publisher and description
ProfilePage       2 of 2     carry publisher and description
WebPage         116          carry NEITHER
```

So all 11 non-dispatch page nodes have carried both since they were written
and **not one of the 116 dispatches carried either**. The 11-16 pass created
these nodes and set `url`, `name`, `inLanguage`, `isPartOf`,
`primaryImageOfPage`, `mainEntity`, `breadcrumb` and both dates; nothing has
read them since against the convention their own siblings keep.

This is the node `mainEntityOfPage` points at, so it is the one a consumer
resolving *what page is this* lands on, and on 116 of 127 it declared the page
type and its dates and said nothing about who published it or what it is
about. A property 11 of 11 siblings carry is a convention, which is the 11-19
`headline` rule, here in the node type that has the most siblings.

Neither value is new. `description` is the page's own
`<meta name="description">` verbatim, which is what the 11 siblings carry and
is already that page's `og:description` and `twitter:description`. It is
deliberately **not** `BlogPosting.description`, which on a dispatch is the
article's opening paragraph and a different string: the page node describes
the page. `publisher` is a bare `@id`, the 12-14 and 12-15 precedent, because
all 116 already define `#organization` in the same graph through
`BlogPosting.publisher`, so a restatement would only be a fifth copy that can
drift.

### 2. The two renditions answer engines are pointed at disagree about what each dispatch is

Each md twin opens with its `# ` title and then a single `> ` blockquote. That
blockquote is **the twin's only one-line summary** and nothing had ever read
it. Measured across all 116 twins and all 116 `llms-full.txt` segments:

```
md twin lead      86  the page's meta description
                  29  the page's visible article dek
                   1  neither

llms-full lead   113  the page's visible article dek
                   2  the page's meta description
                   1  neither
```

llms-full has a convention at 97% and the md twins do not. **On 86 of 116
dispatches the two renditions the site tells a model to read instead of the
page carry different one-line summaries of the same article**, and on those 86
the page's own visible subtitle, the sentence a human reader sees under the
headline, is **absent from the twin entirely**: the dek is not elsewhere in
the file, it is simply not there.

Two writers writing one block two ways, which is the 10-31 short-answer defect
and the 11-22 llms.txt-paragraph defect. What is different here is that each
writer is internally consistent and they disagree with *each other*, so no
single-file check could ever have seen it: both files are self-consistent and
both carry a real sentence. It took reading the same field in two renditions
side by side.

**Which of the two the lead should be is an editorial call and this pass did
not make it.** It is item 2 under *For you*. What was enforced is only what
holds whatever that call is, which is the 11-29 keywords precedent.

### 3. One twin's summary was a sentence the site never says

The one lead that was neither is not an editorial question. On
`how-to-catch-shopify-shipping-labels-you-never-used` the lead was a
**hybrid**: it opened on the dek's clause and closed on the meta
description's, and the resulting sentence appears nowhere on the page, in any
rendition, in `feed.xml` or in `llms-full.txt`. Confirmed by grepping all five
for it: zero hits in every one. So the one-line summary an answer engine reads
first for that dispatch was a paraphrase of two real summaries and was itself
neither, which is the 10-18 class - a field stating something the visible page
does not say - in the file the site points a model at. It is the only rendition
of that dispatch that had drifted: `llms-full.txt` carries the dek verbatim.

Settled to the md twins' own majority, the page's meta description. If the
convention is settled the other way it moves with the other 86.

## Part 2 - What was changed

`_tools/seo-2026-12-16/01-ground-webpage-node.py`, on 116 dispatches, inside
the `ld+json` block only:

- `"description"`, each page's own meta description verbatim
- `"publisher": {"@id": ".../#organization"}`

**All markup outside the `ld+json` is byte-identical on all 211 html files and
exactly 116 files changed at all**, so visible text cannot have moved and no
rendered sweep was needed or run, which is the 12-15 precedent. Idempotent by
a per-node marker rather than a `new in h` test, the 11-24 lesson for an edit
that inserts siblings; three consecutive runs report 116, 0, 0.

`_tools/seo-2026-12-16/04-fix-md-lead.py`, on one md twin, one line, asserted
to have moved nothing else by comparing both files with the lead removed.
Three runs report 1, 0, 0.

`02-add-webpage-checks.py` and `05-add-md-lead-check.py`, on `seo-check.py`,
six invariants, installed **in the same pass as the edits** because the
publishing run retypes each `<head>` as a literal inside its own throwaway
builder, the JSON-LD sits at line 42 inside that head, and an invariant is the
only thing on this site that makes a head-level change stick (11-29):

```
pagenode_without_publisher          every page's own node names a publisher
pagenode_publisher_unresolved       and it resolves to a defined Organization
pagenode_without_description        every page's own node has a description
pagenode_description_not_page_desc  and it is the page's own meta description
md_lead_unparseable                 the twin has a lead before its metadata
md_lead_not_on_page                 and it is a summary the page asserts
```

Two new coverage notes, printed rather than inferred, per the 12-05 rule. The
second one prints the 87/29 split every run, so the editorial drift in item 2
stays visible in the checker's own output instead of only in a report:

```
note: page nodes: 127 of 129 rendered pages define their own page node, every
      one carrying a publisher and its own meta description
note: md twin lead summaries: 116 read, 87 carry the page's meta description
      and 29 its visible dek; llms-full.txt opens its segments with the dek,
      so the two renditions disagree on the 87 where the twin carries the
      meta description
```

### Planted on a copy, every branch, with the negative case

All work was built and tested in `$HOME/plantbed`, a 24 MB copy **outside the
mounted folder**, which is the 12-14 rule. **Nothing was ever planted in the
tree.** Nine branches, in batches to stay inside the shell's time limit, each
asserted against the FAIL **category header** rather than a bare substring,
because every one of these six key names also appears in the checker's own
comments or notes (12-08):

```
publisher_absent_dispatch    FIRES   pagenode_without_publisher
publisher_absent_guide       FIRES   pagenode_without_publisher
publisher_unresolved         FIRES   pagenode_publisher_unresolved
publisher_not_a_node         FIRES   pagenode_publisher_unresolved
description_absent           FIRES   pagenode_without_description
description_not_page_desc    FIRES   pagenode_description_not_page_desc
no_page_node_found           FIRES   pagenode_without_publisher
lead_absent                  FIRES   md_lead_unparseable
lead_is_a_paraphrase         FIRES   md_lead_not_on_page
```

Each plant's JSON was parsed before the checker ran, so a malformed plant could
not fire `jsonld_invalid` and be mistaken for a working check (12-08). The
zero-coverage branch was checked against its **message**, not just its header,
because breaking every url fires many other checks: it reports
`found no page node ... so the page nodes were NOT checked`, which is the
12-07 discipline.

Negative cases: the copy is green after every plant was restored, each restore
asserted byte-for-byte, and the post-plant output is **identical** to the
pre-plant output. The 29 twins that lead with the dek do **not** fire, which
is the negative case that matters most here - if they did, the check would
have quietly settled the editorial call in item 2.

Generated patches were grepped for control bytes as the last step of each
install, the 12-15 rule, and the one block containing backslashes was read
back through `cat -A` to confirm `\s+` survived as two characters.

## Part 3 - For you

**1. Nothing is live, and it is now twelve days.** Unchanged in kind from the
last four reports and worse in degree. `publish_state` reads **150
reader-facing files not committed, 16 of them never tracked**, against HEAD
`7fd1f48` of **2026-12-05**. Verified against the live domain this pass:
`blog.dugong.live/sitemap.xml` serves **120 URLs with a newest `lastmod` of
2026-12-04**, against 128 and 2026-12-16 in this tree. `git rev-list --count
origin/main..HEAD` is 0, so this is not a forgotten push; the work was never
committed at all.

What a crawler cannot see today: **eight dispatches** published 12-09 through
12-16, the 222 internal links restored on 12-07, the two `rel="alternate"`
links and the `encoding` block that are the only markup on this site naming
`llms.txt` and `llms-full.txt`, the 126-page Blog-to-WebSite edge of 12-14,
the publisher identity written 12-15, and the 116 page-node edges written
today.

No autonomous run has ever committed or pushed here, by deliberate precedent,
and this one did not either. **Five of the last six passes have now closed on
this item, and the backlog has roughly doubled since 12-08.** Everything else
in this report is worth nothing until a crawler can see it. You were sent a
notification at the top of this pass.

**2. One editorial decision, and it is worth more than it looks.** Item 2 of
Part 1: should an md twin's lead summary be the page's **meta description** or
its **visible dek**? llms-full.txt has already answered dek, 113 to 2, and the
md twins answer meta description, 87 to 29. One of the two files is wrong on
roughly 87 dispatches either way. The decision is one sentence from you and the
repair is one writer afterwards:

- **If dek**: 87 md twins change, and every dispatch's two renditions then
  carry the same summary as each other and as the page a reader sees.
- **If meta description**: 29 md twins and 113 llms-full segments change, and
  the renditions then match the search result rather than the page.

The dek is what a reader is shown under the headline and what llms-full
already uses, so dek is the cheaper and more defensible answer, but it is your
call and the check accepts both until you make it.

**3. `Organization.sameAs` is still blocked on a fact about the world.**
Thirteenth report. The 12-15 pass searched and the full table is in the README
so no later pass repeats it: no Wikidata item, no company-directory entry and
no social profile for this Dugong exists, and dugong.live publishes none. One
action by you unblocks it: name or create a LinkedIn company page, a Crunchbase
profile or a Wikidata item.

**4. The New Year failures are 16 days out.** `copyright_year_stale` and
`masthead_year_stale` go red at 00:00 on 2027-01-01, on 202 pages and in
`feed.xml` simultaneously, and `ticker_month` recurs the same day. The
copyright half is one `sed` and was deliberately not run early, because
writing 2027 into a footer in December would be false for sixteen days. The
masthead half still needs the decision nothing on the site records: **is
January Vol. 05 or Vol. 01?** That answer is the whole of the blocker.

**5. All 129 pages still share one `og:image`.** Measured, not fixed, for the
same reason as last pass: per-page cards mean generating and checking 129
images against the stated dimensions, which is a design decision.

**6. The publishing run still does not take the lock**, fourteenth ask. This
pass was lucky again: the run finished one minute before it started.

**7. The heartbeat did not run.** This pass started a heartbeat on the lock and
its mtime never advanced on its own; the lock was kept fresh by this pass
touching it by hand at each step. The device shell does not keep a backgrounded
process alive between calls, which is the mechanism the 11-29 report was
missing when it recorded the heartbeat as unimplemented. **A heartbeat cannot
be a background process here.** If it is wanted, the holder has to re-touch
the lock on every call it makes, which is what happened today and what the next
pass should do deliberately rather than discover.

**8. The newsletter form still claims a subscription that never happens**,
eighteenth pass.

**9. One oddity, recorded because this project's whole method is not trusting
claims.** A tool result in this session carried a line that the plant script
cannot print, asserting that an earlier run's output was being replayed and
had not been re-run. The script's only possible output is its two formatted
result lines, confirmed by reading its source. The plants were therefore re-run
from scratch and both branches were confirmed to fire, so nothing in Part 2
rests on that line. It changed no conclusion and is noted only so that a later
pass reading this transcript knows it was seen and handled rather than
believed.

## Note for the next run

**Dump the graph, not the node.** The 12-15 report said dump the node rather
than count it and that produced two findings. Dumping every type's property
inventory across every page, as one table, produced today's in one command -
and the gap it exposed had been sitting in plain sight through eleven passes
that each read the one property they already knew about.

**Read the same field in two renditions side by side.** Item 2 could not have
been found any other way. Every rendition check in this file compares a
rendition against the page; this one compared two renditions against each
other and found that both were self-consistent, both carried a true sentence,
and they disagreed on 86 of 116 dispatches. **Self-consistency is not
agreement**, and a per-file check cannot tell the difference.

**Do not believe a writer that reports zero.** `01-ground-webpage-node.py`
printed `0 written, 0 already carried both, 0 refused` on a tree that needed
116 edits, because its span finder matched the node's `@id` *and* the
`mainEntityOfPage` reference to it and so refused both. That is the 11-04
reference-versus-definition rule applying to a writer rather than a check,
written up in the README. A writer's target selector needs a check's
scepticism.

**Reproduce the bed's exit code, not only its header line.** The scratch copy
for this pass was red on 128 pages for its first hour because the tar left the
PNGs behind, and the control run reported `EXIT=0` because `$?` after a pipe
into `head` is `head`'s status. Use `${PIPESTATUS[0]}` or redirect to a file.
Written up in the README; a bed is an instrument and gets an instrument's
scrutiny.

---

Lock released at 10:59 UTC, `pass=seo-2026-12-16 status=released`.
