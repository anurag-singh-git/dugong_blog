# SEO/GEO pass, 2026-11-23

`seo-check.py` was green on arrival: 114 rendered pages, 101 dispatches, every invariant
holding. So this pass took the first item on the 11-22 report's own list, which asked for
the 11-17 Wikipedia grounding to be confirmed against the articles it names and recorded
the 111 Wikidata Q-numbers as unverifiable "until `wikidata.org` is allowed".

**`wikidata.org` was already allowed.** Not from either shell, and not from `WebFetch`,
both of which refuse it, but from the Claude desktop browser pane, which nobody had tried.
So the pass asked both APIs, about all 111 items and all 110 Wikipedia targets, the
question the 11-22 pass asked of the 253 cited urls: *is this your address?*

Nine said no.

## Part 1 - What this pass found

**One. One in twelve of the site's entity groundings was not the concept's address.** The
11-17 pass made each entity's Wikidata URI its own `@id`, which makes that IRI the
concept's identity in this graph, and until today not one of the 111 had ever been checked
against the item it names. Nine are wrong, in four distinct shapes.

| shape | n | entities |
|---|---|---|
| Wikipedia URL is a redirect; the id is right | 4 | Product launch, Natural-language programming, Workflow automation, Backorder |
| Wikipedia URL is a Wikimedia disambiguation page, and so is the id | 2 | Return to sender, Breakage |
| Wikipedia article does not exist, and the id is a different thing | 1 | Shipping label |
| Wikidata id is not the item's own identifier | 2 | Pricing, Subscription business model |

Taken one at a time:

* **`Shipping label` was grounded in "Shirley Manson discography".** `Q7498793` is the
  discography of the Garbage singer. The site has asserted it on two dispatches since
  11-17, beside a `sameAs` pointing at `en.wikipedia.org/wiki/Shipping_label`, which **does
  not exist**: the English Wikipedia has no such article and never did. One entity,
  grounded in the wrong thing and in nothing, at the same time. It is now `Q117208324`,
  whose own label is "shipping label" and whose description is "label attached to a package
  during transport", and because that item has no sitelink in any language it joins
  `Click and collect` in `wikidata_only_entity` and its Wikipedia URL is dropped.

* **`Pricing` was settled onto a redirect, by the 11-17 pass, from a choice of two wrong
  answers.** That pass found `Pricing` reading `Q2516951` on six pages and `Q2334719` on
  one, reasoned that both pointed at one Wikipedia article so at most one could be right,
  and corrected to the majority. `Q2516951` is a **Wikidata redirect to `Q2108466`**, and
  `Q2334719` is **"legal case"**. The majority was the right *direction* and the wrong
  *identifier*, which is 19 references across 7 pages, the largest single correction here.
  The 11-17 report closed with "internal consistency is cheap to verify and it is not the
  same thing as being right"; this is that sentence about its own author.

* **`Subscription business model` was grounded in an empty item.** `Q1972241` has no
  label, no description and no sitelink in any language. This one needed no outside
  judgment to settle, only an outside fetch: the site's own `sameAs` names
  `en.wikipedia.org/wiki/Subscription_business_model`, and that article is `Q322948`.

* **Two entities named a Wikimedia disambiguation page.** `Return to sender` (`Q2146483`)
  and `Breakage` (`Q92796261`). The 11-17 pass already treats a disambiguation page as not
  an entity - it is the stated reason `wikidata_only_entity` exists - so these are the
  defect that pass was built to exclude, surviving in the half it could not fetch.
  `Return to sender` becomes `Q4114630`, "dead letter mail", "mail item for which there is
  no valid delivery address", which carries "undeliverable mail" as an alias.
  `Breakage` becomes `Q4959368`, "breakage", "services sold but not used", whose article is
  `Breakage (accounting)` - the gift-card sense the dispatch is actually about.

* **Four Wikipedia URLs were redirects**, which is the 11-22 non-canonical citation finding
  in the other half of the graph: `Product_launch` to `New_product_development`,
  `Natural-language_programming` to the unhyphenated title, `Workflow_automation` to
  `Workflow`, `Backorder` to `Stockout`.

**And one of the two disambiguation pages was linked from the running prose.** The
gift-card dispatch writes `<a href="https://en.wikipedia.org/wiki/Breakage">Breakage</a>`
in its body text, so this was not only a graph defect: a reader who clicked it landed on a
disambiguation page. Six of the site's eight prose links to Wikipedia are editorial links
of exactly this kind, and this is the first time any of the eight had been fetched.

**Two. One expertise claim, written two ways, on the two nodes that carry authorship.**
The 11-20 pass grounded 13 of the 29 `knowsAbout` entries and left 16 as plain strings.
Its own finding was that `inventory management` and `Inventory management` were two labels
for `Q3761396` with nothing saying so. Grounding fixed that for the 13. **The text half
kept the drift and nothing has read it since:**

```
#organization   "E-commerce operations"   "Returns and refunds"
#priya-singh    "e-commerce operations"   "returns and refunds"
```

