# SEO/GEO pass, 2026-11-22

Dispatch Nº 147 shipped this morning. `seo-check.py` was green on arrival, 114 rendered
pages, 101 dispatches, every one of the 90-odd invariants holding, so this pass had to go
looking rather than cleaning up.

It took the first item on the 11-21 report's own list: that `en.wikipedia.org` had become
reachable from a run, that the 11-17 grounding had never been confirmed against the
documents it named, and that **a run which can fetch should do better than a run which
can only read**. It went further than that item asked. The reachability picture is now
clear and is worth stating precisely, because three reports have each had it slightly
wrong: **`curl` through the egress proxy refuses every one of these hosts, in both shells,
while `WebFetch` reaches `en.wikipedia.org` and every citation host and still cannot reach
`wikidata.org`.** The tool, not the host, is what decides. So the pass fetched all 253
cited urls and asked each document a question the site had never asked any of them: *is
this your address?*

27 said no.

## Part 1 - What this pass found

**One. No cited document named its publisher.** 371 `citation` nodes across 100
dispatches, and `publisher` on none of them, while the article, the `FAQPage`, the
`HowTo`, the `WebPage`, the `Blog`, the `WebSite` and all nine `CollectionPage` nodes have
carried one since they were written. A citation was the one node type on this site that
named a document and said nothing about who published it. It is also the fact an engine
cannot derive from a url: **361 of the 371 references are Shopify's own documentation**
rather than third-party commentary, and nothing in the graph said so.

**Two, and the better find. 27 of the 253 cited urls are not the address the document
gives for itself.** The 11-21 pass made each citation's `url` its `@id`, which means the
url *is* that document's identity in this graph. A non-canonical url is therefore a second
identifier for a document that already has one, which is the anonymous-node problem of
11-17 and 11-21 one level up, and it is invisible from inside the tree.

| host | cited | non-canonical |
|---|---|---|
| help.shopify.com | 87 | **15** |
| shopify.dev | 51 | **7** |
| community.shopify.com | 91 | **4** |
| third-party, nine hosts | 13 | **1** |
| community.shopify.dev | 11 | 0 |
| changelog.shopify.com | 3 | 0 |

Every one of the 253 answered HTTP 200, so **nothing this site cites is dead**. That is
worth saying plainly, because it is the result the 11-17 pass could only guess at.

What the 27 actually are:

* **Shopify moved its inventory manual.** Six help-centre citations still point into
  `/manual/products/inventory/`; the documents now live under
  `/manual/inventory-and-locations/`. **Three different urls resolved to one document**,
  `Understanding inventory states`, and **one of the three was added this morning** with
  Nº 147. Two more resolved to `Managing orders with deferred payments`.
* **Five more help-centre documents moved**, including Flow's advanced-workflows concept
  page and the profit-reports page, which gained a `default-reports/` segment.
* **Four help-centre urls carry no `/en/` locale segment**, against 83 that do.
* **shopify.dev, seven.** Three `/2026-10/` and two `/unstable/` reference pages
  canonicalize to `/latest/`. `/docs/api/admin-graphql` canonicalizes to
  `/docs/api/admin-graphql/latest`. One app guide lost an `orders-fulfillment/` segment.
* **community.shopify.com, four.** Three are **pre-migration Khoros addresses**,
  `/c/<board>/<slug>/m-p/<id>` and `/td-p/<id>`, from before Shopify moved its forum to
  Discourse; each canonicalizes to a `/t/<slug>/<id>` url with a different numeric id. One
  slug spells `fulfill` where the thread's own slug spells `fulfil`.
* **One third-party url is truncated mid-word.**
  `support.boldcommerce.com/boldsubscriptions/why-don-t-shopify-price-updates-automatically-affe`
  against a canonical of
  `/en/articles/15848464-why-don-t-shopify-price-updates-automatically-affect-existing-subscribers`.

**Three. 20 of the 371 citation names state no publication.** The house form is
`Publisher | Title` and 352 used it. Fifteen references, on six shopify.dev urls, carried a
bare document title and named no publisher anywhere. Five used a colon instead of the
pipe, and **all five arrived this morning with Nº 147** - the 11-20 `fulfilment` shape
again, a format used 352 times and typed differently once, travelling into four renditions
before anything read it. This matters more than it looks: the `- Sources:` line in the md
rendition and in llms-full.txt renders the name and nothing else, so for those fifteen the
two renditions the site tells a model to read *instead of* the page said who published
nothing at all.

