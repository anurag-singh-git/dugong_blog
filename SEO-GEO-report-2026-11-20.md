# SEO / GEO report - 2026-11-20

Scheduled SEO/GEO pass over blog.dugong.live, run against the mounted repository. The run was
scheduled for 10:35 UTC and fired at 13:45. Final state: **112 rendered pages, 82 redirect stubs,
99 dispatches, 111 sitemap URLs, 99 feed items**, `seo-check.py` PASS before and after.

The pass found one class of defect, fixed it on the three pages that carry it, added seven
invariants and extended an eighth, and verified all eight fail-loud by planting their defect in a
copy of the real tree after the last edit to either file.

Two method notes first, because one of them is the reason this report exists in the shape it does.

**The publishing run overwrote 87 files in the middle of this pass, and the hash check caught it.**
The 11-19 report's standing finding is that two scheduled runs share this repository and neither
announces itself, and its remedy was "the hash check against the snapshot has to happen immediately
before the write and not only after it". That is exactly what happened. This pass snapshotted the
tree at 13:50 and had a verified fix, a patched checker and eight passing plant tests by 14:06. At
14:00 the publishing run shipped dispatch Nº 145 and rewrote 87 files, **including all three of this
pass's targets**: `index.html`, `priya-singh.html` and `llms.txt`. The pre-write hash check refused
to apply, naming 85 drifted paths. The whole pass was rebased onto a second snapshot taken at 14:09,
re-measured, re-verified and re-planted end to end there, and only then written. Nothing was lost,
because both writers are idempotent and derive every value from the tree they are run against, which
is what made a rebase a re-run rather than a merge. **The guard the last report asked for is the
only reason this pass did not silently revert part of a dispatch.**

**A textual anchor for "which node owns this block" is not good enough.** The first version of the
writer attributed each `knowsAbout` array to the last `@id` appearing before it in the file, and got
`#organization` for all four, because a `Person` node writes a nested `worksFor: {"@id": .../#organization}`
between its own `@id` and its `knowsAbout`. The writer now pairs blocks to nodes by position in a
document-order walk and **verifies each pairing by parsing the block and comparing it to the node's
own value**, which is what caught the bug. The check cost four lines and would have written three
authors' expertise onto the publisher.

## Part 0 - The tree as found

| | |
|---|---|
| rendered pages | 112 |
| grounded entity references in `about` and `mentions` | 403, **111 names to 111 items, one to one** |
| entity references in `knowsAbout` | 29, **0 grounded** |
| pages carrying an entity node of their own | 109 of 112 |
| `node_definition_conflict` reads | scalars |
| `person_restatement_incomplete` reads | which properties are present |
| either of them reads a list | no |

## Part 1 - The one property on the site that grounds nothing

Three passes have now worked on entity grounding. 11-17 gave every `about` entity its Wikidata IRI
as its own `@id` and settled the three cases where one name resolved to two items. 11-18 gave the
`FAQPage` and `HowTo` an `about` that agrees with their article's. 11-19 carried the entity list into
the md renditions and llms-full.txt. Every one of them read `about` and `mentions`.

**Nothing has ever read `knowsAbout`**, and it is not a minor property. It is where the site states
what it and its authors know, and it sits on exactly three nodes: `#organization`, `#priya-singh`
and `#aanya-rao`. Those are the nodes a search or answer engine weighs authorship and publisher
authority by. Between them they made **29 topical claims and every one was a bare string**.

Worse than ungrounded: 13 of the 29 named a concept the site identifies by IRI somewhere else, and
nine of those used a different spelling from the site's own canonical label.

| the string | the site's label for it | the item |
|---|---|---|
| `inventory management`, `Inventory management` | Inventory management | Q3761396 |
| `order fulfillment` | Order fulfillment | Q1473552 |
| `workflow automation`, `Workflow automation` | Workflow automation | Q627335 |
| `natural language programming` | Natural language programming | Q17081452 |
| `business process automation` | Business process automation | Q5001911 |
| `Shopify` | Shopify | Q7501150 |