Two claims, two spellings each, on `#organization` and `#priya-singh`, both restated on
`index.html` so the contradiction sits twice in one file. It reaches llms.txt too: her
`Expertise:` line there says `returns and refunds` while the organization's list says
`Returns and refunds`, in the file a model reads first. The 11-17 entity loop cannot see
any of it, because it skips anything that is not a dict and then anything with no Wikidata
URI - the 11-20 lesson again that a check reading the right file can still be blind to the
defect in it.

**Three. The reachability picture, for the fourth consecutive report, and this time as a
table.** Three tools give three different answers for the same host:

| host | `curl`, either shell | `WebFetch` | browser pane |
|---|---|---|---|
| the 253 citation hosts | 403 on CONNECT | reaches | reaches |
| `en.wikipedia.org` | 403 on CONNECT | reaches | reaches |
| `wikidata.org` | 403 on CONNECT | **refused** | **reaches** |

The 11-22 report had the first two rows right and concluded "it is the tool, not the host,
that decides". Correct, and one tool short. **A host recorded as unreachable is a claim
about the tools that were tried, and it should name them.** One in twelve of the site's
groundings was wrong for five weeks behind a host that was not blocked.

Two practical notes. `WebFetch` refuses a long url outright - `PROXY_REJECTED: url exceeds
the maximum fetchable length` killed a 50-title MediaWiki batch and a 10-title one as well
- while the browser pane has no such limit, so the API's own 50-value cap is the only thing
to batch around and 111 items took three requests. And the pane returns `api.php` JSON as
page text, so a read is one parse from being usable.

**Four. A publishing run shipped a dispatch into the middle of this pass.** 14:21 UTC,
dispatch Nº 148, with the usual tree-wide rewrite: hero, ticker, tag cloud, READ NEXT
grids, guide counts, `index.html`, both llms files, `sitemap.xml`, `feed.xml`. **This is
the collision the last three reports have each raised as a risk, happening.** It was
survivable only by luck of ordering - the entity writer had finished, the checker patch was
in the file, and a publishing run does not touch entity groundings - and the 11-16
collision was not survivable, silently reverting an entire checker patch while leaving the
site writers' output in place. What made it detectable was a count, not a diff: the checker
read 115 pages and 102 dispatches where it had read 114 and 101 ninety minutes earlier.

## Part 2 - What was changed

Four writers, in `_qa_tmp/seo-2026-11-23/`, numbered in the order they must run. Each was
run **twice on a scratch copy** before the live tree was touched, which is the 11-22
idempotence rule, and each reports "nothing to do" on its second run.

1. `01-verify-entity-grounding.py` - 84 substitutions over 11 distinct addresses and 2
   dropped `sameAs` lines, across 16 dispatches, 4 index pages, 10 md renditions,
   llms-full.txt and one prose `href`. A table of `asserted -> what the API said`, a
   tree-wide substitution that moves the prose with the graph, and a read-back that finds
   no old spelling left: the shape `00-canonical-citation-urls.py` established on 11-22.
   Adds `Shipping label` to `wikidata_only_entity`.
2. `02-add-entity-canonicality-invariants.py` - installs `NON_CANONICAL_ENTITY`, 11 rows,
   and `entity_address_not_canonical`, so a later run cannot reintroduce one of these by
   copying an old dispatch.
3. `03-normalize-knowsabout-case.py` - 7 `knowsAbout` entries over 3 pages and 2 llms.txt
   `Expertise:` lines. No entry added, removed, reworded or grounded.
4. `04-add-knowsabout-case-invariant.py` - installs `knowsabout_entry_not_house_case` and
   `knowsabout_entry_two_spellings`.

Both new checks were **run against planted defects in the tree** before being believed,
which is the 11-16 rule, and both earned it. `entity_address_not_canonical` fires on a
reverted id and on a reverted URL, naming the address the APIs gave. And the first version
of `knowsabout_entry_two_spellings` shadowed this checker's module-level `folded()` with a
loop variable, raising `UnboundLocalError` 2,900 lines away in a check that had been
passing for weeks. It was in the file, it ran, and it took the whole checker down rather
than failing quietly - but it would have been shipped unexamined by a pass that trusted its
own patch.

The evidence is `_tools/wikidata-entities-2026-11-23.txt`, tracked rather than in
`_qa_tmp/`, which `.gitignore` excludes. 111 items, 1,173 references, both APIs, one row
each.

`seo-check.py` is green on the live tree, 115 rendered pages, 102 dispatches, with
dispatch Nº 148 included.

## Part 3 - For you

1. **`Organization.sameAs` still resolves nothing**, and this is now the only node in the
   graph grounded in nothing: 111 concepts, 246 cited documents and the one publisher the
   checker will accept are all identified, and the site's own publisher lists
   `https://dugong.live`, its own `url`. **Needs you to supply LinkedIn, X, GitHub or
   Crunchbase URLs**; `twitter:site` and `twitter:creator` are absent on all 114 pages for
   the same reason and the same handles answer both. Sixth pass to raise it.
