# SEO/GEO pass, 2026-11-21

**Mode:** automated scheduled task, nobody watching. The day's publishing run had
already shipped dispatch Nº 146 and left the tree passing, so this pass started from a
clean checker and a hash gate over 303 content files.

**One thing to know before reading the rest.** The pass lost the bridge to the machine
for about forty minutes in the middle, between verifying the fix in a sandbox and
applying it. Nothing was half written: the repository held only the publishing run's
files for the whole outage, the sandbox survived in the session VM, and the gate was
re-run before the first write. The outage is recorded here because it is the first time
a pass has been interrupted between verification and application, and the habit that
made it survivable is the same one the 11-20 collision rewarded: **nothing is written to
the repository until the whole run is known good, and the scripts live in the tree rather
than in the shell's history.**

## Part 1 - What this pass found

The site cites **359 external documents in `BlogPosting.citation` across 99 dispatches**
and identified none of them. Every entry was an anonymous `WebPage` holding a name string
and a url:

```json
{ "@type": "WebPage", "name": "Shopify Help Center | Shopify Flow",
  "url": "https://help.shopify.com/en/manual/shopify-flow" }
```

So Shopify's Flow manual, cited on **50 pages, was 50 unrelated nodes**, and nothing in
the graph said any two of them were the same document. `citation` was read by nothing in
`seo-check.py`: 171 named invariants and not one of them had ever looked at the property
that carries the site's evidence.

This is the shape this file keeps finding. The 398 anonymous entity nodes before 11-17,
the 660 `ListItem` entries before 11-04, the 94 dispatches with no page node before
11-16, the `FAQPage` before 10-18: **the node exists, the identity does not.** And the
repair is the one 11-17 used, for the same reason it was cheap then. `@id` is the only
property a consumer merges on, the IRI was already sitting inside each node in its own
`url`, so making it the node's `@id` publishes **no new address**. The site was already
asserting all 359 of them.

Measured before the pass:

| | |
|---|---|
| citation references | 359 on 99 of 100 dispatches |
| carrying an `@id` | **0** |
| carrying a `publisher` | 0 |
| distinct urls | 246 |
| distinct names | **256** |
| urls given more than one name | **9** |
| names given more than one url | **1** |

246 urls under 256 names means the mapping from name to document was neither a function
nor injective, which is exactly what 11-17 found for entities and had to settle before an
`@id` could be assigned at all.

## Part 2 - The two contradictions, and how they were settled

**With network this time.** The 11-17 pass had to resolve `Order fulfillment` and
`Pricing` from the site's own evidence because `wikidata.org` is refused by the egress
proxy. The citation hosts are not: `help.shopify.com`, `community.shopify.com` and
`shopify.dev` all answer from a run. So every contested name was read off the document
itself rather than decided by counting, and **the majority was wrong twice**:

| url | the site said | the document says |
|---|---|---|
| `.../shopify-flow/reference/triggers` | "Shopify Flow triggers" **(4)**, "Triggers in Shopify Flow" (2), "Shopify Flow triggers reference" (1), and once with a colon for the house pipe | **Triggers in Shopify Flow** |
| `.../managing-orders/order-status` | "Order status", "Order status and fulfillment statuses" | **How order statuses work** (both site names were paraphrases) |
| `.../setup/shipping-profiles` | "Shipping profiles", "Setting up shipping profiles" | **Shipping profiles** |
| `.../managing-orders/canceling-orders` | "Canceling orders", "Cancelling orders" | **Canceling orders** |
| `.../shipping-labels/billing-and-taxes` | "Billing for shipping labels", "Shipping label billing, taxes and price adjustments" | **Billing for shipping labels** |
| `.../managing-labels/voiding-labels` | "Voiding shipping labels", "Changing and voiding shipping labels" | **Changing and voiding shipping labels** |
| `.../triggers/scheduled-time` | "Scheduled time", "Flow trigger, scheduled time" | **Scheduled time** |
| community `/654650` | two spellings, one with the house pipe and one with a colon | **Purchase Order - Incoming Inventory not working** |
| community `/636585` | "Request, expose ...", "Request: expose ..." | **Request: Expose shipping label cost per order via Admin GraphQL API** |

Had this been settled by majority the Flow triggers page would have kept a name its
publisher does not use, on four pages. Worth remembering the next time a pass reaches for
the majority: **it is the fallback when nothing can be checked, not the method.**