The 11-17 pass's whole argument was that `Shopify` on 104 pages was 104 unrelated nodes until they
shared an `@id`, and that the identifier was already sitting inside each node's own `sameAs`. These
13 are the same defect one property over, and they were invisible to the check that pass installed
for a structural reason worth writing down: **the three pages that hold these nodes carry no entity
node of their own.** `index.html`, `priya-singh.html` and `aanya-rao.html` have exactly zero
grounded entities between them. The 11-17 sweep walked every `about` list on the site and there was
nothing on these three pages for it to walk, so the three pages making the site's authority claims
were the three the grounding never reached.

### What is written now

13 of the 29 are now the site's own node for that entity, copied verbatim: `@type`, `@id`, `name`
and `sameAs` exactly as the site already asserts them on a dispatch page. **No new IRI is published
and no new string is published.** The canonical spelling comes with the node, so `inventory
management` is now `Inventory management` at Q3761396 and the one-to-one mapping holds: 416 grounded
references, still 111 names to 111 items.

The other 16 stay plain text. They are `Shopify automation`, `E-commerce operations`, `Order
management`, `Shipping and fulfillment`, `Returns and refunds`, `E-commerce fraud and risk`,
`Discounts and promotions`, `Wholesale and B2B commerce`, `Product catalog operations`, `AI agents`
twice, `no-code development`, `e-commerce operations`, `returns and refunds` and `payment fraud`.
Nine of those are the site's own topic-guide names, which are collections rather than concepts.
Grounding any of the 16 would mean choosing a Wikidata item the site has never asserted, and
`wikidata.org` has been refused by the egress proxy on every path available to a run since 11-17, so
there is no way to check such a choice. A mixed list of identified nodes and plain strings is valid
and honest; an invented identifier is neither.

The `## Authors` block in `llms.txt` now carries an `Expertise:` line for each author, generated
from that author's page JSON-LD through `expertise_line`, in the `Name (URL)` house format the
`- Entities:`, `- Author:` and `Section anchors:` lines already use. The block named both authors,
their job titles and their beats and said nothing about what either knows, while the HTML asserted
it for both. Same gap the 11-17 pass closed for entities and the 11-19 pass for section anchors: the
site makes an assertion and the rendition it points a model at does not carry it.

## Part 2 - A Person with two different fields of expertise, found by surveying list values

`#priya-singh.knowsAbout` held **five topics on `index.html` and seven on `priya-singh.html`**. The
same identified Person claimed a different field of expertise depending on which page a consumer
read, and `returns and refunds` and `payment fraud` existed only on the page with the lower
PageRank.

This is the third hole in the same family and the family is now closed:

- `node_definition_conflict`, 11-17, compares **scalars**, so it read `knowsAbout` as a type it does
  not handle;
- `person_restatement_incomplete`, 11-19, compares **which properties are present**, and both
  definitions carried the property;
- neither compares a **value that is a list**, which is what this was.

The homepage now carries the canonical seven, which is the list on the page her own `url` names, the
rule both earlier checks use. Measured across all 112 pages, the new check reported exactly this one
conflict and nothing else. That matters because the 11-19 report rejected a property-set equality
check on shared nodes after measuring that it would fire on several hundred correct pages: a list is
compared **only where two definitions both assert it**, so the 110 restatements of `#blog` and the
100 of `#organization` that deliberately omit a list are not findings.

## Part 3 - What was deliberately not written

The pass held to the rule the 11-19 pass set: every value written is either an address already in
the markup or a scalar the same page already asserts. Five things were considered and dropped.

**An IRI for any of the 16 unmatched topics.** Above. The nine guide names are collections, not
concepts, and the rest would need `wikidata.org`, which a run cannot reach.