2. **The citation publisher question has changed shape and is now a decision rather than a
   blocker.** The 11-22 report left the 10 third-party publishers as bare names "because
   grounding one means minting an identifier and `wikidata.org` is still refused". It is
   not refused, so they were looked up today: **National Retail Federation is `Q6978097`
   and Klaviyo is `Q106631196`**, both clean; Bold Commerce, ShippyPro, Ship.com, Order
   Tagger and Atlas Pickup Points have no English Wikipedia article; and "Recharge" and
   "Subi" resolve only to disambiguation pages, so neither is the company. **Nothing was
   changed**, because `citation_publisher_unknown_id` requires a publisher's `@id` to be an
   identifier the site asserts elsewhere, and neither NRF nor Klaviyo is an entity any page
   is about. That guard is right and the README says not to loosen a check to pass. So the
   open question is yours: may a citation publisher introduce an IRI the site does not
   otherwise use? If yes, two of the ten can be grounded today.
3. **The newsletter form still tells the reader they subscribed when nothing happened.**
   Sixth pass. `index.html` carries an `onsubmit` that calls `preventDefault()`, writes
   `subscribed`, clears the field and sends the address nowhere, beside fine print claiming
   `4,200 readers`. Still the most reader-facing content defect on the site and still the
   one thing no unattended pass should decide, because all three honest repairs are product
   decisions.
4. **886 internal links inside article bodies, 0 with a fragment, and this pass can now
   say why four reports have left it.** Measured today against the heading ids the 11-02
   pass created: **not one of the 886 anchor texts matches a section heading on its target
   page**, exactly or at a 0.86 similarity cutoff. The anchor text is editorial prose
   ("the automation that quietly stopped running"), not a heading name, so there is no
   string rule that can place these fragments and no mechanical subset to pick off. It is
   886 editorial judgments, which is a real lever and is not a twenty-line writer. Worth
   saying plainly so the next pass does not re-measure it.
5. **The lead essay still has no `FAQPage`, no `HowTo` and no `citation`**, the only one of
   102 without any of them, and so the only dispatch today's sweep could not touch beyond
   its entity list.
6. **Nº 137 is filed in returns and refunds; its own cross-links point at shipping.**
   Unchanged since 10-31. A one-guide edit plus four counts.
7. **Three of the twelve `ItemList` nodes carry no `description`.** Unchanged.
8. **Google Fonts is still a render-blocking third-party stylesheet, og:image is still the
   same banner on every page, no page carries an `@media print` block, and the operational
   markdown reports are still served from the site root.** All unchanged.
9. **A byte-compiled copy of the checker is still tracked in git.**
   `_tools/__pycache__/seo-check.cpython-310.pyc`. One `git rm --cached` fixes it
   permanently; every writer today set `sys.dont_write_bytecode`.
10. **Two scheduled runs write to this repository and neither knows about the other, and
    today it happened.** Not a risk any more. The cheap guard is still a lock file in
    `_qa_tmp/` that each run takes and releases; `_qa_tmp/` is gitignored, so it costs
    nothing. **The cheaper half, which needs no coordination at all: a pass should re-run
    the checker at the end and compare its header line to the one it started with.** A page
    count that moved mid-pass is the one signal available for free. Fourth consecutive
    report to raise the lock.
11. **`_qa_tmp/` is gitignored, so every pass's writers live on disk and in no commit.**
    Unchanged; today's four are in `_qa_tmp/seo-2026-11-23/` and will vanish on a fresh
    clone. One line of `.gitignore`, or passes put their writers in `_tools/`.
12. **Today's work is uncommitted, and so is the work of the four days before it.**
    Dispatch Nº 146, Nº 147, Nº 148, the 11-20, 11-21 and 11-22 passes and this one: 159
    modified files and 10 untracked. **No autonomous run has ever pushed, by deliberate
    precedent, and none should start without you saying so.** One
    `git add -A && git commit && git push` from a normal shell publishes all of it.
13. **A judgment call this pass did not make.** 16 dispatches and 4 index pages had
    structured data corrected today and their `dateModified` left alone, following the
    11-22 reasoning that an edit to structured data is not an edit to the page a reader
    reads. **One page is arguably different**: the gift-card dispatch had a prose link
    repointed from a disambiguation page to a real article, which is a change a reader can
    see.

## Note for the next run

Deletion is still disabled in this mounted folder, so the git situation is unchanged: a
`git commit` writes `.git/index.lock` and then cannot remove it, and the stale lock breaks
every following git command. Nothing in this pass needed git.

**Use the browser pane for anything that has to ask the outside world a question.** It
reaches `wikidata.org`, it has no url-length limit, and it returns `api.php` JSON as page
text. Four reports in a row, including this site's two best findings, turned on what a run
could and could not fetch, and the answer has been wrong in a different way each time.

And the thing worth carrying past any particular check: the 11-22 pass closed with
*internal consistency is cheap to verify and it is not the same thing as being right*. It
had just made 111 entity identifiers internally consistent, one to one, names to items,
and it could not ask whether any of them were true. **Nine were not, and one of them said
this site was about a Garbage singer's discography.** The lesson is not that the 11-17 and
11-22 passes were careless. It is that a graph can be perfectly consistent and still point
at the wrong world, and the only thing that finds that is a fetch.