## Part 2 - The one url deliberately left wrong

`shopify.dev/docs/api/admin-graphql/2026-10/enums/FulfillmentEventStatus` canonicalizes to
`/latest/`, and it is **not** corrected.

The prose of `how-to-handle-return-to-sender-orders` links that url with the anchor text
"2026-10 Admin GraphQL" and reasons about that pinned revision of the enum. Rewriting it
would leave the article arguing about one document while its own structured data cited
another. That is the exact mistake the 11-21 writer made, caught by grepping the tree after
applying, and wrote into `_tools/README.md` as a lesson: **a citation is part of the prose,
so check what the body links before changing what the graph cites.**

So this pass read the anchor text of every url it was about to move, before moving any of
them. None of the other 26 names a revision. The kept one is in the checker's exceptions,
in the `EXCEPTIONS` entry for the shared-segment check, and in the evidence file, each time
with the reason.

It is also the reason the substitution is tree-wide rather than graph-only. All 155
occurrences moved together: the `<a href>` in the body, the Markdown rendition, llms.txt,
llms-full.txt and feed.xml. Correcting only the JSON-LD would have manufactured the
disagreement the pass exists to remove.

## Part 3 - What was written

**The publishers.** 361 references carry the site's own node for Shopify, copied out of the
tree rather than typed into the writer:

```
"publisher": { "@type": "Organization",
               "@id": "https://www.wikidata.org/wiki/Q7501150",
               "name": "Shopify",
               "sameAs": [ ".../wiki/Shopify", ".../wiki/Q7501150" ] }
```

`Q7501150` is an IRI the site already asserts on 104 pages, so **no new address is
published**, which is the 11-17 argument for identifying the entities and the 11-20 rule
for `knowsAbout`. The `@type` is `Organization` rather than the `Thing` the entity lists
carry: both are true of that item, `Organization` is the narrower of the two, and
schema.org's range for `publisher` admits only Organization or Person, so a `Thing` there
is a range violation a validator reports.

The other **10, on nine third-party hosts, are named and carry no `@id` on purpose**:
National Retail Federation (2), Ship.com, Klaviyo, ShippyPro, Atlas Pickup Points, Order
Tagger, Bold Commerce, Recharge, Subi. Grounding one means minting an identifier, and
`wikidata.org` is still refused from a run. That is the 11-20 precedent exactly: that pass
grounded 13 of 31 `knowsAbout` entries from the site's own nodes and left 16 as text
rather than invent an IRI it could not check.

Two of those publishers have a legal entity that differs from the brand - Atlas Pickup
Points is published by Tale Commerce, ShippyPro by ITALIAN VALLEY SRL, both read off the
pages' own footers. The graph names the **brand**, the way it names `Shopify` rather than
`Shopify Inc.` for help.shopify.com. Both legal entities are recorded in the evidence file
so a later run does not read the brand as an error.

**The names.** 22 corrected. The 20 that stated no publication, plus two the url
corrections forced: three urls collapsing into one document left three names for it, and
two left two, so each needed a single name and in both cases the document's own h1 settled
it. One more was wrong in a way nothing had read:
`...unstable/connections/FulfillmentOrderConnection` was named `FulfillmentOrder`, a
document this site does not cite.

**Left alone, on purpose.** shopify.dev's names use **eight different spellings** for their
publication: `Shopify.dev` (18 references), none at all (15, now fixed), `Shopify Admin
GraphQL API` (11), `Shopify Dev` (9), `Shopify GraphQL Admin API` (3), `Shopify Developer
Docs` (2), `Shopify Developer Changelog` (2), `Shopify Admin GraphQL API 2026-10` (1).
Normalising them is editorial wording rather than a contradiction, and the `publisher`
property now carries the organization unambiguously whatever the name says. The inventory
is in Part 7 so a human can settle it in one line.

**The renditions.** 17 md files and 17 llms-full.txt segments had their `- Sources:` line
regenerated by the 11-21 writer, from the pages' own JSON-LD, so the three cannot drift.
100 of 100 dispatches with citations carry the line in both. llms.txt's `Source citations:`
paragraph gained the two facts that are new today.