**An `@id` for the eight topic guides' first `about` entity.** Each guide's `about[0]` is a bare
`{"@type": "Thing", "name": "Shopify inventory automation"}`, a restatement of the page's own `name`
and `headline` as an anonymous node. It looks like the same defect and is not: the checker documents
it in a comment as deliberate, there is no Wikidata item for a site's own topic grouping, and the
only addresses available are the page's own `#collection` and `#list`, which would make the
collection about itself. Left alone and recorded here rather than quietly churned.

**An expertise line in `llms-full.txt` and the 99 md renditions.** `llms-full.txt` has no authors
block to extend, and its per-segment `Author:` line and the md header's `- Author:` line are
per-dispatch metadata. Repeating seven topics and four URLs 99 times to state a fact about two
people would cost more than it says. The HTML asserts it and `llms.txt` carries it, which is where a
model reads who stands behind the archive.

**Aligning `llms.txt`'s `Topics:` line to `#organization.knowsAbout`.** They are different lists and
the `Topics:` line is editorial prose about the site, not a rendition of a JSON-LD property.
Changing it would be rewriting copy rather than carrying an assertion across, and nothing says the
publisher's `knowsAbout` is what that line is for.

**`twitter:site` and `twitter:creator`.** Absent on all 112 pages, and the only honest value is a
real handle nobody has supplied. Item 2 below, with `Organization.sameAs`.

## Part 4 - Seven invariants and one extension, planted and verified

| check | fires when |
|---|---|
| `knowsabout_ungrounded_known_entity` | a `knowsAbout` entry is a bare string naming, case-insensitively, a concept the site grounds elsewhere |
| `knowsabout_entity_unknown` | a grounded entry's `@id` is an IRI the site asserts nowhere else |
| `knowsabout_entity_not_canonical` | its `@type`, `name` or `sameAs` differs from the site's own definition of that IRI |
| `node_list_conflict` | a shared site node's list-valued property has two different values across definitions that both assert it |
| `llms_author_unlisted` | an author page's Person is not in llms.txt's `## Authors` block |
| `llms_author_without_expertise` | that entry carries no `Expertise:` line |
| `llms_author_expertise_mismatch` | the line disagrees with the page, naming the position and both values |
| `entity_without_id` and three siblings | **extension**: the 11-17 entity loop now reads `knowsAbout` alongside `about` and `mentions`, so `entity_without_id`, `entity_id_two_names`, `entity_name_two_ids` and `entity_duplicated_in_list` cover it |

`knowsabout_entity_unknown` and `knowsabout_entity_not_canonical` are the two checks that encode
this pass's own rule rather than a general property of JSON-LD. An expertise claim is the one place
a future run will be tempted to invent an identifier, and no run can verify one, so a grounded
`knowsAbout` entry must be a node the site already defines.

**All eight were verified fail-loud by planting their defect in a copy of the rebased tree and
running the real checker, after the last edit to either file.** Eight runs, one defect each, eight
fired, exit code 1 every time, and the tree passes again with the defect removed.
`_qa_tmp/seo-2026-11-20/plant-defects.py` takes the check name as an argument.

Three of the eight plants fired more than one category, and that is correct rather than noise:
editing `priya-singh.html`'s `knowsAbout` makes it disagree with `index.html` and with `llms.txt`, so
`node_list_conflict` and `llms_author_expertise_mismatch` fire alongside the planted one. The
canonical-list and rendition checks are doing exactly what they were written to do.

The patched checker was also run against a copy of the **pre-fix** tree, twice: once before the
publishing run's collision and once after the rebase. Both times it reported
`knowsabout_ungrounded_known_entity` on 13, `llms_author_without_expertise` on 2 and
`node_list_conflict` on 1, and exited 1. **The checks read the real defects, not only planted ones,
and the counts were identical before and after a run that rewrote 87 files.**

No existing check was loosened and **no `EXCEPTIONS` entry was added.**

## Part 5 - Audit after the changes