One url was corrected.
`shopify.dev/docs/api/admin-graphql/latest/enums/InventoryPurchaseOrderStatus.md` named
the **markdown rendering** of a doc page, against 57 of 58 shopify.dev citations naming
the HTML page. Both resolve 200 and the markdown version's own front matter gives the
HTML page as its `source_url`, so they are one document in two formats. No prose anywhere
on the site links it, so correcting it moved nothing a reader sees.

### The mistake this pass made

The first version of the writer also rewrote the pinned `2026-10` spelling of
`FulfillmentEventStatus` to `latest`, on a house majority of 35 to 1, and **that was
wrong.** It was applied to the repository before it was caught.

The prose of `how-to-handle-return-to-sender-orders` links that url with the anchor text
"2026-10 Admin GraphQL" and reasons about that pinned revision. Rewriting the citation
would have left the article arguing about one document while its own structured data cited
another, and the new `Sources:` line in its md rendition would have contradicted the prose
two paragraphs above it. It was caught by grepping the site for the old string after
applying, finding one survivor, and reading what the survivor was.

The repository was restored from the pre-pass snapshot byte for byte, the writer was
corrected, the whole sequence was re-run from a fresh copy, and the conflict was settled
in the **name** instead: the pinned revision now says which revision it is, in the
publisher position where an API version belongs. The two documents are both real, both
cited on purpose, and now have two names.

The lesson is in the README as a row of its own: **a citation is part of the prose, so
check what the body links before changing what the graph cites.**

## Part 3 - The renditions

The HTML spent 359 nodes naming what each dispatch is built on, and the two renditions the
site *tells a model to read instead of the page* carried no structured list of them.

**No `- Sources:` line in any of the 100 md files. None anywhere in llms-full.txt.** Both
have carried an `Entities:` line since 11-17 and a `Section anchors:` line since 11-19,
and llms.txt points a model at both files before it points at any page.

And it was worse than unstructured. **73 of the 359 cited urls, on 17 pages, appeared
nowhere in their own md at all**, up to ten on a single dispatch, because the md renditions
carry source links on first mention in prose and a citation the prose never links has
nowhere to appear. For those 17 dispatches a model reading the rendition could not see the
sources even as text.

Each md rendition and each llms-full.txt segment now carries the list, in the house
`Name (URL)` form, `; ` separated because a cited title may itself contain a comma and 23
of the 246 do. The line is rendered by **`sources_line`, which lives in
`_tools/seo-check.py` and is imported from there by the writer**: the 11-02 rule for
`heading_slug`, the 11-19 rule for `section_anchor_pairs`, the 11-20 rule for
`expertise_line`. One function, so the page's JSON-LD and the two renditions cannot drift
apart the way the two short-answer writers did.

llms.txt gained a `Source citations:` line beside its `Entity identifiers:` line, because
it is the same kind of fact: something the site has made identifiable, said once, where a
model reads first.

## Part 4 - Invariants added

Eleven, all in `_tools/seo-check.py`, all named in `_tools/README.md`.

| key | what it holds |
|---|---|
| `citation_without_id` | every citation's `@id` is its own url |
| `citation_url_two_names` | no cited url is given two names |
| `citation_name_two_urls` | no name cites two urls |
| `citation_duplicated_in_list` | no page cites one url twice |
| `citation_not_a_node` | a citation is a node, not a bare url string |
| `citation_without_url` | and it names a url |
| `md_without_sources` | every dispatch's md rendition carries a `- Sources:` line |
| `md_sources_mismatch` | and it is the page's own list, in order |
| `llms_full_without_sources` | every llms-full.txt segment header carries a `Sources:` line |
| `llms_full_sources_mismatch` | and it is the page's own list, in order |
| `llms_without_source_note` | llms.txt documents that the renditions carry it |

**Verified fail-loud, twice over, which is the 11-16 lesson.**

First, the new checker was run against a copy of the **pre-fix** tree and reported exactly
the counts measured by hand before any code was written: `citation_without_id` 359,
`citation_url_two_names` 9, `citation_name_two_urls` 1, `md_without_sources` 99,
`llms_full_without_sources` 99, `llms_without_source_note` 1, exit 1. **The checks read the
real defects, not only planted ones.**

Second, each of the eleven was planted on its own in a fresh copy of **the tree as
shipped**, and every one fired and exited 1. Four of them also pulled
`md_sources_mismatch` and `llms_full_sources_mismatch` with them, which is the
three-way consistency working as intended: changing a citation's name in the HTML makes
the two renditions disagree with it in the same run.

The harness is checked in at `_qa_tmp/seo-2026-11-21/99-plant-citation-defects.py` and
takes a tree and an optional list of keys.

No existing check was loosened and **no `EXCEPTIONS` entry was added.**