## Part 4 - Invariants added

Twelve categories, verified fail-loud. Five rows in `_tools/README.md`.

| category | what it refuses |
|---|---|
| `citation_url_not_canonical` | any of the 26 corrected spellings, reintroduced |
| `citation_shared_last_segment` | two cited urls on one host ending in the same path segment |
| `citation_name_without_publication` | a name that is not `Publisher \| Title` |
| `citation_without_publisher` | a citation that names no publisher |
| `citation_publisher_not_a_node` | a publisher that is a bare string |
| `citation_publisher_not_an_org` | a publisher that is not an `Organization` |
| `citation_publisher_without_name` | a publisher that names nothing |
| `citation_publisher_unknown_id` | a publisher IRI the site asserts nowhere else |
| `citation_publisher_not_canonical` | a grounded publisher that disagrees with the site's own node |
| `citation_publisher_host_two_publishers` | one host given two publishers |
| `citation_publisher_name_two_ids` | one publisher grounded on one page and not another |
| `llms_source_note_mismatch` | llms.txt's paragraph disagreeing with the checker's copy |

The first of those is the first row in that file to enforce **a fact a run cannot
re-derive offline**. The table of 26 urls is written into the checker, and the fetch
results for all 253 are in `_tools/canonical-citations-2026-11-22.txt`.

That path is deliberate, and finding out why corrected a claim the 11-21 report made.
**`_qa_tmp/` is in `.gitignore`**, so the 11-21 note that its writer "is checked into
`_qa_tmp/seo-2026-11-21/`" is not true: `git ls-files _qa_tmp` returns nothing, and that
script exists on disk and in no commit. The invariant table survives a clean checkout
because it lives inside `seo-check.py`, which is tracked; the evidence behind it would not
have, so it is in `_tools/` instead, which is tracked and which robots.txt disallows in
every user-agent group. **Today's writers are in `_qa_tmp/` and are therefore also
uncommittable as they stand**, which is item 15 below.

`citation_shared_last_segment` is the half that needs no network, and it is the one that
would have caught the worst of this on its own. Three urls for one document and two for
another had each been a different name on a different page, so `citation_url_two_names`
and `citation_name_two_urls`, the two checks that settled the 11-21 contradictions, could
not see either: **the mapping from name to url stayed one to one the whole time. It was the
mapping from url to document that was broken.** Three pairs remain, all three intended,
all three in `EXCEPTIONS` with a reason each.

## Part 5 - Verification

The 11-16 row in `_tools/README.md` says a report claiming a check was added is not
evidence that it runs, and that the proof is a planted defect in the tree at the end of the
pass. The 11-21 row adds that a check can be in the file, run, and still be unable to fail.

`99-plant-citation-publisher-defects.py` plants one defect per category, each on a
different page so no plant can mask another, and reports which fired. Run against a copy of
the **live tree after the pass**:

```
12 of 12 categories fired, exit code 1
```

It earned its place twice. The first run came back with **two silent categories**, and the
cause was the plant rather than the check: a citation writes its url twice, as `@id` and as
`url`, and the plant replaced only the `@id`, which is a field the check does not read. The
second shape it caught is in Part 6.

**Nothing a reader sees moved, and this is provable rather than measurable.** No markup,
stylesheet or text changed. Checked by stripping each page's `ld+json` blocks and comparing
the remainder:

| | |
|---|---|
| rendered pages changed | 100 of 114 |
| of those, changed outside the `ld+json` blocks | **10** |
| of those 10, changed by anything other than the 26 url corrections | **0** |
| pages whose visible text changed | **0 of 114** |

`render-diff.js` was not run, and that is a deliberate call rather than a shortcut: it
needs Playwright, which exists in the cloud container and not in the device shell, so it
would have meant moving the whole tree across. For a change confined to `ld+json` bodies
and ten `href` values, a byte-level proof that nothing else differs is **stronger** than a
screenshot comparison, not weaker. The 11-17 lesson, *render the output before believing a
stylesheet improves it*, is about stylesheets. There is no stylesheet here.

Final audit on the live tree:

| | before | after |
|---|---|---|
| citation references | 371 | 371 |
| distinct cited urls | 253 | **250** |
| distinct names | 253 | **250**, one to one |
| references naming a publisher | **0** | **371** |
| publishers grounded in the site's own IRI | 0 | **361** |
| names in the house `Publisher \| Title` form | 352 | **371** |
| cited urls the document calls non-canonical | **27** | **1, by design** |
| cited urls that are dead | 0 | 0 |
| md renditions with a `Sources:` line | 100 | 100 |
| `seo-check.py` | PASS | **PASS** |

`seo-check.py` was run on the live tree after every writer, and every writer was run a
second time and reported nothing to do.

## Part 6 - The mistake this pass made

Both of this pass's own defects were in idempotence, and **both were found by running every
writer twice instead of once.**

The publisher writer verifies its own output by stripping the property it adds and
comparing what is left against the bytes that were there - the guard that makes it safe to
run unattended. It stripped that property **from its own output only**. The first run was
correct; the second compared a publisher-less rebuild against an input that already carried
one, and died on every page. Loud, at least, rather than silent.

The llms.txt paragraph failed the same way from the other side, and worse. The 11-21 writer
held its own copy of that paragraph and this pass added two sentences to it, so **running
the 11-21 writer afterwards reverted them without a word.** That is precisely the
two-short-answer-writers defect of 10-31, in a different file, five weeks later. The
paragraph now lives in the checker as `LLMS_SOURCE_NOTE`, both writers import it, and
`llms_source_note_mismatch` compares the file against it whole rather than searching it for
a phrase. Same rule as `heading_slug` (11-02), `section_anchor_pairs` (11-19),
`expertise_line` (11-20) and `sources_line` (11-21), applied for the first time to a block
of prose rather than a generated line.

The lesson, now in `_tools/README.md`: **a writer that reports "nothing, already installed"
has been tested. One that has only ever been run once has not.** The second run is the only
thing that checks the claim, and it costs one command.

## Part 7 - Needs a decision

New today:

1. **The 100 pages whose JSON-LD changed did not have their `dateModified` moved**, and
   nor did their sitemap `lastmod`. This follows the 11-21 precedent, which rewrote 99
   dispatches' citation nodes and left the dates alone, and the 11-16 reasoning that an
   edit to structured data is not an edit to the page a reader reads. **Ten of those pages
   are arguably different**, because a link in the running prose now goes somewhere else.
   It is a judgement call about what `dateModified` is for, and it is the kind of call an
   unattended run should surface rather than make.
2. **shopify.dev's eight publication spellings**, inventoried in Part 3. One line from you
   settles it: `Shopify.dev` for everything, or `Shopify.dev` for guides and `Shopify Admin
   GraphQL API` for reference pages. A writer for it is twenty lines.
3. **The reachability picture, settled, because three reports have each had a piece of it
   wrong.** Tested today, both ways, on both shells: `curl` through the egress proxy
   refuses `en.wikipedia.org`, `wikidata.org` **and every citation host** with a 403 on the
   CONNECT, while `WebFetch` reaches `en.wikipedia.org` and all 253 citation urls and still
   fails on `wikidata.org`. **It is the tool that decides, not the host.** A later run that
   concludes "the network is blocked" from a failed `curl` will be wrong, which is what
   this pass nearly did.
4. **So the 11-17 Wikipedia grounding can now be verified, and should be.** 111 Wikipedia
   targets, reachable through `WebFetch`, never once confirmed against the articles they
   name; the 11-17 pass found 3 dead links and 2 disambiguation pages among 115 **by
   reading alone**, which is the strongest possible argument that fetching them will find
   more. The 111 Wikidata Q-numbers stay unverifiable until `wikidata.org` is allowed. The
   shape is already written: `00-canonical-citation-urls.py` is a table of `asserted value
   -> what the document says`, a tree-wide substitution that moves the prose with the
   graph, an assertion that every pair was found, and a second assertion that reads the
   tree back and finds no old spelling left. Today's sweep found 27 defects in 253 urls and
   the fetching parallelises: fifteen batches, under four minutes.

Carried forward, all re-checked today and all still open:

5. **`Organization.sameAs` still resolves nothing.** It lists `https://dugong.live`, the
   node's own `url`. As of today 111 concepts, 250 cited documents and 10 publishers are
   identified or named, and the publisher of the site itself is still the one node in the
   graph grounded in nothing. **Needs you to supply LinkedIn, X, GitHub or Crunchbase
   URLs**; `twitter:site` and `twitter:creator` are absent on all 113 pages for the same
   reason and the same handles would answer both.
6. **The newsletter form still tells the reader they subscribed when nothing happened.**
   Now five passes deep. `index.html` carries an `onsubmit` that calls `preventDefault()`,
   writes `subscribed`, clears the field and sends the address nowhere, beside fine print
   claiming `4,200 readers`. Still the most reader-facing content defect on the site and
   still the one thing no unattended pass should decide, because all three honest repairs
   are product decisions.
7. **886 internal links inside article bodies, 0 with a fragment.** Re-measured today, up
   from 881 on 11-21 with Nº 147. Every section of every dispatch has been addressable
   since 11-02 and every citation since 11-21, and every editorial link still lands at the
   top of its target page. **Editorial work and still the biggest single lever left.**
8. **The lead essay still has no `FAQPage`, no `HowTo` and no `citation`**, the only one of
   101 without any of them, and so the only dispatch this pass could not touch. Re-checked
   today: its `@graph` holds a `WebPage`, a `BlogPosting` and a `BreadcrumbList` and
   nothing else.
9. **Nº 137 is filed in returns and refunds; its own cross-links point at shipping.**
   Unchanged since 10-31. A one-guide edit plus four counts.
10. **Three of the twelve `ItemList` nodes carry no `description`.** Unchanged.
11. **Google Fonts is still a render-blocking third-party stylesheet, og:image is still the
    same banner on every page, no page carries an `@media print` block, and the operational
    markdown reports are still served from the site root.** All unchanged.
12. **A byte-compiled copy of the checker is still tracked in git.**
    `_tools/__pycache__/seo-check.cpython-310.pyc`, because `.gitignore` cannot reach a path
    that was already tracked. Left byte-identical today; both writers set
    `sys.dont_write_bytecode`. One `git rm --cached` fixes it permanently.
13. **Two scheduled runs still write to this repository and neither knows about the other.**
    It did not happen today: the tree was compared against a snapshot immediately before
    the pass applied and again after, and nothing but this pass had touched it. That was
    luck in timing, not design. The cheap guard is still a lock file in `_qa_tmp/` that
    each run takes and releases. Third consecutive report to raise it.
15. **`_qa_tmp/` is gitignored, so every pass's writers live on disk and in no commit.**
    Discovered today while checking a claim the 11-21 report made in the other direction.
    The ignore rule is right about what it says - those are working snapshots, and anything
    committed there is publicly downloadable from the live domain because robots.txt is a
    request rather than an access control - but the **writers** are not snapshots, they are
    the reproducible record of what each pass did, and four weeks of them would vanish on a
    fresh clone. Either `_qa_tmp/writers/` gets un-ignored, or passes put their writers in
    `_tools/` beside the checker they patch. **One line of `.gitignore` and a decision
    about where they belong; today's are in `_qa_tmp/seo-2026-11-22/` either way.**
14. **Today's work is uncommitted, and so is the work of the three days before it.**
    Dispatch Nº 146, Nº 147, the 11-20 and 11-21 passes and this one. **No autonomous run
    has ever pushed, by deliberate precedent, and none should start without you saying so.**
    One `git add -A && git commit && git push` from a normal shell publishes all of it.

## Note for the next run

Deletion is still disabled in this mounted folder, so the git situation is unchanged: a
`git commit` writes `.git/index.lock` and then cannot remove it, and the stale lock breaks
every following git command. Nothing in this pass needs git.

The writers are in `_qa_tmp/seo-2026-11-22/`, numbered in the order they must run, and
`02-add-citation-publisher-invariants.py` has to run **before** the two rendition writers,
because they import `LLMS_SOURCE_NOTE` from the checker it installs.

And the thing worth carrying forward past any particular check: **this site had spent five
weeks making its own assertions internally consistent, and the first time anybody asked the
outside world whether they were true, one in nine was not.** Internal consistency is
cheap to verify and it is not the same thing as being right.