| Check | Result |
|---|---|
| `_tools/seo-check.py` | **PASS**, 112 rendered pages, 82 stubs, 99 dispatches, 111 sitemap URLs, 99 feed items |
| grounded entity references | **403 to 416**, and still **111 names to 111 items, one to one** |
| names resolving to two items / items with two names | **0 / 0**, before and after |
| `knowsAbout` entries grounded | **13 of 31** (was 0 of 29); the other 18 are text, by the reasoning in Part 3 |
| `knowsAbout` entries that are the site's own node, verbatim | **13 of 13**, verified against the site's definition of each IRI |
| shared site nodes with a list-valued disagreement | **0** (was 1) |
| `llms.txt` authors carrying an `Expertise:` line that matches the page | **2 of 2** (was 0 of 2) |
| invariants added | **7, plus one extension**, all verified fail-loud against planted defects in the rebased tree |
| every check name the README claims is in the file | verified by `grep`, both directions, after the last edit |
| writers idempotent | verified, second run reports 0 files changed and `nothing, already installed` |
| HTML files changed | **3 of 112**: `index.html`, `priya-singh.html`, `aanya-rao.html` |
| **lines changed outside an `ld+json` block, all 112 HTML files** | **0**, verified by stripping every `ld+json` block and comparing byte for byte |
| `sitemap.xml`, `feed.xml`, `robots.txt`, `llms-full.txt`, `404.html`, the question index | **byte-identical** |
| the 99 md renditions | **byte-identical** |
| pages whose `datePublished` or `dateModified` moved | **0**, so no `lastmod` had to move |
| prose, markup, classes, stylesheets, scripts changed | none |
| em dashes, en dashes, mojibake introduced | 0 / 0 / 0 |
| duplicate element ids / broken links / anchors | 0 / 0 / 0 |
| `#organization.sameAs` | unchanged, still the one self-referential entry |
| raw cost | `index.html` +1,682 bytes, `priya-singh.html` +1,076, `aanya-rao.html` +827, `llms.txt` +552 |
| **gzipped cost** | **+623 bytes for the whole site**, 173 + 159 + 122 + 169 |

623 gzipped bytes to make the site's expertise claims resolvable, and to close the last of the three
ways a shared node could disagree with itself. The cost is low for the same reason as on 11-19: gzip
charges almost nothing for the eleventh copy of a Wikidata URL the page already contains.

**Dates were deliberately not moved.** All three HTML edits sit inside `ld+json`, nothing a reader
sees is different, and `llms.txt` gained a metadata line of the same kind the 11-17 and 11-19 passes
added without moving dates. `lastmod`-versus-`dateModified` and `index_date_before_newest_listed`
both still pass.

Changed paths in the working tree: **91**, of which **6 are this pass**: `index.html`,
`priya-singh.html`, `aanya-rao.html`, `llms.txt`, `_tools/seo-check.py`, `_tools/README.md`, plus
this report. The other 85 are today's publishing run and dispatch Nº 145. The pass's three scripts
are in `_qa_tmp/seo-2026-11-20/`, which `.gitignore` covers.

## Part 6 - Operations

**Sandbox first, then rebase, then apply.** Every write was dry-run end to end in a copy of the tree
outside the mounted folder, with the real checker run against it, before anything touched the
repository. When the publishing run invalidated that sandbox, the whole sequence was re-run from a
fresh copy of the new tree in script order and the repository was then compared file by file against
that verified sandbox: **byte-identical, every file**. One command re-applies this pass, and that is
measured rather than hoped.

**Scripts were written into the tree before being run, both writers are idempotent, and the pre-pass
tree was copied before the first write.** The three habits the 11-17 report named, followed again,
and the second of them is what made the collision survivable.

`expertise_line` lives in `_tools/seo-check.py` and is imported from there by the writer. That is the
11-02 rule for `heading_slug` and the 11-19 rule for `section_anchor_pairs`: one function, so the
page's JSON-LD and the line in `llms.txt` cannot drift apart the way the two short-answer writers
did.