## Part 5 - Audit after the changes

| Check | Result |
|---|---|
| `_tools/seo-check.py` | **PASS**, 113 rendered pages, 82 stubs, 100 dispatches, 112 sitemap URLs, 100 feed items |
| citation references carrying their url as `@id` | **359 of 359** (was 0) |
| distinct documents / distinct names | **246 / 246, one to one** (was 246 / 256) |
| urls with two names, names with two urls | **0 / 0** (was 9 / 1) |
| urls corrected / names corrected | 1 / 19 |
| contested names verified against the document itself | **10 of 10** |
| md renditions carrying a `- Sources:` line | **99 of 99** (was 0) |
| llms-full.txt segments carrying a `Sources:` line | **99 of 99** (was 0) |
| cited urls absent from their own md | **0** (was 73, on 17 pages) |
| HTML files changed | **99 of 113** |
| **lines changed outside an `ld+json` block, all 113 HTML pages** | **0**, verified by stripping every `ld+json` block and comparing byte for byte |
| md files changed by anything other than one added `- Sources:` line | **0 of 99** |
| `sitemap.xml`, `feed.xml`, `robots.txt`, `404.html`, the question index | **byte-identical** |
| pages whose `datePublished` or `dateModified` moved | **0**, so no `lastmod` had to move |
| prose, markup, classes, stylesheets, scripts changed | none |
| em dashes, en dashes, mojibake, British spellings introduced | 0 / 0 / 0 / 0 |
| duplicate element ids / broken links / anchors | 0 / 0 / 0 |
| `_tools/__pycache__/seo-check.cpython-310.pyc` | **byte-identical** to its pre-run digest |
| invariants added | **11**, all verified fail-loud against planted defects in the shipped tree |
| every check key the README names, in the file | verified by `grep`, both directions, after the last edit |
| writers idempotent | verified, second run reports `nothing, already installed` |
| raw cost | +137,420 bytes |
| **gzipped cost** | **+20,086 bytes** |

The cost breaks down as 2,379 gzipped bytes over the 99 HTML pages, 9,024 over the 99 md
renditions, 8,506 in llms-full.txt and 177 in llms.txt. **This is far more than the 623
bytes the 11-20 pass spent and the pass is still worth it, but the reason for the
difference is worth stating:** 11-17, 11-19 and 11-20 mostly repeated URLs a page already
contained, which gzip charges almost nothing for, while the `Sources:` lines put 359
urls and 359 titles into two files that did not hold them in any form. 20KB gzipped
across 200 files is the price of the sources being legible to the audience they were
written for.

**Dates were deliberately not moved.** Every HTML edit sits inside an `ld+json` block,
nothing a reader sees is different, and the two renditions gained a metadata line of
exactly the kind the 11-17 and 11-19 passes added without moving dates.
`lastmod`-versus-`dateModified` and `index_date_before_newest_listed` both still pass.

**No render diff was run, and here is why that is not a gap.** The 11-17 report's lesson
is to render the output before believing a stylesheet improves it. This pass changed no
stylesheet, and the audit line above is a stronger proof than a screenshot comparison:
with every `ld+json` block stripped, all 113 HTML pages are **byte-identical** to their
pre-pass selves. A rendered page cannot differ from a byte-identical source.

**This pass changed 203 files:** 99 dispatch pages, their 99 md renditions, `llms.txt`,
`llms-full.txt`, `_tools/seo-check.py`, `_tools/README.md` and this report. Every one of
the 198 pages and renditions had already been modified by today's publishing run, so the
working tree's changed-path count moved by only the four files it did not already hold.
The pass's four scripts live in `_qa_tmp/seo-2026-11-21/`, which `.gitignore` covers.
The working tree now holds **224 changed paths** in all: dispatch Nº 146, the 11-20 pass,
this one and the QA run described in Part 8.

## Part 6 - Operations

**Sandbox first, then gate, then apply, then compare.** Every write was dry run end to end
in a copy of the tree outside the mounted folder, with the real checker run against it,
before anything touched the repository. The hash gate ran immediately before the first
write and not only after it: all 303 content files were compared against the pre-run
digests and none had moved. After the write, the repository was compared file by file
against the verified sandbox: **byte-identical, all 302 files.** It did not stay that way
for long, which is Part 8.

**The pass is four scripts in the tree, and step 0 is reproducible.** A copy of the
pre-pass checker with `00-add-citation-invariants.py` applied to it is byte-identical to
the checker that was verified in the sandbox, which is checked rather than assumed. That
mattered more than usual this run: the 11-16 collision lost a checker edit because the
edit existed only in the shell, and the forty-minute outage in the middle of this pass
would have cost the same thing.

**The retraction was handled by rebuilding, not patching.** When the `2026-10` rewrite
turned out to be wrong it had already been applied. The repository was restored from the
snapshot, the writer corrected, and the sequence re-run from a fresh copy, rather than the
one citation being edited back in place. One command re-applies this pass, and that is
measured rather than hoped.

## Part 7 - Needs a decision

New this report:

1. **`en.wikipedia.org` is reachable from a run and `wikidata.org` is not.** This file has
   recorded both as refused since 11-17 and half of that is now wrong: a fetch of
   `en.wikipedia.org/wiki/Order_fulfillment` succeeded today and confirmed it is a normal
   article rather than a disambiguation page, while both Wikidata item fetches failed
   outright. So a pass **can** now verify the site's 111 Wikipedia targets live, which is
   the half of the 11-17 grounding that was never confirmed and where that pass found 3
   dead links and 2 disambiguation pages among 115. It still cannot confirm a Q-number.
   Worth a pass of its own; not done here because this one was already long.
2. **The citation names that were never in conflict look sound.** Ten of the most-cited
   untouched urls were read off their own pages as a control, and **9 of 10 matched the
   site's name exactly**. The one that differs is `Shop Pay`, whose h1 is "Shop Pay
   accelerated checkout for fast, secure payments", which is a marketing headline and the
   short form is defensible. So the drift lived in the conflicts, which are now settled,
   and a full audit of all 246 titles would find little. **Recommendation: do not do it.**
3. **No citation carries a `publisher`.** 349 of the 359 are on a Shopify host and the
   site already identifies Shopify as `Q7501150` on 104 pages, so naming the publisher
   would publish no new IRI for those and would tell an engine these are first-party
   vendor documentation rather than blog posts. The other 10 are nrf.com, ship.com,
   klaviyo, shippypro, atlaspickuppoints, loopedin, boldcommerce, getrecharge and subi.co,
   and grounding those means inventing identifiers that cannot be checked while
   `wikidata.org` is refused. Partial application has precedent (11-20 grounded 13 of 31
   `knowsAbout` entries and left the rest as text), so this is a scope decision rather
   than a blocked one.
4. **The site uses 14 different publisher prefixes for 5 hosts.** `Shopify.dev` on 17
   citations, `Shopify Dev` on 8, `Shopify Admin GraphQL API` on 10, `Shopify GraphQL
   Admin API` on 3, and 14 citations with no publisher prefix at all. This is editorial
   wording rather than a contradiction, so no check enforces it, and it is the obvious
   next tidy if item 3 is taken on.

Carried forward from 11-20, all re-checked today and all still open:

5. **`Organization.sameAs` still resolves nothing.** It lists `https://dugong.live`, the
   node's own `url`, confirmed by parsing rather than grepping. **Needs someone to supply
   LinkedIn, X, GitHub or Crunchbase URLs.** As of today 111 concepts and 246 cited
   documents are identified and the publisher itself is still the one node in the graph
   grounded in nothing. `twitter:site` and `twitter:creator` are absent on all 113 pages
   for the same reason and the same handles would answer both.
6. **The newsletter form still tells the reader they subscribed when nothing happened.**
   Unchanged, now four passes deep. `index.html` still carries an `onsubmit` that calls
   `preventDefault()`, writes `subscribed`, clears the field and sends the address
   nowhere, beside fine print claiming `4,200 readers`. Still the most reader-facing
   content defect on the site and still the one thing no unattended pass should decide,
   because all three honest repairs are product decisions.
7. **881 internal links inside article bodies, 0 with a fragment.** Re-measured, and up
   from 876 on 11-20 with the archive. Every section of every dispatch has been
   addressable since 11-02 and every citation is addressable as of today, and every
   editorial link still lands at the top of its target page. **Editorial work and still
   the biggest single lever left.**
8. **The lead essay still has no `FAQPage`, no `HowTo` and no `citation`**, the only one
   of 100 without any of them, and now the only dispatch this pass could not touch.
   Editorial.
9. **Nº 137 is filed in returns and refunds; its own cross-links point at shipping.**
   Unchanged since 10-31. A one-guide edit plus four counts.
10. **Three of the twelve `ItemList` nodes carry no `description`.** Unchanged. Writing
    one means writing prose.
11. **Google Fonts is still a render-blocking third-party stylesheet, og:image is still
    the same banner on every page, and the operational markdown reports are still served
    from the site root.** All unchanged, all previously recorded.