## Part 7 - Needs a decision

New this report:

1. **The README table describes 160 `fail()` keys and names 26 of them.** The 11-16 lesson was that a
   report claiming a check exists is not evidence it runs, and the remedy adopted since is to `grep`
   the README's claims against the file. That `grep` is only possible for a check the README names.
   134 keys are described in prose without their name, so for those the verification the lesson asks
   for cannot be performed at all. Naming them is mechanical and touches no site content, but it is a
   large edit to a file two other runs read, so it is flagged rather than done.

Carried forward from 11-19, all re-checked today and all still open:

2. **`Organization.sameAs` still resolves nothing.** It lists `https://dugong.live`, the node's own
   `url`. **Needs someone to supply LinkedIn, X, GitHub or Crunchbase URLs.** As of today 111
   concepts are identified, 416 entity references resolve, the publisher's expertise is grounded in 2
   of 12 topics, and the publisher itself is still the one node in the graph grounded in nothing.
   `twitter:site` and `twitter:creator` are absent on all 112 pages for the same reason and would be
   answered by the same handles.
3. **`wikidata.org` and `en.wikipedia.org` are still refused by the egress proxy.** Not retested
   today beyond noting that it is what stops the 16 remaining `knowsAbout` topics from being grounded
   and stops any pass from confirming that the 111 entity IRIs resolve at all. Allow-listing the two
   hosts would unblock both.
4. **The newsletter form still tells the reader they subscribed when nothing happened.** Unchanged,
   and now three passes deep. `index.html` still carries an `onsubmit` that calls `preventDefault()`,
   writes `subscribed`, clears the field and sends the address nowhere, beside fine print claiming
   `4,200 readers`. Still the most reader-facing content defect on the site and still the one thing
   no unattended pass should decide, because all three honest repairs are product decisions. Pointing
   the field at the RSS feed the site already publishes needs no infrastructure and is honest today.
5. **876 internal links inside article bodies, 0 with a fragment.** Re-measured today, and the number
   has grown with the archive. Every target exists and the 11-19 pass established there is no
   mechanical subset. This is editorial work and remains the biggest single lever left.
6. **The lead essay still has no `FAQPage`, no `HowTo` and no `citation`**, the only one of 99 without
   any of them. Editorial.
7. **Nº 137 is filed in returns and refunds; its own cross-links point at shipping.** Unchanged since
   10-31. A one-guide edit plus four counts.
8. **Three of the twelve `ItemList` nodes carry no `description`.** Unchanged. Writing one means
   writing prose.
9. **Google Fonts is still a render-blocking third-party stylesheet, og:image is still the same banner
   on every page, and 262 operational markdown files are still served from the site root.** All
   unchanged, all three previously recorded.
10. **Two scheduled runs still write to this repository and neither knows about the other.** Promoted
    from a note to the top of this report, because today it actually happened and cost this pass a
    full rebase. The cheap guard is still a lock file in `_qa_tmp/` that each run takes and releases.
11. **A byte-compiled copy of the checker is tracked in git.**
    `_tools/__pycache__/seo-check.cpython-310.pyc` is in `git ls-files` even though `.gitignore`
    carries `__pycache__/`, because the ignore rule cannot reach a path that was already tracked when
    it was added. It is stale against the source on every commit where it is not regenerated, it is
    fetchable on the live domain under a path `robots.txt` only asks crawlers to skip, and this pass
    modified it as a side effect of the writer importing `expertise_line`. One `git rm --cached` fixes
    it permanently. Not done here: it is a git index change rather than a site change, and
    `device_bash` cannot remove files without a permission grant.
12. **Today's work is uncommitted.** 91 paths: dispatch Nº 145 and this pass. The tree was clean and
    pushed when this pass started, so this is one day old. **No autonomous run has pushed, by
    deliberate precedent, and none should start without you saying so.**