12. **A byte-compiled copy of the checker is still tracked in git.**
    `_tools/__pycache__/seo-check.cpython-310.pyc` is in `git ls-files` even though
    `.gitignore` carries `__pycache__/`, because the ignore rule cannot reach a path that
    was already tracked when it was added. This pass left it byte-identical, verified by
    digest, because both writers set `sys.dont_write_bytecode`. One `git rm --cached`
    fixes it permanently and `device_bash` cannot remove files without a permission grant.
13. **Two scheduled runs still write to this repository and neither knows about the
    other, and today that was three.** It happened again while this report was being
    written: see Part 8. It was harmless this time and that was luck, not design. The
    cheap guard is still a lock file in `_qa_tmp/` that each run takes and releases, and
    this is now the second consecutive day a pass has been interrupted by another run.
    **Of everything on this list it is the one most likely to cost real work.**
14. **Today's work is uncommitted, and so is the work of the two days before it.** 223
    paths: dispatch Nº 146, the 11-20 pass and this one. **No autonomous run has ever
    pushed, by deliberate precedent, and none should start without you saying so.** One
    `git add -A && git commit && git push` from a normal shell publishes all of it.

## Part 8 - A third run wrote to the repository while this report was being written

Recorded in full because it is the failure mode this file fears most, and because this
time it can be reported from the inside rather than reconstructed afterwards.

**11:43:03.** Two minutes after this pass finished its own verification, a QA run wrote
**66 dispatch pages, `index.html`, `llms-full.txt` and `_tools/seo-check.py`.** It was
found by re-reading the tree rather than by being told, during a routine re-check of a
single claim in Part 5 that had read oddly.

**What it did, which was good work.** It added two invariants of its own,
`howto_step_name_fragment` and `rendition_space_before_punct`, and repaired what the first
one found: `HowToStep` `name` values that had been **truncated mid-sentence**, so a step
reading "If it's clearly unwinnable or below the fee accept it and" is now the whole
sentence it was meant to be. That is 66 pages of the two fields an answer engine lifts
from a playbook, and it is a better find than anything in this report. It also added one
British spelling key, `ageing`, from one use in a `HowTo` `description` that lived in the
structured data and in no rendition.

**What it did to this pass: nothing.** Verified rather than assumed, after the fact:

| | |
|---|---|
| `sources_line` still in the checker | yes |
| the eleven new keys still in the checker | **11 of 11** |
| their diff against this pass's checker | **164 added lines, 1 removed**, and not one of them inside this pass's block |
| citation `@id`s still on the pages | intact, verified on a page both runs wrote |
| md renditions carrying `- Sources:` | **99 of 99** |
| llms-full.txt `Sources:` lines | **99 of 99** |
| llms.txt `Source citations:` line | present |
| the three README rows this pass added | present |
| `seo-check.py` on the merged tree | **PASS** |
| three of this pass's eleven invariants, replanted on the merged tree | all three fired, exit 1 |

**Why it was harmless, and why that was luck.** The QA run read a tree that already held
this pass's work, so its 66-page rewrite carried the citation `@id`s through rather than
over. Had it instead rolled back from a snapshot taken before this pass applied, which is
exactly what the 11-04 pass suffered and the 11-16 report documents, the site writers here
are idempotent and would have survived, and **`00-add-citation-invariants.py` would have
been the thing lost**, the same single file, for the same reason. That script is checked
into `_qa_tmp/seo-2026-11-21/` and reproduces the verified checker byte for byte, so the
recovery would have been one command. That is the only reason this paragraph is a note and
not an incident.

**The tree was still warm when this was written.** The QA run had made no write for three
minutes and had not yet left a `QA-report-2026-11-21.md`, so it may have had steps left.
Anything in this report about the state of the repository is true as of 11:46 and the two
passes' claims should be read together rather than either one alone.

## Note for the next run

Deletion is still disabled in this mounted folder, so the git situation is unchanged from
every previous note: a `git commit` writes `.git/index.lock` and then cannot remove it,
and the stale lock breaks every following git command. Nothing in this pass needs git.

If you take on item 1, the useful shape is a read-only pass: fetch all 111 Wikipedia
targets, report dead links, redirects and disambiguation pages, and change nothing until
the list has been looked at. The 11-17 pass found 5 bad targets in 115 without being able
to fetch any of them, which means it found them by reading; a run that can fetch should do
better.

And if you take on item 3, `01-identify-citations.py` is the right place: it already walks
every citation node with the array's formatting preserved, and a `publisher` keyed on the
url's host is four lines inside the existing `one()` rewrite.

