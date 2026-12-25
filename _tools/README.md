# _tools

Checked-in helpers for maintaining blog.dugong.live.

The leading underscore does **not** hide this directory. The repository has a
`.nojekyll` file, so GitHub Pages serves it raw and never runs Jekyll, which
means `_tools/` is fetchable on the live domain like any other path. robots.txt
disallows it in every user-agent group and says so in its own header comment.
Corrected 2026-10-24; the earlier wording here claimed the opposite and would
have led a later run to commit something here believing it was unreachable.

## seo-check.py

The field-level invariant checker. Run it from the repository root at the end
of every blog run and every SEO/GEO pass, before committing:

```
python3 _tools/seo-check.py          # full output
python3 _tools/seo-check.py --quiet  # first 10 entries per failing category
```

Exit code 0 means every invariant holds; 1 means at least one does not. No
dependencies beyond the Python standard library, so it runs in either shell.

It checks the things the daily run has actually broken before, which is the
reason it exists rather than a general-purpose linter:

| Invariant | Why it is here |
|---|---|
| `<title>` <= 60 chars and unique | Dispatch Nº 130 shipped a 74-char title on 2026-10-17 |
| meta description 70-165 chars, unique, matching og: and twitter: | Dispatch Nº 129 shipped a 201-char description on 2026-10-16 |
| every page's `dateModified` agrees with its sitemap `lastmod` | Drifted on 4 pages on 10-16 and 3 more on 10-17, each time because the run updated content and counts but not dates |
| every `about` entity carries a Wikidata `sameAs`, and a Wikipedia one unless listed in `wikidata_only_entity` | 3 of 115 Wikipedia targets turned out to be dead links and 2 pointed at disambiguation pages |
| JSON-LD parses; one h1; canonical == filename == og:url | Standing audit |
| BlogPosting carries all 20 fields worth having | Standing audit |
| FAQPage questions all have a non-empty acceptedAnswer | Standing audit |
| HowTo steps are typed and named | Standing audit |
| BreadcrumbList and ItemList positions run 1..n | The run renumbers these by hand |
| sitemap has no duplicates, ghosts or redirect stubs, and lists every rendered page | Standing audit |
| feed item count equals the dispatch count, no ghost links | Standing audit |
| every dispatch is in llms.txt, llms-full.txt and /md/, and links its Markdown alternate | Added 10-16, easy to forget on a new post |
| every HowTo step's `text` and `name` appears verbatim in the visible page | On 2026-10-18 every one of the 82 HowTo blocks was a paraphrase: 453 of 572 step texts appeared nowhere on the page |
| HowTo step count equals the visible `<pre id="playbook">` step count | 6 pages claimed a seventh step the reader never sees |
| every node in a `@graph` carries an `@id` | 81 FAQPage and 83 BreadcrumbList nodes had none, so nothing could reference them |
| the article claims its HowTo and FAQPage via `hasPart` | Adjacency in a `@graph` array asserts no relationship; the edge has to be written |
| no broken internal links, in-page anchors or cross-file anchors | Standing audit |
| no duplicate element ids, no mojibake, no em or en dashes | House style |
| robots.txt declares a Sitemap and disallows the three report prefixes in every user-agent group | A named group ignores the `*` group, so this has to be per-group |
| every `author` node carries a `url` and an `@id` | Aanya Rao wrote the lead essay and had no author page for five months, so her author node was the only one of 86 that resolved to nothing |
| every `CollectionPage` `about` includes at least one entity with a `sameAs` | The 8 topic guides each described themselves with a bare `Thing` name while the dispatches underneath them carried 316 grounded entity references |
| every dispatch appears in all three llms.txt lists | Dispatch Nº 131 was in "Articles" and "Markdown versions" and missing from "Full index" |
| each llms.txt topic-guide count equals the guide's ItemList and its visible card count | The inventory guide read 16 in llms.txt and 17 everywhere else for four days |
| no container holding links lacks an anchor rule in that page's stylesheet | `.article-dek` had no `a` rule, so 15 editorial links on 11 pages rendered in the dek colour with no underline and read as plain text |
| every archive-shaped READ NEXT grid carries every dispatch newer than its own newest card. A grid is archive-shaped when it holds ten or more cards and its *leading run* of newest-first dates is at least six long | On 2026-10-21 six dispatches published 10-15 to 10-21 sat in 2 or 3 grids against 73 to 82 for every other dispatch. The grid is written at publication and no later run went back to extend it, so each new post stayed outside the site's own link graph. Tightened 2026-10-24: the first version tested the first ten dates and exempted any grid that failed, which let Nos 119, 120 and 121 through. Each has a newest-first head of six or seven followed by a curated tail, so the tenth date broke the sort and the whole grid read as curated, while the head had in fact stopped at 2026-10-14 |
| every dispatch has at least one editorial inbound link, meaning an anchor inside another page's `<article>` | Nine dispatches had none on 2026-10-21. Card grids are navigation; a link in running prose is the one that carries topical meaning. A dispatch published within three days of the newest is exempt and reported as a note |
| the READING callout's link set matches the md rendition's | The md alternate is what answer engines are pointed at. On 2026-10-21 one page's md carried the block indented as a code fence with no links parsed, one carried the sentence with no blockquote marker, and one wrote `&#9670;` into a Markdown file |
| the short answer sits in a `.short-answer` container with a single `id="short-answer"`, is named in the article's `speakable` selectors, and is carried in a `BlogPosting.abstract` that appears in the visible page | Added 2026-10-24. The block was a bare `h2` plus paragraphs with no class, `speakable` named only `.article-title` and `.faq`, and no page carried an `abstract`, so the one paragraph written to be lifted whole as the answer was the single piece of the page no machine had been told about |
| whatever llms-full.txt calls "The short answer" appears on the page and in the md | 11 of the 12 short answers existed only in llms-full.txt. The one paragraph written to be quoted back as the answer was invisible to every crawler that reads HTML |
| every count a page writes next to a list it owns agrees with that list: each topic guide's masthead and `N DISPATCHES IN THIS GUIDE` heading against its ItemList and card count, the question index masthead against the eight guides, and the homepage's question count against the index | Added 2026-10-24 (second run). The run that shipped Nº 135 added it to the inventory guide's ItemList, card grid and llms.txt and left the guide's own two visible counts behind: the masthead said 17 and the list heading said 3 against 18 actually listed. The question index said 87 dispatches against 88, and the homepage's question count drifted twice in one day, by twelve in the morning and by six again by mid-morning |
| claimed words divided by claimed minutes falls between 150 and 320 | Added 2026-10-24 (second run). Both dispatches shipped that day were labelled 10 min, putting them at 356 and 326 claimed words per minute against 172 to 312 for the other 87. 13 and 12 min put them at 274 and 272, in line with the two 3,000-word dispatches already at 11 min. Widened 2026-10-25: the pattern matched only the entity spelling of the ticker's two separators, so it read 56 of the 90 dispatches and walked past the 34 back-catalogue pages that write the same two characters literally, and a ticker it could not parse was a silent pass rather than a failure. Both are fixed, and the check now reads 90 of 90 |
| the short answer ends one blank line before the next `## ` heading, in the md rendition and in `llms-full.txt` | Added 2026-10-31. Two scripts wrote the block two ways: 25 of the 90 md files and 14 `llms-full.txt` entries ran the block's last paragraph straight into the following heading. CommonMark lets an ATX heading interrupt a paragraph, so python-markdown and marked both render it correctly and the defect hid behind that. pandoc's default markdown reader does not, and emits `<p>...last sentence. ## Next heading</p>`, swallowing the heading into the one paragraph written to be lifted whole as the answer. The md renditions exist to be read by answer engines, so the block ends the same way in all 91 |
| no `pubDate` or `lastBuildDate` in feed.xml is in the future | Added 2026-10-24 (second run). The feed went out with lastBuildDate at 13:30 UTC and its two newest items at 13:30 and 12:00, against a real time of 10:14. Aggregators suppress or mis-sort a future-dated item, and a lastBuildDate in the future is simply untrue |
| llms-full.txt carries each dispatch's READING callout as the md writes it, verbatim | Added 2026-10-24, second pass. The page-to-md check above says nothing about the third rendition, and that is the one an answer engine is pointed at. 74 of 89 segments carried the callout as `> ◆ READING:` with every URL stripped, 4 had lost the blockquote marker, 1 wrote `&#9670;` into a plain-text file and 6 had no callout at all. 9 editorial URLs survived in the whole file against 209 in the md renditions, so the one block in llms-full.txt that exists for its links was the only block without any |
| no label in the homepage `#tags` cloud points at two different dispatches | Added 2026-10-25. Three labels were used twice, each time for a different article: `split shipments`, `dimensional weight` and `order routing`. The reader sees one word twice in the same cloud, and because the cloud encodes weight as font size, `dimensional weight` appeared at 1.4rem and 2.3rem at once, so the size contradicted itself. Same link text pointing at two destinations is also WCAG 2.4.4 |
| every dispatch has at least one tag in the homepage `#tags` cloud | Added 2026-10-25. `how-to-edit-a-shopify-order-after-its-been-placed.html` and `the-death-of-the-drag-and-drop-builder.html` had none, so two live dispatches were absent from the only topical index of the whole archive the homepage offers. The cloud is written at publication, one run of tags per dispatch, and no later run goes back over it, which is the same shape as the READ NEXT drift found on 10-21 |
| no link text inside a rendered page ends in the ` | Dugong` site-name suffix | Added 2026-10-25. 404.html builds its *Latest dispatches* list from each page's `<title>`, and a title keeps the suffix only when the headline is short enough to leave room for it under the 60-character cap. Copying the title verbatim produced a list where five of ten entries carried the site name and five did not. The suffix belongs to the browser tab, never to a headline rendered inside the page |
| a dispatch's six statements of its own length all agree: both ticker spans, JSON-LD `wordCount` and `timeRequired`, the byline's `N MIN READ`, and the md rendition's `- Word count:` and `N min read` | Added 2026-10-25. Twelve dispatches disagreed, and every one was a page an earlier short-answer pass had extended: the pass raised `wordCount` in the JSON-LD and in the md and left both ticker spans on the old number, so the reader was shown a count 87 to 307 words short of the article in front of them. The read-time band check above reads the ticker, which means it had been certifying read times against the one rendition of the count that was wrong. Corrected, 2,584 words in 8 min is 323 words per minute and 3,301 in 10 min is 330, and four read times that had always passed were outside the band |
| every class used in a page's markup has at least one rule in that page's stylesheet | Added 2026-10-31. `class="short-answer"` was written into 91 dispatches across three runs and no page ever defined a rule for it. The JSON-LD named `.short-answer` in `speakable` and carried its paragraph in `abstract`, so every machine had been told the block was the liftable answer while the reader saw ordinary body prose: no container, no rule, no label, computed styles identical to any other paragraph. Same shape as the `.article-dek` anchor defect of 10-21, markup shipped ahead of the stylesheet. Four bare structural wrappers are listed in `unstyled_class` |
| the homepage hero names the newest dispatch: `.hero-issue`, `.hero-date` and the first `.stat-num` | Added 2026-10-31. All three were an issue and a week behind: the masthead read Nº 136 and OCT 24 while Nº 137 had shipped that morning. The date had already been wrong, because the run that shipped Nº 136 on 10-25 advanced the number and left the date on 10-24. `.stat-num` has equalled the issue number in every commit since the hero was written. The hero is written at publication and no later run goes back over it, the same drift shape as READ NEXT and the tag cloud |
| every section heading carries an `id` that is the slug of its own words | Added 2026-11-02. Not one of the 702 `<h2>` section headings inside an `<article>` had an `id`, on any of the 91 dispatches, so no section of any article could be cited, linked or jumped to: the whole 2,500-word page was the smallest addressable unit. The convention already existed on exactly one page, the question index, which has used `h-` plus the heading's slug since it was written, and the FAQ answers and the short answer were both addressable. The body of every article was not. This also capped the editorial linking that carried item 8 keeps measuring: all 829 internal links inside article bodies landed at the top of their target page, because there was nothing finer to point at. `heading_slug` drops rendered counts (`&middot; 86 QUESTIONS`, `18 DISPATCHES IN THIS GUIDE`) and list ordinals (`1. `) before slugging, because those move on publication and an anchor that moves with them is a dead link; a digit that is part of the heading's meaning is kept, so `h-the-14-0-8-gap` stands. One slug function, imported by the writer from the checker, so the two cannot drift apart the way the two short-answer writers did |
| 404.html's *Latest dispatches* list holds exactly the ten newest dispatches | Added 2026-11-02. The run prepends the dispatch it has just shipped and drops the oldest, so a dispatch the run never added is gone for good rather than late. Nº 137 shipped 2026-10-31 and was never added; the run that shipped Nº 138 on 11-02 prepended Nº 138 and pushed the window past it, so the list ran 11-02 then straight to 10-25 and the newest dispatch but one was missing from the only index 404.html offers. Same drift shape as the hero masthead, READ NEXT and the tag cloud: written at publication, never revisited |
| every rendered page carries a `:focus-visible` rule that sets an outline | Added 2026-11-02. 104 of the 105 rendered pages brand the keyboard focus ring `2px solid var(--lime-deep)` with a 2px offset. 404.html carried no `:focus-visible` rule at all, so its sixteen links fell back to the user agent's own ring and a keyboard user met a different, unbranded focus indicator on exactly one page of the site. Markup shipped ahead of the stylesheet, the same shape as the `.short-answer` and `.article-dek` defects |
| every dispatch has an `a.card` in the homepage article grid | Added 2026-11-02. The lead essay was the one dispatch with no card. It stayed reachable from the featured card and the tag cloud, so no link check fired, but the grid's type filter reads the cards: the `essays` pill surfaced three cards for essays that were never published and not the one real essay the site has. Every other dispatch has had a card since it shipped |
| the homepage ticker's `N NEW DISPATCH(ES) THIS MONTH` equals the dispatches published in the current calendar month | Added 2026-11-02. The run recomputes the span when it publishes and nothing touches it in between, so the claim is true on publication days and drifts afterwards. It read 15 against an October that held 17, and on the morning of 11-02, before the day's run, it still read 15 while November held none. *This month* is the reader's month, so the count is checked against today rather than against the newest dispatch's month. The check therefore fires on the first of a month until that month's first dispatch ships, which is correct: the claim really is false on those days. A run that finds it red and is not publishing should rewrite the span to the true count |
| every FAQ `Question` carries the `@id` and `url` of the `#faq-N` anchor its own markup already has, and its `Answer` carries `#faq-N-answer`, written onto the `<p class="faq-a">` in the same pass so both resolve | Added 2026-11-04. All 469 `#faq-N` anchors were in the markup and the question index's `ItemList` had already written all 469 full URLs out, while not one `Question` node in any of the 91 `FAQPage` blocks carried an `@id` or a `url`. A machine lifting an answer could name the page and nothing finer. The address existed, in a different file, and the node that owns it had never been told: the same shape as the heading ids of 11-02 |
| every `ListItem` that names a URL also names the node it lists via `item`, and that node exists somewhere on the site | Added 2026-11-04. `index.html`'s `Blog` node has referenced `#article` ids since it was written. The eight topic guides, the two author archives and the question index listed 652 items by bare URL, so every edge from an index to the thing it indexes landed on a page rather than on the node inside it. The resolution half of the check needs care: a dict holding nothing but an `@id` is a reference, not a definition, so it is excluded from the known set. Counting it let a reference vouch for itself, and the first version of the check passed a `ListItem` pointing at a node that did not exist |
| every dispatch's `isPartOf` names its topic guide as well as the Blog | Added 2026-11-04. The guides assert membership downward through their `ItemList`; no dispatch asserted it upward. The breadcrumb names the guide, but a breadcrumb is a navigation position, not membership, the same way adjacency inside a `@graph` asserted nothing before 2026-10-18 |
| every rendered page, md rendition, llms.txt, llms-full.txt and feed.xml uses the house spelling | Added 2026-11-04. The site writes American forms and overwhelmingly so: 1,222 `fulfillment` and 755 `catalog` against none of the British spelling, 236 `judgment` against one `judgement`. The day's dispatch shipped `fulfilment`, and the sweep that found it turned up seven more slips sitting in the three dispatches published since 10-31: four `colour`, one `behaviour`, one `judgement`, one `customise`, one `apologise`. Each had travelled into the md rendition, llms.txt, llms-full.txt and the feed along with the page, so one typed word became up to five published ones. The check reads the visible text, so a CSS comment that says "dek colour" is not a finding, and `cancelled` is deliberately off the table: it is the house form, 260 uses to 11, and the eleven are Shopify's own trigger names ("Order canceled"), quoted as the admin writes them. `analyse` is off it too, because the suffix pattern would read `analyses`, the plural of `analysis`, as a British verb |
| the skip link's target starts after the page's `</header>` | Added 2026-11-04. 103 pages point `.skip-link` at `#main`, which is the `<article role="main">` sitting below the masthead. index.html pointed its own at `#view-home`, the wrapper that *contains* the ticker, the header and the nav, so the one control on the page that exists to bypass the navigation put the keyboard user back above it. Verified in a browser before and after: focus now lands at the bottom edge of the nav rather than at the top of the document. WCAG 2.4.1 |
| every rendered page carries an `@media (prefers-reduced-motion: reduce)` block | Added 2026-11-04. 105 of the 106 rendered pages shorten every animation and transition for a reader who has asked the operating system for less motion. 404.html alone had no such block, so its link and summary transitions ran at full duration there and nowhere else. Exactly the shape of the `:focus-visible` gap found on the same page two days earlier, and of `.short-answer` and `.article-dek` before that: the markup ships and the stylesheet rule that belongs with it does not |
| the seven invariants documented for 2026-11-04 are actually in the file | Added 2026-11-16, and this row is a correction rather than a check. The six rows above dated 11-04 described `question_without_anchor`, `question_anchor_not_in_page`, `answer_without_anchor`, `answer_anchor_not_in_page`, `listitem_without_item`, `listitem_item_unresolved` and `dispatch_not_in_guide`, and **not one of them was in `seo-check.py`**. The 11-04 pass collided with the publishing run, which rolled the whole tree back from a snapshot mid-pass; the site writers were idempotent and were re-applied correctly, so all 481 question anchors, all 593 `ListItem` `item` edges and all 93 `isPartOf` guide references survived and were extended to dispatch Nº 140. The checker file was not re-applied. For twelve days this README described a checker that did not exist, which is the worst failure mode available to a project whose whole method is "write the invariant down so the next run cannot break it quietly". All seven are now implemented and verified fail-loud. The lesson is narrower than the collision: **a report that says a check was added is not evidence that it runs. Run it against a planted defect, in the tree, at the end of the pass.** |
| every rendered page declares what kind of page it is, and the page node claims its own breadcrumb and names its `mainEntity` | Added 2026-11-16. The 2 author archives declare a `ProfilePage` and the 9 guides a `CollectionPage`. The **94 dispatches declared nothing**: no page node of any kind, a `BreadcrumbList` referenced by no other node, and a `mainEntityOfPage` holding a bare URL string, which names a document rather than a node. Each dispatch now carries a `WebPage` at `#webpage` with `url`, `name`, `inLanguage`, `isPartOf` the `WebSite`, `primaryImageOfPage`, `mainEntity` at `#article`, `breadcrumb` at `#breadcrumb` and both dates, and `mainEntityOfPage` points at it. The check also found three index pages the same way: `aanya-rao.html`, `priya-singh.html` and `shopify-automation-questions.html` each had a `BreadcrumbList` their own page node never claimed, while the 8 guides had claimed theirs since they were written. Same shape as the FAQPage before 10-18 and the 660 `ListItem` entries before 11-04: the node exists, the edge does not. |
| a dispatch's page node and its article agree on both dates, and `primaryImageOfPage` resolves | Added 2026-11-16, with the `WebPage` node above. A second freshness claim on the same page is a second thing that can drift, and every date defect in this table began as two places holding one number. The writer refreshes the page node's dates from the article on every run and this check is what makes the refresh verifiable. |
| no index page's `dateModified` predates the newest dispatch it lists | Added 2026-11-16. The `lastmod` check above asks whether a page's `dateModified` agrees with its sitemap entry. **Both can be stale together, and on the homepage they were**: `Blog.dateModified` and the sitemap both read `2026-10-24` while the `Blog` node listed dispatches published 11-02, 11-04 and 11-07, the first of them fourteen lines below. Three publishing runs added a card, a hero masthead, a ticker count, a tag-cloud entry and a `blogPost` entry to `index.html` and none moved its date, so the most-crawled page on the site understated its own freshness by two weeks while passing every date check in this file. Agreement is not truth. The comparison is against the newest member's `datePublished`, not its `dateModified`, because membership is written on publication day and so cannot be argued with: a page cannot have listed a dispatch published on 11-07 while last changing on 10-24. A later edit to a dispatch's own prose does not oblige every index that lists it to move, which is why the looser version of this check reported six pages and five of them were correct. |
| no fragment target lands underneath the sticky nav: every page with a sticky nav declares a base `scroll-padding-top` and a >820px override | Added 2026-11-16. `.nav` is `position: sticky; top: 0`, 66px tall above 820px and 89 to 93px below it where the row wraps, and **no page declared `scroll-padding-top` at all**, so every fragment jump put the target's first ~92px behind that bar. Measured: `#faq-1` and `#main` both settled with the target's top edge at y=0 under a bar whose bottom edge was at y=92. That is the `#main` skip link on 107 pages, the six `index.html#...` links in every footer, and 470 `...#faq-N` links. WCAG 2.4.1. 404.html has no nav and is exempt by the same condition that exempts it from carrying a skip link. |
| the homepage's DISPATCH OF THE WEEK links the newest dispatch | Added 2026-11-16. `<section class="featured" id="latest">` is where the "Latest" nav link on all 107 other pages points. It still linked Nº 47, published 2026-05-28, after **47 later dispatches had shipped**, while the hero one screen above it read "ISSUE Nº 141 / NOV 16". The publishing run writes a card, a ticker count and a tag-cloud entry on publication day and has never touched this block, so the site's flagship slot could only go stale. Ties on the newest date are all accepted. |
| every row under FROM THE ARCHIVE links a page that exists | Added 2026-11-16. The "Archive" nav link on every page lands on six rows that were **bare spans**: numbers 036 to 041 and six titles ("A short history of if-this-then-that" and five more) that appear nowhere else in the repository, in feed.xml, in llms.txt or in /md/. Six dead rows describing six articles that were never published, with nothing for a reader to follow. Replaced with the six oldest real dispatches, Nº 47 to 52, each linked. |
| every entity a page is `about` carries its Wikidata URI as its own `@id` | Added 2026-11-17. The site grounded **398 entity references** across 105 pages in Wikidata and English Wikipedia and identified not one of them: every `about` entry was an anonymous `Thing` holding a name string and a `sameAs` array, so `Shopify` on 104 pages was 104 unrelated nodes, `E-commerce` on 46 pages was 46, and nothing in the graph said any two of them were the same thing. `@id` is the only property a consumer merges on, and the identifier was already sitting inside each node's own `sameAs`. It is now also the node's `@id`, so no new address is published: the IRI is one the site had already asserted 398 times. Before: 398 references, **116 distinct (name, id) pairs over 114 names and 113 items**, so the mapping from name to entity was neither a function nor injective. After: 395 references and **111 names to 111 items, one to one**. Exactly the shape of the FAQPage before 10-18, the 660 `ListItem` entries before 11-04 and the 94 dispatches with no page node before 11-16: the node exists, the edge does not |
| no name resolves to two Wikidata items, and no Wikidata item is given two names | Added 2026-11-17, and these are what had to be settled before an `@id` could be assigned at all. **`Order fulfillment` read Q1473552 on 21 pages and Q7100318 on one. `Pricing` read Q2516951 on six and Q2334719 on one.** Both pairs point at the *same* Wikipedia article, and one article has one Wikidata item, so the site's own evidence says at most one id in each pair is right and the outlier is a typo that travelled. `Wholesale` carried `/Wholesaling` twice, including in its own topic guide, and `/Wholesale` once, for one item. Corrected to the majority in all three. External verification was **not** possible on 2026-11-17: `wikidata.org` is refused by the egress proxy on all three network paths available to a run, so these are internal-consistency fixes and a pass with network should still confirm Q1473552 and Q2516951 against both APIs |
| no `about` list names the same Wikidata entity twice | Added 2026-11-17. Three dispatches each declared one entity twice under two names and two Wikipedia URLs: `Backorder` and `Stockout` both Q962928, `Inventory management` and `Stock management` both Q3761396, `Discounts and allowances` and `Volume discount` both Q291046. One of the four or five entities each of those pages claimed to be about was a restatement of another, which dilutes the page's own topic signal and hands a machine two labels for one identifier. Merged to one node each, the minority name kept as `alternateName` so no editorial wording was lost. The defect was invisible while the nodes were anonymous and became a hard contradiction the moment they carried an `@id`, which is the argument for identifying them |
| every dispatch's md rendition and llms-full.txt segment carries the page's entity list, verbatim | Added 2026-11-17. The HTML spent 398 nodes grounding entities and the two renditions the site *tells a model to read instead of the page* carried none of them: not one `wikidata` string in any of the 96 md files or anywhere in llms-full.txt, while every page's `rel=alternate` names its md file and llms.txt points at both. The one audience the grounding was written for was reading the rendition without it. Each now carries an `- Entities:` line, generated from the page's own JSON-LD so the three cannot drift, in the house `Name (URL)` format the `- Author:` and `Publisher:` lines already use, separated by `; ` because a name may itself end in parentheses as `Last mile (transportation)` does. llms.txt gained an `Entity identifiers:` line beside the `Section anchors:` line it has carried since 11-02, because this is the same kind of fact: something the site has made addressable, said once, where a model reads first |
| a shared site node is defined the same way everywhere it appears | Added 2026-11-17. `#aanya-rao` read `jobTitle` **'Head of Research'** on index.html against **'Head of Research, Dugong'** on her own page and on her essay, and carried no `worksFor` on index.html while both other definitions did. `#organization`'s logo carried `caption: "Dugong"` on 100 pages and no caption on the 8 topic guides. A third was found **by this check rather than by hand**, which is the best argument available for it: `#priya-singh` carried her full biography on her own page and a one-line abridgement on index.html, so the same Person had two descriptions. Aligned to the canonical one on the page her own `url` names; `#aanya-rao` on index.html carries no description at all, which is an absence rather than a contradiction and is left alone. A site-level node is restated on every page that uses it, which makes it the one part of the graph that can disagree with itself, and nothing had ever read it. The check compares scalar properties only, and only for `https://blog.dugong.live/#...` nodes: a page-scoped `@id` is already covered by `page_node_date_drift` and the date checks above |

| no `-webkit-line-clamp` anywhere is below 12 | Added 2026-11-17. `.card-dek` clamped at 5 lines, 8 on tall and wide cards. **19 deks across 11 pages needed 6 to 8 lines and were cut mid-sentence**, ten of them on `index.html`, and because the house pattern puts the payoff in the dek's last clause the ellipsis landed exactly on the sentence the card exists to sell ("The AI playbook that holds every one..." for "holds every one until the money lands"). The same clamp fails WCAG 1.4.12: with the text-spacing override applied, 281 of the 5,597 deks lose content that is fully visible without it. Measured in Chromium with the real webfonts, no dek needs more than 8 lines plain or 11 under the override, so 12 is the one value that truncates nothing in either case while staying a bound, and it costs 314px of height across all 109 pages because nothing reaches 8 today. A clamp is a silent content cut by construction, so the check is a floor on the value rather than a count of what is currently clipped |
| the base `.article-body pre` rule declares `white-space: pre-wrap` | Added 2026-11-17. The base rule set `overflow-x: auto` and left `white-space` at its initial `pre`. Playbooks are hand-wrapped to 45 to 53 characters, but **6 carry a 71-character line that renders 588px wide against a 580px content box**. Eight pixels over turns the block into a horizontally scrollable region with no `tabindex`, so its last 8px is clipped from everyone and unreachable by keyboard entirely, which is WCAG 2.1.1. The `max-width: 820px` rule has wrapped these same blocks since they were written, so every one of them already wraps on a phone; the base rule now does the same. Checking the base rule rather than the rendered width is deliberate: the defect is one long line away at any time, and a future run's long line should fail here before it ships |
| every dispatch's `FAQPage` and `HowTo` carries the address of the block it describes: `url` is the page plus `#faq-heading` or `#playbook`, and that anchor is in the markup | Added 2026-11-18. These are the two nodes on a dispatch that an answer engine lifts on their own, and **neither named a URL of any kind**. The FAQPage held `@id` and `mainEntity` and nothing else, so 499 `Question` nodes carrying the `@id` and `url` the 11-04 pass established hung under a parent that named no page at all. Both addresses already existed: `#faq-heading` is the anchor the section's own `aria-labelledby` has always pointed at, and `#playbook` is the one every `HowToStep` already writes into its own `url`. The anchor is checked against the markup as well, because a `url` naming a fragment the page does not contain is worse than no `url` |
| every `FAQPage` and `HowTo` claims its article back through `isPartOf` | Added 2026-11-18. The article has claimed both through `hasPart` since 10-18 and neither claimed anything back, which is the edge the 11-04 pass wrote for `isPartOf` on the guides and the 10-18 pass wrote for `hasPart` here. A part that names no whole is liftable and unattributable at the same time |
| every `FAQPage` and `HowTo` carries `inLanguage`, `author`, `publisher`, `about` and both dates, each agreeing with the article on the same page, and the `HowTo` an `image` | Added 2026-11-18. **Nothing in either node said who wrote it, who published it, when, in what language or about what.** A machine lifting one of the 499 answers or one of the 657 playbook steps could name the page and nothing about its provenance. Every value is one the article on the same page already asserts, and every reference points at a node already defined in the same `@graph` (`#priya-singh`, `#organization`, `#primaryimage`, and the Wikidata IRIs the 11-17 pass made the entities' own `@id`s), so nothing new is published and a disagreement can only be a drift. `inLanguage` was the proof that this drifts: 94 of the 95 `HowTo` nodes carried it and one did not, on a page nobody had touched in weeks. `about` is compared as an ordered list of `@id`s, so a part about something its own article is not about fails and the message names the position |
| every reference a part node makes resolves to a node the site defines | Added 2026-11-18, with the row above. The resolution half needs the same care as the 11-04 `ListItem` check: a dict holding nothing but an `@id` is a reference, not a definition, so the part's own `about` refs cannot vouch for themselves and the article's full entity nodes are what has to define them |
| no citation url is one the document itself says is not its address | Added 2026-11-22, and this is the first row in this table enforcing a fact a run cannot re-derive offline. The 11-21 pass made each citation's url its `@id`, so the url **is** the document's identity in this graph, and nothing had ever asked the documents whether it was their address. All **253 cited urls were fetched** and each `rel=canonical` read: every one answered 200, so nothing the site cites is dead, and **27 were not the address the document gives for itself**. help.shopify.com moved its inventory manual into `/manual/inventory-and-locations/` and 15 of its 87 citations stayed in the old tree, including **three urls that resolved to one document**, `Understanding inventory states`, one of them added that morning with dispatch Nº 147, and two that resolved to `Managing orders with deferred payments`. Four help-centre urls carried no `/en/` locale segment against 83 that do. On shopify.dev, 7 of 51: three `/2026-10/` and two `/unstable/` reference pages canonicalize to `/latest/`, the API index to `/latest`, one guide lost a path segment. On community.shopify.com, 4 of 91: three pre-migration Khoros `/c/<board>/<slug>/m-p/<id>` addresses, and one slug spelling `fulfill` where the thread's own says `fulfil`. One third-party url was **truncated mid-word**, `...automatically-affe`. 26 were corrected tree-wide, in the `<a href>` as well as the graph, because a citation is part of the prose; **one is kept non-canonical on purpose** and is the 11-21 lesson being obeyed rather than recorded, the pinned `2026-10` revision of `FulfillmentEventStatus` whose article links it with the anchor text "2026-10 Admin GraphQL". The evidence is `canonical-citations-2026-11-22.txt` beside this file, which is tracked, rather than in `_qa_tmp/`, which `.gitignore` excludes; the table of 26 is in the checker |
| no two cited urls on one host end in the same path segment | Added 2026-11-22, with the row above, and it is the half of that finding that needs no network. Three urls for `Understanding inventory states` and two for `Managing orders with deferred payments` were each a different name on a different page, so `citation_url_two_names` and `citation_name_two_urls`, which settled the 11-21 contradictions, could not see either: **the mapping from name to url stayed one to one the whole time, and it was the mapping from url to document that was broken**. Three pairs remain and all three are intended, listed in `EXCEPTIONS` with a reason each: collection conditions beside Flow's condition reference, the metafields manual beside Flow's metafield concepts, and the pinned revision beside `latest` |
| every cited document names its publisher | Added 2026-11-22. `publisher` appeared on **none of the 371 citation nodes**, while the article, the `FAQPage`, the `HowTo`, the `WebPage`, the `Blog`, the `WebSite` and all nine `CollectionPage` nodes have carried one since they were written. It was the one node type on the site that named a document and no publisher, and it is the fact an engine cannot derive from a url: **361 of the 371 references are the vendor's own manual** rather than third-party commentary. Those 361 carry the site's own node for Shopify, `Q7501150`, which 104 pages already assert, so no new IRI is published; the `@type` is `Organization` rather than the `Thing` the entity lists carry, because both are true of that item, `Organization` is the narrower, and schema.org's range for `publisher` admits only Organization or Person. The other 10, on nine third-party hosts, are **named and deliberately carry no `@id`**, because grounding one means minting an identifier and `wikidata.org` is still refused from a run: that is the 11-20 precedent, which grounded 13 of 31 `knowsAbout` entries and left 16 as text. `citation_publisher_unknown_id` and `citation_publisher_not_canonical` are what hold the line, so a later run cannot quietly invent one; `citation_publisher_host_two_publishers` and `citation_publisher_name_two_ids` are the two ways the mapping can contradict itself and are the 11-17 `entity_id_two_names` pair in a different property |
| every citation name states its publication in the house `Publisher \| Title` form | Added 2026-11-22, with the row above, because the publisher is written twice on a citation and the name is the only one of the two that reaches a reader. The `- Sources:` line in the md rendition and in llms-full.txt renders the name and nothing else, so for the **15 references whose name carried a bare document title** the two renditions the site tells a model to read *instead of* the page said who published nothing at all. Five more used a colon instead of the house pipe, and all five arrived that morning with dispatch Nº 147, which is the same shape as the 11-20 `fulfilment` slip: a format the site has used 352 times, typed differently once, travelling into four renditions before anything read it. The eight spellings shopify.dev's names use for their publication are **left alone** and recorded in the report instead: that is editorial wording rather than a contradiction, and the `publisher` property now carries the organization unambiguously whatever the name says |
| llms.txt's `Source citations:` paragraph is the one the checker owns | Added 2026-11-22, and it is a correction as much as a check. The 11-21 writer held its own copy of that paragraph and the 11-22 writer added two sentences to it, so **running the 11-21 writer afterwards reverted them without a word**: exactly the two-short-answer-writers defect of 10-31, in a different file, discovered by running both writers twice rather than once. The paragraph now lives in the checker as `LLMS_SOURCE_NOTE`, both writers import it, and the check compares llms.txt against it whole rather than searching it for a phrase. Same rule as `heading_slug` (11-02), `section_anchor_pairs` (11-19), `expertise_line` (11-20) and `sources_line` (11-21), and the first time that rule has been applied to a block of prose rather than a generated line |
| every `## ` heading in a dispatch's md rendition and in its llms-full.txt segment carries the address the page already gives it, listed in order on a `Section anchors:` line | Added 2026-11-19. Since 11-02 every section heading inside an article has carried an `id`, so any passage of any dispatch can be cited instead of the whole 2,500-word page. The two renditions the site tells a model to read *instead of* the page held **876 `## ` headings between them and not one anchor**: no `#h-` string in any of the 98 md files or anywhere in llms-full.txt, while the FAQ answers beside them have carried a `Permalink:` line each since they were written. The line is generated from the page's own markup by `section_anchor_pairs`, which lives in this checker and is imported by the writer, so the page, the md and llms-full.txt cannot drift apart the way the two short-answer writers did. 765 of the 876 headings resolve by their own visible text; `Common questions` resolves to `#faq-heading`, the anchor its section's `aria-labelledby` has always named and the `url` the `FAQPage` node has carried since 11-18, and `Read next` to `#related-heading`. A heading that resolves to nothing fails as `section_heading_without_anchor` rather than being written with an invented address, and an anchor that is named but is not an `id` in the markup fails as `section_anchor_not_in_page` |
| the rule llms.txt publishes for constructing a section anchor is the rule the site applies | Added 2026-11-19. llms.txt is the file a model reads first, and the only route it offered from a rendition to a section address was a prose construction rule: lowercase the heading's words, collapse non-alphanumeric runs to hyphens, prefix `h-`, drop rendered counts and list ordinals. **It did not say that apostrophes are dropped rather than hyphenated**, which `heading_slug` has done since 11-02 and documents in its own docstring, so the published rule turned "Why the usual fixes don't hold" into `#h-why-the-usual-fixes-don-t-hold` against a real `#h-why-the-usual-fixes-dont-hold`. 37 of the site's 766 section anchors contain an apostrophe, across 32 pages, so a model following the site's own instructions built a dead link roughly one time in twenty. A rule stated in prose cannot be executed, so what is checked is its worked examples: every `"heading" is `#anchor`` pair in the paragraph is resolved against `heading_slug` and against the markup, and the paragraph having no example at all is itself a failure. This is why the omission went seventeen days unnoticed: the one example the paragraph gave was correct |
| every `CollectionPage` carries a `headline`, and it is the node's own `name` | Added 2026-11-19. The nine `CollectionPage` nodes are the eight topic guides and the question index. On all eight guides `headline` is present and is exactly the node's `name`; the question index carried none, so the one collection whose entire purpose is to be lifted question by question was the one with no headline. A property eight of nine siblings carry is a convention, and a convention nothing reads is the drift this file exists to catch |
| a `Person` restatement that carries the biography carries the whole node | Added 2026-11-19. A shared site node is restated on every page that uses it and most of those restatements are deliberately partial: a dispatch names `#priya-singh` with a name, a url and a job title, and that is correct, so a property-set equality check would fire on 99 pages and be wrong on all of them. A restatement that carries the person's `description` is not partial, it is a full copy. `#priya-singh` on index.html carried her description, her employer and her expertise and **not `mainEntityOfPage`**, which her own page has asserted since it was written, so a consumer reading only the homepage got a Person with a `url` and no statement that any page is about her. `node_definition_conflict`, added 11-17, compares scalars and so reads a missing reference as an absence rather than a disagreement; this is the half of that check that was missing. Only `Person` nodes are read, because a Person's `url` names a page in this repository and so there is always an unarguable canonical definition to compare against |
| every entity reference in a `knowsAbout` list is the site's own node for that entity | Added 2026-11-20. The 11-17, 11-18 and 11-19 passes grounded `about` and `mentions` and brought the site to 403 identified entity references, 111 names to 111 items, one to one. **`knowsAbout` was read by nothing**, and it is the property that carries the site's expertise claims: it sits on `#organization`, `#priya-singh` and `#aanya-rao`, the three nodes a search or answer engine weighs authorship by. All **29 entries were bare strings**, and 13 of them named a concept the site identifies by IRI on another page, nine of those in a different case from the site's own canonical label, so `inventory management` and `Inventory management` were two labels for Q3761396 and nothing said they were the same thing. The three pages that hold these nodes, index.html, priya-singh.html and aanya-rao.html, also carried **no entity node of their own**, which is why the 11-17 sweep never reached them. 13 are now the site's own node, copied verbatim, so no new IRI is published; the other 16 stay text because grounding them would mean inventing one and `wikidata.org` is unreachable from a run. `knowsAbout` is also now read by the 11-17 entity loop, so `entity_without_id`, `entity_id_two_names`, `entity_name_two_ids` and `entity_duplicated_in_list` cover it; what the two new checks add is that a bare string naming a grounded concept fails (`knowsabout_ungrounded_known_entity`) and that a grounded entry must match the site's own definition of that IRI rather than assert a fresh one (`knowsabout_entity_unknown`, `knowsabout_entity_not_canonical`). Same shape as the FAQPage before 10-18 and the 660 `ListItem` entries before 11-04: the node exists, the edge does not |
| a shared site node's list-valued properties agree across its definitions | Added 2026-11-20. `node_definition_conflict`, added 11-17, compares scalars. `person_restatement_incomplete`, added 11-19, compares which properties are present. Neither reads a value that is a list, and that is exactly where the site's one real disagreement was: **`#priya-singh.knowsAbout` held five topics on index.html and seven on her own page**, so the same identified Person claimed two different fields of expertise depending on which page a consumer read, and `returns and refunds` and `payment fraud` existed only on the page with the lower PageRank. The homepage's copy is now the canonical seven. A list is compared whole and only where two definitions both assert it, because a partial restatement that omits a property is correct JSON-LD and is the 11-19 check's business: that condition is what keeps this from firing on the 110 restatements of `#blog` and the 100 of `#organization`. Measured across all 112 pages, before the fix it reported exactly one conflict and no false positives (`node_list_conflict`) |
| each author named in llms.txt's `## Authors` block carries an `Expertise:` line that matches that author's `knowsAbout` | Added 2026-11-20. llms.txt is the file a model reads first and its `## Authors` block is where it reads who stands behind the archive. The block gave both authors a job title and a beat and **said nothing about what either one knows**, while the HTML asserted it for both. The same gap the 11-17 pass closed for entities and the 11-19 pass for section anchors: the site makes an assertion and the rendition it tells a model to read *instead of* the page does not carry it. The line is rendered by `expertise_line`, which lives in this checker and is imported by the writer, the `heading_slug` and `section_anchor_pairs` rule again. An author the block does not list at all fails as `llms_author_unlisted`, a missing line as `llms_author_without_expertise`, and `llms_author_expertise_mismatch` names the position and both values rather than printing two lists of long URLs for a human to compare |

| a British inflection whose American sibling is already in the table | Added 2026-11-20 (QA pass). `HOUSE_SPELLING` matches its key plus an optional `s/d/ed/ing`, so a key that is itself an inflected form cannot reach its siblings. `labelled` has been in the table since it was written and never matched **`labelling`**, which shipped in the short answer of `how-to-segment-repeat-customers` and travelled into that page's `BlogPosting.abstract`, its md rendition and llms-full.txt, against 18 uses of `labeling` and 55 of `labeled`. `travelling` likewise never matched **`travelled`**, which sat in feed.xml against eight uses of `traveled` in the same sentence on the page, the md, llms.txt and llms-full.txt: the feed writes its own editorial summary rather than a copy of the page, so it is the one rendition that can disagree with the other four and nothing had read it. Both forms are now their own keys, with `traveller`. Checked against the whole corpus before adding, so nothing was relaxed to pass: `cancellation` (420 uses) is correct in both dialects and is deliberately not a key, and `analyse` stays off the table for the reason already recorded, confirmed again here, the corpus holds `analyses`, `analysis` and `analyst` and no verb form at all |
| every `HowToStep` `name` stands on its own | Added 2026-11-21 (QA pass). The visible playbook is a hand-wrapped `<pre>` and the step `name` is cut from it, so the one field an answer engine renders as the step headline was being cut at a column rather than at a clause. **111 of 678 step names on 64 of 113 pages**: 12 closed no bracket or quote they had opened (`If anything is off (out of window`) and 99 ended on an article, preposition, conjunction or auxiliary (`so a`, `where expiry is`, `a kept-gift return, or`). **The existing step checks could not see any of it**: *every step `name` appears verbatim in the visible page* passes on a fragment, because a fragment of the page is verbatim in the page, which is the 11-20 lesson again that a check reading the right file can still be blind to the defect in it. Only a truncation can be a fragment: where `name` equals `text` the step carries the author's own complete sentence and a stranded preposition at its end is correct English and is exempt, which is four steps today |
| no rendition writes a space before a punctuation mark | Added 2026-11-21 (QA pass). Six in llms-full.txt on one dispatch, every one directly after a Markdown link's closing paren plus one after an email address, so the sentence reached the reader as *eats your afternoon .* The page, the md twin, llms.txt and feed.xml all close those sentences tight, which makes this the 11-20 feed.xml lesson in a different file: **a rendition that is built rather than copied can drift on its own**, and llms-full.txt is the one answer engines are pointed at. The check cannot read `_unfolded_visible`, which turns every tag into a space, so a comma opening a block reads as `word , ` and the first version **fired 1092 times on a clean site**. It therefore builds its own segments: a block boundary becomes a sentinel no pattern may cross and an inline tag is removed without one, because a sentence flows through a link and does not flow across a paragraph |
| the house-spelling sweep reads each page's `ld+json` | Added 2026-11-21 (QA pass). Until today `_spell_targets` held the visible text, the md twins, llms.txt, llms-full.txt and feed.xml, and never the structured data. **`ageing` was sitting in a `HowTo` `description` the whole time** and no run could have seen it: the word is nowhere in the visible page, the md twin, llms.txt, llms-full.txt or the feed, and the site writes `aging` 146 times across those renditions. This is the hole the 11-20 pass closed for `hyphen_space` and did not close here, one table away in the same file. `ageing` is now a key, added after sweeping the whole corpus with `ld+json` included so nothing was relaxed to pass: the only two British-looking forms left are `cancelling`, which follows the house `cancelled` this file already documents, and `axe`, which is not a British form at all |
| no hyphenated compound reaches a reader with a space after the hyphen | Added 2026-11-20 (QA pass). Five on three dispatches, in three shapes, and the three shapes are the argument for where the check reads. **A source line break inside flowed prose**: `third-` ended a line and `party` began the next, which a browser renders as `third- party`, and the same for `six- pack`. **A literal space typed into the prose**: `UK- prefix`, twice, which had travelled into the FAQ answer, the JSON-LD, the md rendition and llms-full.txt. **A JSON-LD string built by collapsing a hand-wrapped `<pre>`**: the playbook on `how-to-handle-shopify-returns` breaks `zero-process` across two lines, which reads correctly on the page, and the `HowToStep` `name` and `text` generated from it carry `zero- process`, so the page was right and the two fields an answer engine lifts were wrong. The check therefore reads each page's visible text with punctuation kept, each page's `ld+json` blocks as a target of their own, and all four renditions. It cannot use `visible_text` or `_spell_targets`: `folded` strips every non-alphanumeric character, so the hyphen is gone before the pattern runs. **The first version of this check did use them, was in the file, ran, and could not fail**, which the 11-16 row below predicted exactly and which was caught only by planting the three shapes in the tree and watching nothing fire. A following `or`, `and`, `to`, `nor` or `but` is exempt, because the suspended hyphen is the one correct use of this shape and `medium- or high-risk` is the site's only instance |

| every `citation` carries its own url as its `@id` (`citation_without_id`), no cited url is given two names (`citation_url_two_names`), no name cites two urls (`citation_name_two_urls`), no page cites one url twice (`citation_duplicated_in_list`), and every citation is a node that names a url (`citation_not_a_node`, `citation_without_url`) | Added 2026-11-21. The site cites **359 external documents across 99 dispatches** and identified none of them. Every entry was an anonymous `WebPage` holding a name string and a url, so Shopify's Flow manual, cited on **50 pages, was 50 unrelated nodes**, and `citation` was read by nothing in this file. Exactly the shape of the 398 anonymous entity nodes before 11-17, the 660 `ListItem` entries before 11-04 and the 94 dispatches with no page node before 11-16: the node exists, the identity does not. `@id` is the only property a consumer merges on and the IRI was already sitting in each node's own `url`, so no new address is published. Two contradictions had to be settled first, as `Order fulfillment` and `Pricing` did on 11-17: **nine urls were given two to four names each and one name was given two urls.** Before: 359 references, **246 urls under 256 names**, so the mapping from name to document was neither a function nor injective. After: 359 references, **246 names to 246 documents, one to one**. Unlike 11-17 these were verified against the documents themselves, because the citation hosts answer from a run while `wikidata.org` does not, and **the majority was wrong twice**: the Flow triggers page is "Triggers in Shopify Flow" on two pages against "Shopify Flow triggers" on four, and both names the site gave the order-status page were paraphrases of "How order statuses work". One url was corrected, `InventoryPurchaseOrderStatus.md`, which named the markdown rendering of a doc page against 57 of 58 citations naming the HTML page, and which no prose anywhere links |
| every dispatch's md rendition and llms-full.txt segment carries the page's source list, verbatim (`md_without_sources`, `md_sources_mismatch`, `llms_full_without_sources`, `llms_full_sources_mismatch`), and llms.txt says so (`llms_without_source_note`) | Added 2026-11-21, with the row above. The HTML spent 359 nodes naming what each dispatch is built on and the two renditions the site *tells a model to read instead of the page* carried no structured list of them: **no `- Sources:` line in any of the 100 md files and none anywhere in llms-full.txt**, while both have carried `Entities:` since 11-17 and `Section anchors:` since 11-19. Worse than unstructured: **73 of the 359 cited urls, on 17 pages, appeared nowhere in their own md at all**, so for those dispatches a model reading the rendition could not see the sources even in prose. Each now carries a `Sources:` line generated from the page's own JSON-LD by `sources_line`, which lives in this checker and is imported by the writer, the `heading_slug` rule of 11-02 and the `expertise_line` rule of 11-20, in the house `Name (URL)` form separated by `; ` because a cited title may itself contain a comma and 23 of the 246 do. llms.txt gained a `Source citations:` line beside the `Entity identifiers:` line, because this is the same kind of fact: something the site has made identifiable, said once, where a model reads first |
| a citation url that the page's own prose contradicts | Added 2026-11-21 as a lesson rather than a check, because it is the mistake this pass made. The first version of the writer resolved the one name-with-two-urls conflict by rewriting the pinned `2026-10` spelling of `FulfillmentEventStatus` to `latest`, on the house majority of 35 to 1, and that was **wrong**: the prose of `how-to-handle-return-to-sender-orders` links that url with the anchor text "2026-10 Admin GraphQL" and reasons about that pinned revision, so the rewrite would have left the article arguing about one document while its own structured data cited another. Caught by grepping the site for the old string after applying, reverted, and the conflict settled in the **name** instead: the pinned revision now says which revision it is. The lesson for a later run: **a citation is part of the prose, so check what the body links before changing what the graph cites.** The two-names and two-urls checks above are deliberately left as the only enforcement, because a prose-to-citation comparison would have to read anchor text and would fire on every citation a page names without linking |
| every `Question` node's `name` and `acceptedAnswer.text` are the question and answer the page carries at the anchor that node addresses (`faqpage_anchor_text_mismatch`) | Added 2026-11-25 (QA pass). On `how-to-make-shopify-wholesale-customers-tax-exempt` the last two `Question` nodes wore each other's addresses: the node at `#faq-4` named the AI-verification question and carried its answer, and `#faq-4` on the page asks about tax charging. Each node was internally consistent, so `faq_question` and `faq_answer` passed, and both addressed a real anchor, so `question_anchor_not_in_page` passed. The 11-04 pass gave every `Question` the address of the markup it describes and **nothing has checked since that the address and the description belong to each other**, so an engine lifting `#faq-4` quoted one question and sent the reader to another. The question index, the md twin and llms-full all followed the page, which is the usual tell: when one rendition of four disagrees, it is the one nothing reads |
| llms-full.txt's own `## ` headings, not only its `Section anchors:` header line (`llms_full_faq_label`, `llms_full_faq_question_level`) | Added 2026-11-25 (QA pass) and it is the largest finding of that pass. All 103 dispatch segments advertise `Common questions (...#faq-heading)` in their header, and **83 bodies headed that section something else**: 75 `## Frequently asked questions`, 8 `## FAQ`, against 20 correct, while the page and all 103 md twins say one thing. Nine also wrote each question as a bold run inside a paragraph rather than a `### ` heading, so the question stopped being a unit anything could address or lift. `section_anchor_pairs` builds the expected list from the **md** and compares it against llms-full's **header line**; neither side of that comparison is llms-full's body, which is how four spellings of one label survived in the file answer engines are pointed at. **A check that reads a file's index and never its contents will pass a file whose contents are wrong** |
| every dispatch's `<h2>` sections appear, in order, in both its md twin and its llms-full segment (`rendition_section_headings`) | Added 2026-11-25 (QA pass). Found 5 divergences on 4 dispatches. Two segments head a section the page does not carry (`## Nine emails before ten`), one renames three and invents a fourth, and one **md twin drops an `<h2>` the page and llms-full both carry**, which matters more than it looks: `section_anchor_pairs` derives the advertised anchor list from the md, so a heading the md drops is a section of the page that no rendition gives an address to. The prose under all five was checked and is on the page, so nothing is stale; what differs is where the boundaries fall. All four dispatches sit in `EXCEPTIONS["rendition_section_structure"]` because *Nine emails before ten* reads like a section the page dropped rather than one llms-full invented, and that is a writer's call |
| no literal `“` or `”` in any rendition (`curly_double_quote`) | Added 2026-11-25 (QA pass). One of 541 FAQ questions quoted an error string in curly glyphs and carried them into all six places it appears, against 1,125 straight-quoted phrases elsewhere and the one other quoted FAQ question, which writes `"` on the page, `\"` in its JSON-LD and `&quot;` in the question index. The brand tagline is the site's one deliberate curly string and is written `&ldquo;`/`&rdquo;` as entities on 98 pages, so the **literal** glyph is an unambiguous defect shape and the check costs nothing |
| no rendition states a distance in time from the day it was written (`relative_date_claim`) | Added 2026-11-29 (QA pass). Dispatch Nº 153 shipped "That is two days away" about the 1 December 2026 protected-customer-data deadline. True for two days, false on every day after, and nothing could notice it: every other date claim on the site is absolute, so no check had ever read for a relative one. It had travelled into the md twin and llms-full.txt with the page, the 2026-11-04 shape again, except that this one rots on a timer rather than being wrong on arrival. The pattern is narrow on purpose. "this week", "last month" and "right now" are ordinary rhetoric here ("The workflow worth building this week" is a section heading on 90 dispatches) and reading those would cry wolf, per the `analyse` note. It reads only the shape that measures from the day of writing: "that is two days away", "three weeks from now", "as of today", "at the time of writing". Swept over the corpus when written: one hit, the one it was written for |

| `itemListOrder` against the dates of the pages a list names (`itemlist_order_claim`) | Added 2026-11-29. Twelve `ItemList` nodes have declared a sort order since they were written and no check had read one. All ten that list whole pages are correct, the eight guides and the two author archives, newest first. The check holds a list of pages and deliberately does not read the two that index anchors inside pages: the question index carries 547 items at `<page>.html#faq-N` over 104 distinct pages, and a host page's `datePublished` is not the sort key of a list of sections within it. A list that mixes the two shapes is refused rather than passed in silence |
| every `speakable` `cssSelector` names an element on its own page (`speakable_selector_unresolved`, `speakable_selector_unsupported`) | Added 2026-11-29. `speakable` is the field that tells a voice assistant and an answer engine which parts of the page to read out, and it is the one GEO field on this site with no visible rendition: a selector that matches nothing is not a degraded answer, it is no answer, and nothing on the page would show it. All 105 resolve today. `short_answer_not_speakable`, added earlier, reads only the `.short-answer` entry of the three; this reads all of them, and fails loudly on a selector that is not a single class rather than skipping what it cannot evaluate |
| a declared `ImageObject` `width`/`height` is the file's own (`image_object_dims`) | Added 2026-11-29. 223 width/height pairs across the site, all correct: `og-image.png` is 1200x630 and `apple-touch-icon.png` is 180x180. A social card is laid out from the stated numbers before the bytes arrive, so a stated pair the file contradicts is a broken card everywhere the page is shared. The nodes are nested rather than top-level, at `image`, `publisher/logo` and one per `blogPost` on the homepage, so the check walks the graph instead of reading `@graph[]` |
| the Google Fonts stylesheet does not block first paint (`font_css_blocking`, `font_css_pattern`) | Added 2026-11-29 (second pass), with the fix. The site loads **no images and no stylesheet of its own**, all CSS being inline, so this one third-party `<link>` was the whole of its render-blocking cost: every page's first paint waited on a round trip to `fonts.googleapis.com` and nothing else. Measured in the container with the font response delayed 2000ms, first contentful paint was 2172ms on `index.html` against **172ms** for the non-blocking triple, 2104 against 112 on a dispatch, 2036 against 40 on `404.html`, and the sheet applies in both. `render-diff.js` reports pixels and visible text identical at 1280 and 390 on 23 pages, and every body element's geometry and paint identical; its DOM and geom channels differ only by the two head elements the fix adds. Enforced here rather than left in a template because **each publishing run types the whole `<head>` as a literal inside its own throwaway builder** (`_qa_tmp/build-nNNN.py` uses the template page only for the tail after the first JSON-LD block), so a fix to 120 pages reaches tomorrow's dispatch only if the checker makes it |
| `article:published_time` and `article:modified_time` against the graph and the sitemap (`article_time_claim`) | Added 2026-11-29 (second pass). 107 pages each state their two dates a third time in `<meta property="article:*_time">`, beside the `datePublished`/`dateModified` the 10-16 check pins and the sitemap `lastmod` it pins them against. **Nothing had read either meta tag**: `article:published_time` appeared in the file only inside three date-ordering helpers, and `article:modified_time` not at all. All 107 pairs agree today. The failure this forecloses is the 10-16 one in a rendition nobody was watching: a run that updates content and the graph but not the meta tags leaves the field LinkedIn and several answer engines read stating the old day |
| `article:author` and `meta name=author` against the `BlogPosting` author (`article_author_claim`) | Added 2026-11-29 (second pass). The author's name is written three times in the head and the graph and no check compared them. 107 and 119 pages respectively, all agreeing with the author node today. Resolves an author given by `@id` through the graph rather than only reading inline `name`, because that is how the site writes it on some pages |
| `og:locale`, `<html lang>` and every `inLanguage` in the graph (`og_locale_claim`) | Added 2026-11-29 (second pass). 119 `og:locale`, 202 `<html lang>` and 545 `inLanguage` instances, all `en`, none of them ever read. A page that states two languages is a page an answer engine may file under the wrong one, so the check also fails a graph stating more than one `inLanguage` value, which no page does today |
| `og:image:width`/`height` against the PNG, and the two image alt channels against each other (`og_image_meta_dims`, `image_alt_channel_mismatch`) | Added 2026-11-29 (second pass). The 11-29 `image_object_dims` row above reads the **JSON-LD** dimensions; these are the **meta** ones, separate markup that nothing read, on 119 pages. Same argument: a card is laid out from the stated numbers before the bytes arrive. `og:image:alt` and `twitter:image:alt` are identical on all 119 pairs and are now held so, including the case where one is present and the other is not |
| `keywords`, in the two renditions that are one writer's output (`keywords_rendition_divergence`, `keywords_missing`, `keywords_empty_entry`, `keywords_duplicate_within_page`, `keywords_shared_between_pages`) | Added 2026-11-29 (second pass). Keywords exist in **three** renditions and no check had read any of them: the `<meta name="keywords">` tag on 119 pages, the `BlogPosting` `keywords` on 107, and the md twin's `- Keywords:` line on 107. The only mention in this file excluded them from the hyphen-spelling sweep, for a good reason that is not this one. The md and the JSON-LD agree **exactly on all 107**, so they are locked to each other. The meta tag **does not**: it diverges on 86 pages, and on 35 of those it is not even a superset. Which list is authoritative is an editorial question and is in the 11-29-2 report, so what is enforced here is only what holds whatever the answer: a list exists, says something, carries no empty phrase from a stray comma, repeats nothing, and is not another page's list |
| the copyright year is not behind the current year (`copyright_year_stale`) | Added 2026-12-04. The footer notice on 119 of 120 rendered pages (`404.html` has no footer) and `<copyright>` in `feed.xml`. True on arrival, false at 00:00 on 2027-01-01 on every page at once, and no publishing run goes back over a footer. The footer year is the current-year convention on this site, not the year of first publication: every page says 2026 whatever month it shipped in. **The first version of this check read only 46 of the 119 pages**, because the notice is written in two spellings, a literal `©` on 46 and `&copy;` on 73, both rendering identically; a plant on a literal page fired and the check looked finished. Both spellings and the two numeric entity forms are read now. A range (`© 2024-2026`) is read by its last year, and a year ahead of the current one is left alone |
| the masthead's volume year is not behind the current year (`masthead_year_stale`) | Added 2026-12-04. `◆ FIELD NOTES VOL. 04 · 2026`, on `index.html` twice because the ticker duplicates its track for the marquee loop. Only the year is read: the volume number is an editorial series label and nothing on the site says what increments it. Same rot date as the row above, and the two of them plus `ticker_month` are the whole of this class as far as a sweep of the corpus can find it |
| every text colour token clears 4.5:1 against every surface the site paints it on (`text_token_contrast`) | Added 2026-12-05 (QA pass). `--text-faint` was `#71716a`, which clears the floor against the flat paper background by 0.03 and against nothing else. `body::before` lays a lime glow over every page and the card art lays lime pills on top of it, and **444 runs of 12px metadata on 110 of the 122 rendered pages** sat between 4.27:1 and 4.50:1: the ticker, the bylines, every card date and read time. axe had reported `color-contrast` **incomplete** on every page, 109 times, reason "background color could not be determined due to a background gradient", so every sweep this site has run walked past it. Now `#64645d`, which clears 4.5:1 on every surface the stylesheet can put behind text including `--lime` at full strength. The check is arithmetic on the page's own `:root`, so the next token edit fires it without a rendered sweep |
| a form control's boundary clears 3:1 against its own background (`control_border_contrast`) | Added 2026-12-05 (QA pass). The site has one form field, the homepage email input, and its edge was `1px solid var(--border-strong)`, rgba(15,15,12,.18), which composites to **1.49:1** over the field's own white fill. The field sits on a lime-to-white gradient panel, so the white fill does not mark it either, at 1.12:1 against the tinted end. Nothing but that border said where to type, which is WCAG 1.4.11 at half the floor. Now `--border-control: #85857f`, 3.71:1. Buttons are deliberately out of scope: `.btn` sets a transparent border and `.btn-primary` is lime on paper at 1.05:1, which is a decision about whether a filled shape with a bold label needs an edge at all and not one a QA pass should settle alone |
| llms.txt's citation counts are the corpus's, and the canonical sweep covers every url cited (`llms_source_note_mismatch`, `citation_sweep_stale`) | Added 2026-12-05 (QA pass). `LLMS_SOURCE_NOTE` held the paragraph as literal text, which is what the 11-22 row above asked for, and three of its four counts had since gone wrong: **361 of 371 references and ten third-party publishers against 472 of 485 and thirteen**, because nine dispatches shipped citations after the 2026-11-22 sweep. The 12-05 SEO/GEO report named the drift under "Known stale, not touched" and left it. The paragraph is now a template the checker fills from the corpus, so only the sweep's own date and url count stay literal, and `citation_sweep_stale` fires the moment a dispatch cites a url nobody has fetched |
| every dispatch carries a READING callout this checker can parse (`reading_callout_unparseable`) | Added 2026-12-05. The parity check above it matched `&#9670;` alone and read 75 of 109 dispatches; the other 34 write the mark as a literal diamond and were skipped with a bare `continue`, so a page whose md link set had diverged was indistinguishable in the output from a page that passed. The widened check reads 109. An unparseable callout is a failure now, because this check is the md link set's only guard |
| every dispatch cites something, belongs to a topic guide, and carries visible FAQ items (`dispatch_without_citation`, `dispatch_without_guide`, `faq_not_on_page`) | Added 2026-12-05. Three checks were each skipping exactly one of 109 dispatches in silence, and it was the same one: the lead essay, Nº 47, which has no FAQ, cites no documentation and belongs to no guide, all three on purpose. The exemption was real and written nowhere. It is in `EXCEPTIONS` now, and any second page that falls out of these three is named |
| every READ NEXT grid is one this checker can find (`readnext_section_unparseable`) | Added 2026-12-07. `readnext_archive_stale` matched the literal `<section class="related">`; commit `7bb14c0` on 2026-11-18 gave every landmark section an `aria-labelledby`, and the check read **0 of 111 dispatches** for the 19 days after. The failed match was a bare `continue`, so its output was byte-identical to a pass. Behind it: Nos 155, 156 and 157 were in **none** of the 74 archive grids against 34 to 75 for every other dispatch, because the publishing pipeline's grid-extension step fell out between 12-04 and 12-05. 222 cards restored by hand. The pattern is now `tag_open("section", "related")` and a section that exists and cannot be parsed fails |
| every page carrying a short-answer container carries a heading this checker can find (`short_answer_heading_unparseable`) | Added 2026-12-07. Same shape, on the most GEO-consequential check on the site. The 10-24 speakable/abstract check keys on the literal `<h2>The short answer</h2>`; every page writes `<h2 id="h-the-short-answer">The short answer</h2>`, so it read **0 of 124 pages** from whenever the heading gained its id. Run tolerantly it reads 111 of 111 and finds no defect, which is luck, and the same luck the 12-05 pass had with the READING callout |
| a dispatch with no `<pre id="playbook">` is one of the two that never had one (`dispatch_without_playbook`) | Added 2026-12-07. `best-shopify-automations-to-set-up.html` is an index of the playbooks and `the-death-of-the-drag-and-drop-builder.html` is an essay. Both deliberate, neither written down, both now in `playbook_exempt`. A dispatch that keeps its `HowTo` node and loses the block is already caught by `howto_without_playbook`; this covers the one that loses both |
| a rule declaring both a background and a colour clears 4.5:1 with that background composited over the surfaces that rule reaches (`pill_label_contrast`) | Added 2026-12-07 (QA pass). `.tag-research` was `--lime-deep` on a .22-alpha lime pill and `.tag-essay` was `--green` on a .12-alpha green pill. Over the card art on a guide hero at 390px they painted 4.37:1 and 4.08:1, and at 1280 the same two rules clear the floor, so every desktop sweep reported them clean. `.tag-postmortem` was the same defect at 4.09:1 with no page currently placing it on art. A background with an alpha makes the label's contrast a property of the page rather than of the stylesheet, and the only pairing a stylesheet states outright is the one inside a single rule |
| llms-full.txt's dropped-link note distinguishes a citation carried in the segment's `Sources:` list from one the rendition has lost (`llms_full_link_stripped`, two notes) | Added 2026-12-07 (QA pass). The note had read 2 for days and said both were prose paraphrasing the anchor text. Neither was. Both were a backticked API identifier whose URL llms-full carries in its Sources list in the house `Name (URL)` rendition and whose anchor its prose carries verbatim minus the backticks, so the URL test missed it (it read only markdown-link URLs) and the anchor test missed it (it compared the backticks too). The 11-26 report found two real defects inside this same note; this is the same note still describing its contents wrongly |
| whether the tree these invariants certify is the tree a reader is served (`publish_state`, a note) | Added 2026-12-08 (QA pass). The checker was green on 125 rendered pages and 112 dispatches while `blog.dugong.live` served 120 sitemap URLs whose newest `lastmod` was 2026-12-04. **Four dispatches, one per day from 12-05 to 12-08, had been written, wired into every rendition, certified by every check in this table and never committed**, along with the 12-07 contrast fixes and two new invariants. `origin/main` equalled `HEAD`, so nothing was even waiting to be pushed. It is emitted as a note rather than a failure because whether to publish is the owner's call and a checker that goes red inside an unattended publishing run is the worse failure; promote it to `fail()` once the pipeline is known to tolerate a non-zero exit. All seven branches were planted and watched to fire, the negative case included |

| the site's own HTML names llms.txt and llms-full.txt (`llms_rendition_unadvertised`, `llms_rendition_untyped`, `llms_rendition_not_in_graph`, `llms_rendition_id_drift`, `llms_rendition_format`, `llms_rendition_undescribed`, `llms_rendition_not_a_node`, `llms_rendition_missing`) | Added 2026-12-08, and it is the largest GEO gap this file has recorded. All 112 dispatches advertise their own Markdown twin and have since the twins were written. The two **site-level** renditions the whole architecture rests on were named in **no page's markup at all**: not the homepage, which is the crawl entry point and carries the `WebSite` and `Blog` nodes, and not one dispatch. The only route from this site's HTML to either file was **one sentence on `404.html`**, the page the site asks crawlers not to index. Everywhere else they appear is a place nothing parses as a directive: four `#` comment lines in robots.txt, whose 40 user-agent groups otherwise allow every major answer-engine crawler by name and say the allowance is deliberate, and llms.txt's own header, which you must already have found the file to read. So the site invited the crawlers and published the address of the good stuff in a comment. Checked on `index.html` alone and deliberately: `rel="alternate"` on a dispatch would claim llms.txt is an alternate rendition of *that dispatch*, which is false, and on `index.html`, whose canonical url is the site root, it is exactly true. The `encoding` half sits on the canonical `WebSite` node for the 11-19 reason, that the 112 restatements of `#website` are deliberately partial and a site-level node's canonical definition lives on the page its own `url` names; a consumer that merges on `@id` reaches it from any dispatch. Each `MediaObject`'s `@id` is its `contentUrl`, the identity rule every citation has followed since 11-21, so no new address is published. The `.short-answer` defect of 10-31 with the halves swapped: there the markup shipped and nothing described it, here the rendition shipped, three passes improved it, and no page ever said it exists |
| a `color` or `background` declaration is read with its `!important` flag (`pill_label_contrast` coverage, `pill_label_colour_unreadable`) | Added 2026-12-08. An AST probe counted every `continue` in this file against the real tree. `pill_label_contrast` looks at **6,178** background-and-colour pairings and its note reported **4,658 "considered"**; the gap of 1,520 was skipped in silence, **992 because the `color` ended in `!important`**, which `_flat_rgb` returned `None` for, plus 280 gradient fills and 248 `background: none`. An `!important` declaration is the one that wins the cascade, so the check was blind to **exactly the rules most certain to apply**: `.btn-primary`, `.nav-cta`, `.btn-ghost` and `.cta-band .btn-primary`, on all 124 pages that carry a button. All 992 are clean, 15.85:1 to 18.91:1, so this is a blind spot and not a live defect, and it is worth the same as one: a restyle of the site's primary button was one flag away from being unmeasurable. `glyph()` (12-04) closed the class where a check matched one spelling of a character and `tag_open()` (12-07) one spelling of a tag; this is the third register, **a check that parses a CSS value must read the declaration, flag and all**. Fixed in `_flat_rgb` rather than in the check, so `text_token_contrast` and `control_border_contrast` stopped sharing the blind spot in the same edit. Evaluated pairings went 4,658 to **5,650** |
| `background: none` is a pairing, and a gradient is a pairing that is named rather than skipped | Added 2026-12-08, with the row above. `none` and `transparent` are not unreadable: they mean the label sits on whatever is behind the rule, which is the surface the check already iterates, so those **248** pairings are real and are now evaluated against the base. A `linear-gradient` cannot be flattened to one colour and those **280** are counted and named in the note instead of skipped, which is the 12-05 lesson and an expensive one: axe reported `color-contrast` **incomplete** on all 109 pages, reason "background color could not be determined due to a background gradient", every sweep walked past it, and 444 runs of 12px metadata sat between 4.27:1 and 4.50:1 behind that silence. An ink this parser cannot read now fails outright, with one carve-out found by testing rather than by reading: the cascade keywords. `.article-body pre code` is `background: none; color: inherit` on 113 pages and is correct, because the rule declares no new ink and the rule that sets the colour is the one with a pairing to check. The first version of the edit failed all 113 |
| a dispatch's Markdown alternate points at its own rendition (`markdown_alternate_wrong_href`, `markdown_alternate_coverage`) | Added 2026-12-08. `markdown_alternate_missing` has only ever asserted that the string `type="text/markdown"` appears **somewhere on the page**, so a dispatch carrying another dispatch's Markdown url would have passed it since the twins were written. All 112 hrefs are correct and **nothing had ever read one**. The check now reads the href and counts the dispatches it read, which is the 12-05 counting rule applied to a check that was green for the wrong reason |

| the publisher carries a legal name, and it is one a reader is shown (`organization_without_legalname`, `organization_legalname_not_visible`) | Added 2026-12-15. `#organization` named the publisher **"Dugong"** and carried no `legalName`, while **127 of this site's 128 rendered pages** print "(c) 2026 Dugong AI Inc." in their own footer and dugong.live's footer reads the same. So the one node an answer engine attributes a citation to held a brand name and no legal entity, with the string sitting in the visible page the whole time. Nothing new is published: the value is one the site already asserts 127 times. The second check ties the graph to the page, which is the house rule that a structured value is one the page already asserts, and is what stops a later run editing the graph's legal name to something no footer says. The canonical definition is identified by `knowsAbout`, which exactly one node carries: measured across all 128 pages there are **463 bare `@id` references, 126 partial restatements holding (logo, name, url), and one full definition** on index.html. The first version keyed on `logo` instead and read the *last* of the 127 nodes that carry one, which is a partial restatement, so it reported the defect it had just fixed |
| the `worksFor` edge is reciprocated (`worksfor_not_reciprocated`, `organization_employee_unresolved`) | Added 2026-12-15, with the row above. Both `Person` nodes have named `#organization` through `worksFor` since they were written, **116 restatements for `#priya-singh` and 3 for `#aanya-rao`**, and the Organization named neither back: no `employee`, no `founder`, no `member`. A consumer merging on `@id` could reach the publisher from any of 119 author references and could not get from the publisher to one author. Exactly the shape this file has recorded four times already, the article and its `HowTo` before 10-18, the guides and their dispatches before 11-04, the part nodes before 11-18 and the Blog before 12-14: **adjacency in a `@graph` asserts no relationship and the edge has to be written**. Written as bare `@id` references, the 12-14 precedent, because `#priya-singh` is defined in that same graph and `#aanya-rao` on its own page, so a restatement carrying `name` and `url` would only be another thing that can drift. The resolution half needs the 11-04 care: a dict holding nothing but an `@id` is a reference, not a definition, so the employee refs cannot vouch for themselves |
| every page's own page node names its publisher and says what the page is about (`pagenode_without_publisher`, `pagenode_publisher_unresolved`, `pagenode_without_description`, `pagenode_description_not_page_desc`) | Added 2026-12-16. Measured by dumping each page's own canonical page node rather than counting node instances, which is the 12-15 rule and is the only reason this was found: the first measurement keyed on `@type`, read the restatements, and reported `publisher` on 115 of 116, because `WebPage` is restated on every page that references one. Against each page's own node, the one whose `url` is the page's own canonical url: **all 9 `CollectionPage` and both `ProfilePage` nodes have carried `publisher` and `description` since they were written, and not one of the 116 dispatch `WebPage` nodes carried either.** The 11-16 pass gave the dispatches this node and set `url`, `name`, `inLanguage`, `isPartOf`, `primaryImageOfPage`, `mainEntity`, `breadcrumb` and both dates, and nothing has read it since against the convention its own siblings keep. A property 11 of 11 siblings carry is a convention, and a convention nothing reads is the drift this file exists to catch, which is the 11-19 `headline` rule in the node type that has the most siblings. This is the node `mainEntityOfPage` points at, so it is what a consumer resolving *what page is this* lands on, and on 116 of 127 it declared the page type and its dates and said nothing about who published it or what it is about. Neither value is new: `description` is the page's own `<meta name="description">` verbatim, which is what the 11 siblings carry and is already the page's `og:description` and `twitter:description`, and is deliberately **not** `BlogPosting.description`, which on a dispatch is the article's opening paragraph and a different string; `publisher` is a bare `@id` reference, the 12-14 and 12-15 precedent, because every one of these pages already defines `#organization` in the same graph through `BlogPosting.publisher` and a restatement is one more thing that can drift. The resolution half needs the 11-04 care: a dict holding nothing but `@type` and `@id` is a reference, not a definition |
| every md twin's lead summary is a string its own page asserts (`md_lead_unparseable`, `md_lead_not_on_page`) | Added 2026-12-16. Each md twin opens with its `# ` title and then a single `> ` blockquote, which is **its only one-line summary**, and nothing had ever read it. Measured across all 116 twins and all 116 llms-full.txt segments: the twin's lead is the page's **meta description on 86**, its **visible `article-dek` on 29** and **neither on 1**, while llms-full.txt opens **113 of 116** segments with the dek, 2 with the meta description and 1 with neither. So llms-full has a convention and the md twins do not, and **on 86 of 116 dispatches the two renditions the site tells an answer engine to read instead of the page carry different one-line summaries of the same article**. On those 86 the page's own visible subtitle, the sentence a human reader sees under the headline, is **absent from the twin entirely** - the dek is not elsewhere in the file. Two writers writing one block two ways, the 10-31 short-answer defect and the 11-22 llms.txt-paragraph defect, except that here each writer is self-consistent and they disagree with each other. Which string the lead should be is editorial and is in the 12-16 report; what is enforced is only what holds whatever that call is, that the lead is one of the two summaries the page really asserts, which is the 11-29 keywords precedent. The one that was neither was a **hybrid**, opening on the dek's clause and closing on the meta description's, so the sentence appeared nowhere on the page, in any rendition, in feed.xml or in llms-full.txt: that is the 10-18 class, a field stating something the visible page does not say, in the file the site points a model at. Settled to the md twins' own majority. The lead is identified as the first blockquote **before the metadata list**, because the READING callout later in the file is also a blockquote and a twin that had lost its lead would otherwise hand the check the callout and pass, which is the 12-07 unparseable lesson |
| the feed states the article's name, its author, its section and its address, and every one of those is the page's own (`feed_title_not_headline`, `feed_title_site_suffix`, `feed_guid_not_link`, `feed_guid_missing`, `feed_creator_not_author`, `feed_creator_missing`, `feed_category_not_section`) | Added 2026-12-17. Found by inventorying every feed and sitemap element against this file's own source, which is the 12-16 "dump the inventory, do not count the field you already know about" rule applied one level out from the graph. **`guid`, `dc:creator` and `category` appeared in `seo-check.py` zero times**, and the item `title` only as part of the channel title, so four of the seven fields a feed item carries were read by nothing. feed.xml is documented here (11-20) as the one rendition that is *written* rather than copied, which makes it the one that can drift on its own, and these were the four fields of it nobody was watching. What it cost: on `how-to-handle-return-to-sender-orders-on-shopify` the feed item's title was **the page's `<title>` minus the ` \| Dugong` suffix**, a 48-character form, while the `h1`, `og:title`, `twitter:title`, `WebPage.name`, `BlogPosting.headline` and the md twin's `# ` line all carried the full 84-character headline. That is the **10-25 defect exactly** - a list built from `<title>` rather than from the headline, the one `404.html` shipped - in the one rendition a reader subscribes to, and unlike everything else in the 12-17 tree **it was live**: fetched from `blog.dugong.live/feed.xml` during the pass, the published feed carried the truncated title. It survived because `<title>` and `headline` are the same string on the **55 dispatches whose headline fits under the 60-character cap**, so more than half the corpus agrees with either source and no sample would have shown it. The other three agree on all 117 today and are held so. `feed_title_site_suffix` is checked ahead of the headline comparison deliberately: it names the cause rather than the symptom when a writer has read `<title>` |
| the feed's `<language>`, which was the fifth rendition of the site's language and outside the ring the other four were pinned in (`feed_language_claim`, `feed_language_missing`) | Added 2026-12-17, with the row above. The 11-29 pass pinned `og:locale`, `<html lang>` and all 545 `inLanguage` values in the graph to each other, 119 + 202 + 545 instances all reading `en`. **feed.xml says `en-us` and was in none of those three sets.** It is read by its primary subtag only and that is the whole point: RSS `<language>` draws on its own value list, where `en-us` is a legitimate narrowing of `en` and is arguably the better value on a site whose house spelling is American (1,222 `fulfillment`, 755 `catalog`), so **which of the two it should carry is editorial and the check does not settle it**. What cannot be true is the feed naming a different language from the page, which is the 11-29 `keywords` precedent: enforce what holds whatever the editorial call is. The value is printed as a note every run so the `en-us`/`en` split stays visible in the checker's own output rather than only in a report |
| `og:type` against the page's own node, and `twitter:title` against `og:title` (`og_type_wrong`, `og_type_missing`, `twitter_title_not_og`) | Added 2026-12-17, from the same inventory one file over: a sweep of every head-level `<meta>` and `<link>` channel against this file's source found **five channels on 130 of 130 pages that `seo-check.py` named nowhere** - `og:type`, `og:site_name`, `twitter:card`, `theme-color` and `twitter:title`. `og:type` is the field that tells every social crawler and several answer engines what kind of thing the page is, and the site already states that in its own page node; `twitter:title` is the **fourth** rendition of the headline in the head, while `og:title`, the second, has been pinned since 10-16 and this one was not. Measured: all 130 `og:type` values are right (117 `article`, 11 `website`, 2 `profile`, each matching the page's own node) and `twitter:title` equals `og:title` on all 130, so these are a **convention worth holding rather than a defect worth reporting**, which is the 11-19 `headline` argument. `og:site_name`, `twitter:card` and `theme-color` are uniform across all 130 and are recorded in the 12-17 report rather than checked, because a single value repeated 130 times with no second source cannot disagree with anything. Both checks read the tag **tolerantly of attribute order** through one `_head_meta` helper, which is the 12-07 `tag_open` lesson: these tags are written self-closing as `<meta property="og:type" content="article" />`, the first plant patterns assumed `>` and matched zero, and a check that assumes one attribute order reads zero pages the day a writer swaps two attributes while its output stays byte-identical to a pass. The coverage note is the other half of that guard, counting what was read rather than inferring it from PASS |
| the ` \| Dugong` suffix has one name rather than three literals (`TITLE_SUFFIX`) | Added 2026-12-17, and it is housekeeping the rest of this file demands everywhere else. The suffix was written as a literal in two checks (the 10-25 in-page link-text check and one title comparison) and the 12-17 feed check would have been a third. Three copies of a string that defines a convention is the drift this file exists to catch, so it is now a module constant both existing call sites import, the `heading_slug` (11-02), `section_anchor_pairs` (11-19), `expertise_line` (11-20), `sources_line` (11-21) and `LLMS_SOURCE_NOTE` (11-22) rule applied to a string literal |

| the two counts llms.txt states about the corpus (`llms_entity_page_claim`, `llms_entity_page_claim_missing`, `llms_author_archive_claim`) | Added 2026-12-19, from the robots/md/llms half of the 12-17 channel inventory. llms.txt carries nine line labels and four were read. Two of the other five state a number the tree can contradict and **both were wrong**: the `Entity identifiers:` paragraph said `Shopify is <Q7501150> on all 104 pages that name it` against **129 of 132**, and the `## Authors` entry for Priya Singh said `Author archive with all 107` against a `priya-singh.html` that states **118** in seven visible places and in its own `ItemList.numberOfItems`. Her archive gains a card every publishing day and the Authors block was written once, the drift shape recorded for READ NEXT (10-21), the tag cloud (10-25), the hero masthead (10-31) and 404.html's list (11-02). The entity sentence sits **one line above** the `Source citations:` paragraph the 12-05 pass templated for exactly this reason and which is current today because of it, so the disease was cured in one paragraph and left in the one above. Both exact, because both are counts and the tree knows them, which is the 12-17 rule for the three claims already held here. A count is read where it appears and is **not required of every author**: aanya-rao.html's archive holds one dispatch and her entry names no number, an absence rather than a contradiction (11-17). The coverage note is what stops a later writer deleting a number to pass (12-05), and it was tested: with the count removed the note reads `1 Shopify page count and 0 author archive count` and nothing fails. **Neither claim was wrong on the live site**: the live llms.txt carries 104 and 107, the live sitemap serves 120 urls, 12 of the tree's 131 are not dispatches, so the live corpus is 108 dispatches and 107 of them Priya's, and the live claim is exactly right. Both were true at the 12-05 commit and were made false by the eleven dispatches published into an uncommitted tree since. **The publish gap is now generating faults rather than only withholding fixes** |
| no user-agent group blocks a path this site publishes (`robots_blocks_own_content`) | Added 2026-12-19, with the row above. Of robots.txt's four directives, `Disallow` and `Sitemap` were read, **`Allow` was named nowhere and `User-agent` only as the thing the report-prefix check splits on**. There is no defect: all 40 groups carry a byte-identical rule set ending in `Allow: /`. It is the 11-19 convention-worth-holding argument applied to the most consequential convention on the site. The whole GEO architecture rests on an answer engine fetching `llms.txt`, `llms-full.txt` and the 119 md twins; the 12-08 pass spent itself giving those renditions `rel=alternate` links and graph nodes so a crawler could find them, and three passes before it filled them with entities, section anchors and sources. **One `Disallow: /md/` in one group takes all of that from one engine, every other invariant here stays green, and the only symptom is citations that stop appearing in somebody else's product.** Read by **longest match with ties to Allow**, which is RFC 9309 and what Google and Bing implement, and which is also why the report-prefix check is right even though `Allow: /` is written after the disallows: `/_tools/` is eight characters against one. The 254 paths are taken from the tree, not typed into the check: the three site-level renditions, the sitemap, every md twin on disk and every distinct sitemap filename |

### Inventory the channel against the checker's own source

2026-12-17. The 12-16 pass found its two items by dumping the graph as a
type-by-property inventory instead of reading the one property it already knew
about. Pointed one level out from the graph, the same move answers a question
nobody had asked: **which of the fields this site publishes does this checker
name nowhere?**

It is four lines of code. List every `<meta>` name/property and `<link>` rel in
every rendered head, and every element name in `feed.xml` and `sitemap.xml`,
then test each key for membership in `seo-check.py`'s own text. The answer on
arrival:

```
head     og:type, og:site_name, twitter:card, twitter:title, theme-color
feed     guid, dc:creator, language, copyright, managingEditor, webMaster, generator
sitemap  loc, lastmod, changefreq, priority
```

Fourteen published channels, every one of them on every page or every item,
and the file that certifies this site mentioned none of them. Three turned out
to carry a convention worth holding, one carried a live defect, and the rest
are uniform values with no second source to disagree with - which is itself
worth knowing, because it is the difference between a field that is checked and
a field that *cannot* drift.

Two cautions, both paid for this morning:

- **Substring membership over-reports.** `article:section` tested present and
  really is read; `url` and `title` test present because they appear in a
  hundred unrelated places. The test finds the channels that are certainly
  unread, not the ones that are certainly read, so every hit needs confirming
  by grep before it becomes a finding.
- **A uniform value is not a checked value.** `og:site_name`, `twitter:card`
  and `theme-color` are identical on all 130 pages. Nothing can be enforced
  there except the constant itself, which is why they are in the 12-17 report
  and not in the table above. Enforcing a constant you cannot derive from
  anything is how a checker acquires a row that only ever fires when someone
  deliberately changes their mind.

The cheap generalisation for a later pass: **anything the site publishes that
this file does not name is unmeasured by construction**, and the list of such
things is one command away in whatever rendition you have not inventoried yet.
Still uninventoried as of today: `robots.txt` directives, the `md/` twins'
metadata keys, and `llms.txt`'s own line labels.

### A writer can fail to find its own target, the same way a check can

2026-12-16. Every lesson in this file about references and definitions has
been about a *check* counting a reference as a definition. This pass paid for
the other half: a **writer** that could not find its target for the same
reason.

`01-ground-webpage-node.py` locates each page's `#webpage` node by brace
matching outward from the node's `@id`, which carries the page's own filename
and so looked unarguably unique. It is not. The `@id` appears **twice** on
every dispatch: once on the node itself and once on `mainEntityOfPage`, which
references it. The span finder required exactly one match, found two, returned
`None` on all 116 pages, and the writer printed

    webpage nodes: 0 written, 0 already carried both, 0 refused

on a tree that needed 116 edits. That output is honest and it is also exactly
what a finished job looks like, so the only thing that caught it was not
believing a zero. Keyed on the `@type`/`@id` **pair** instead, it finds 116.

Two things worth carrying. **A writer's target selector deserves the same
scepticism as a check's**: the 11-04 rule that a dict holding nothing but an
`@id` is a reference and not a definition applies to anything that searches
the graph, not only to things that count it. And **a writer that reports
doing nothing has told you one of two things** - the work was already done, or
it could not find the work - and the two are indistinguishable in the output
unless the writer counts both, which is why this one prints "already carried
both" and "refused" as separate numbers.

### A bed that was never green proves nothing, and `head` has an exit code

2026-12-16. The scratch copy for this pass was built by tarring `*.html`,
`*.txt`, `*.xml` and `md/` out of the tree, which left **`og-image.png` and
`apple-touch-icon.png` behind**, so `og_image_meta_dims` and
`image_object_dims` had no file to measure and the bed was red on 128 pages
before anything was planted in it.

That should have been obvious at once and was not, because the control run was

    timeout 160 python3 _tools/seo-check.py --quiet 2>&1 | head -3; echo "EXIT=$?"

and **`$?` there is `head`'s exit code, not the checker's**. `head` succeeds
whatever it was fed, so the control printed `EXIT=0` over a failing checker
and the bed was recorded as faithful on the strength of a number that was
measuring nothing. It was found later only because the same mistake was not
repeated on a run whose output was read in full.

The 12-15 rule was to reproduce the real tree's header line before trusting a
bed. This is the other half of it: **reproduce its exit code too, and read the
exit code of the process you mean**. Use `${PIPESTATUS[0]}`, or redirect to a
file and grep the file. A bed is an instrument, and the 12-08 lesson that a
test harness is code with the defects code has applies to the copy the harness
runs on.

### A check that reads the raw file lets the graph vouch for itself

2026-12-15. `organization_legalname_not_visible` exists to assert that the
publisher's legal name is a string **a reader is shown** and not only one the
graph asserts. Its first version read `read(_n)`, the raw bytes. The JSON-LD
block it was checking is inside those bytes, so the property satisfied its own
visibility test and the check could not fail.

It was planted by stripping "Dugong AI Inc." from the footers of all 127 pages
while leaving the graph's `legalName` at the exact constant, and **nothing
fired**. Reading `visible_text()` instead, which drops `<script>` blocks before
stripping tags, the same plant fires while index.html's raw bytes still contain
the string, which is the proof that the check now reads the page rather than
the assertion.

This is the 11-04 `ListItem` lesson in a new place - a reference cannot be
counted as a definition - and the general form is worth stating: **a check that
compares a structured claim against a file containing that claim has verified
nothing.** Any check of the shape "the graph says X, so does the page" has to
read a rendition the graph is not part of.

### A regex escape does not survive being written by a generator

2026-12-15, and it is four lines because it cost a false failure on a clean
tree. The checker patch above is installed by a writer that holds the check as
a Python string and writes it into `seo-check.py`. The bound in the pattern was
typed as a word-boundary escape, and what reached the file was a **literal
backspace byte**, 0x08, in the pattern and in the comment beside it. The check
then matched nothing, so it fired on a correct tree, which reads exactly like a
real defect in the site rather than in the instrument.

`cat -A` is what found it: the byte renders as `^H` and is invisible in every
other reading of the file. Two habits follow. **Grep the installed file for
control bytes after any generated patch** - it is one command and it is now the
last step of the install. And where a generated pattern needs a bound, write it
as a lookaround over an explicit character class rather than as an escape:
`folded()` emits only `[a-z0-9 ]`, so `(?<![a-z0-9])` and `(?![a-z0-9])` are
exactly equivalent to the escape here, and **a pattern with no backslash in it
cannot be mangled on the way to disk.**

### `Organization.sameAs` cannot be grounded, and this is what was tried

2026-12-15, recorded so the eighteenth pass does not repeat the search. Twelve
reports have carried `Organization.sameAs` as the highest-value unfixed GEO
item after the backlog: it reads `["https://dugong.live"]`, which is the
node's own `url` and the one URL a `sameAs` adds nothing by asserting. Every
one of those reports said a pass could not invent an identifier. This pass had
web search and looked:

| candidate | what it is |
|---|---|
| `preqin.com/.../dugong-ai/783945` | **Guangzhou Dugong Intelligent Health Technology Development Co., Ltd**, medical software, Guangzhou, website dugongai.com. A different company |
| `vcbeathealth.com/entity/227364` | the same Chinese health company in a healthcare VC database |
| `clutch.co/profile/dugong-global-services`, `crunchbase.com/organization/dugong-global-services`, `dugongx.com` | unrelated businesses sharing the word |
| dugong.live itself | **no LinkedIn, X, GitHub, Crunchbase, YouTube, Instagram or Facebook link anywhere on the page.** The only outbound links are blog.dugong.live and app.dugong.live |

No Wikidata item, no company-directory entry and no social profile for this
Dugong exists to point at, and the company's own homepage publishes none. So
the item is not deferred for want of effort, it is **blocked on a fact about
the world**: the publisher has no external identity to assert. Asserting one of
the candidates above would be worse than the status quo, because `sameAs` to
the wrong entity merges this publisher with a medical-software company in
Guangzhou. What would unblock it is the company creating or naming a profile,
which is the owner's action and not a pass's. `legalName` is what this pass
could do instead, and it is the half of publisher identity that needed no
outside identifier.

### A writer that is not idempotent fails on its second run, not its first

2026-11-22: the publisher writer verified its own output by stripping the
property it adds and comparing what was left against the bytes that were
there, which is the guard that made it safe to run unattended. It stripped
that property from **its own output only**, so the first run was correct and
the second compared a publisher-less rebuild against an input that already
carried one and died on every page. The llms.txt paragraph failed the same way
from the other direction: two writers each held a copy, so the pass was
correct whichever ran last and wrong whichever ran first.

Both were found by running every writer **twice** on a scratch copy and
reading the second run's output, which took one command and is now the last
step before anything touches the live tree. The lesson for this file: a writer
that reports "nothing, already installed" has been tested; one that has only
ever been run once has not. Idempotence is a claim, and the second run is the
only thing that checks it.

| every dispatch's md rendition and llms-full.txt segment carries the page's `<pre id="playbook">` verbatim inside a closed fence (`playbook_rendition_mismatch`) | Added 2026-11-22 (QA pass), and it is the largest finding of that pass. The checker has read the visible `<pre>` since 10-18 to hold the `HowTo` steps to it and had **never read either rendition's copy of it**, and all three ways a rendition can lose the block were in the repository at once. One md file and one llms-full.txt segment **collapsed the steps onto a single line and put the closing ``` at the end of it**: a closing fence must be on its own line, so the fence never closed and **86 of that md file's 198 lines, 43%, rendered as one code block** - the remaining prose, the FAQ, Read next, the sources and the entity list. Two llms-full.txt segments carried **no fence markers at all**, so `# trigger` and `# steps` rendered as two H1 headings inside an article whose only H1 is its title, and in one of those the block was **also collapsed onto one line that ran into the paragraph after it**, so eight steps and *Step three is the one everyone skips* were one run-on paragraph. Their md twins were correct in both cases, which makes this the 11-20 feed.xml lesson a third time: a rendition that is built rather than copied drifts on its own. **A fence that does not close is invisible to every check that reads the text and obvious to every parser that renders it**, which is why no spelling, anchor, source or section check saw any of it |
| every `.art-coord` label holds at least one ordinary space (`art_coord_unbreakable`) | Added 2026-11-22 (QA pass). The lead card's data line is written with a non-breaking space between every word, so the string cannot wrap and the card clips it: on 11-21 the reader was shown `PRODUCTS 1,482 . IN NO COLLECTION` with the number cut off at 320px. That pass relaxed one space **in that one label**, and the run that shipped Nº 147 the next morning wrote the next label exactly the same way, so the defect was back within eighteen hours. **A one-off repair to a string a daily run rewrites is not a repair.** The invariant is that the label can break somewhere. The same pass gave the rule `right: 12px`, so the box is bounded by the card rather than by the string: measured at nine widths, plain and under the WCAG 1.4.12 text-spacing override, that is 0 clipped and a symmetric 12px gutter where before it was clipped at 320 plain and at 320, 360, 375 **and 1024** under the override |
| exactly one blank line before every `## ` heading in every md rendition and llms-full.txt segment (`rendition_heading_gap`) | Added 2026-11-22 (QA pass). `short_answer_tail`, added 10-31, guards the zero-blank-line direction, which is the one that changes what pandoc renders, and is blind to the other: **12 of 101 md files opened `## The short answer` on two blank lines where 89 used one, and 5 llms-full.txt segments did the same for `## Common questions` and `## Read next` where 96 used one.** CommonMark renders both identically, so nothing a reader sees moved, and it is still two scripts writing one block two ways, which is the 10-31 finding itself |

| no entity address is one the two APIs say is not the concept's (`entity_address_not_canonical`) | Added 2026-11-23, and it is the 11-22 citation sweep applied to the other half of the graph. The 11-17 pass made each entity's Wikidata URI its own `@id`, which makes that IRI the concept's identity here, and **three reports in a row recorded the claim as unverifiable** because `wikidata.org` is refused by the egress proxy in both shells and by `WebFetch` as well. It is reachable from the Claude desktop browser pane, so all 111 items and all 110 Wikipedia targets were asked the 11-22 question: *is this your address?* **Nine said no, one in twelve, against one in nine for the 253 cited urls the day before.** Four Wikipedia URLs were redirects. Two ids were not the item's own identifier: `Q2516951` (Pricing) is a redirect to `Q2108466`, which means the contradiction the 11-17 pass settled by majority, six pages to one, **was settled onto the redirect** while the minority `Q2334719` turned out to be *legal case*; and `Q1972241` (Subscription business model) is an **empty item** with no label, no description and no sitelink in any language, which the site's own Wikipedia URL settles without an outside judgement at `Q322948`. Two named a Wikimedia **disambiguation page**, `Return to sender` and `Breakage`, which the 11-17 pass already treats as not an entity, and `Breakage` is **linked from the running prose** of the gift-card dispatch, so a reader following it landed on the disambiguation page. The worst was wrong twice: `Shipping label` carried `Q7498793`, which is **"Shirley Manson discography"**, beside a Wikipedia URL for an article that **does not exist**; it is now `Q117208324`, "label attached to a package during transport", and joins `wikidata_only_entity`. Eleven addresses corrected and one dead URL dropped, across the HTML, the md renditions, llms-full.txt and the one prose href, by one writer with a table of `asserted -> what the API said`, the shape `00-canonical-citation-urls.py` established. Every replacement is an IRI an API returned, so nothing is invented. Offline this table is the whole of what can be enforced; finding the next one needs the browser pane again |
| every `knowsAbout` entry leads with a capital, and no expertise claim is written two ways (`knowsabout_entry_not_house_case`, `knowsabout_entry_two_spellings`) | Added 2026-11-23. The 11-20 pass grounded 13 of the 29 entries and left 16 as plain strings, and its own finding was that `inventory management` and `Inventory management` were two labels for one item with nothing saying so. **The text half kept exactly that drift and nothing has read it since**: `#organization` said `E-commerce operations` and `Returns and refunds` while `#priya-singh` said `e-commerce operations` and `returns and refunds`, both restated on `index.html` so the contradiction sat twice in one file, and her lowercase spellings reached **llms.txt's `Expertise:` line**, which is where a model reads what she knows. The entity loop of 11-17 cannot see any of it: it skips anything that is not a dict and then anything with no Wikidata URI, which is the 11-20 lesson again that a check reading the right file can still be blind to the defect in it. The house form is read off the corpus rather than chosen: all 13 grounded entries lead with a capital because they carry the site's canonical label, and 11 of the 15 bare ones do too. The four that did not are now `E-commerce operations`, `Returns and refunds`, `Payment fraud` and `No-code development`; no entry was added, removed, reworded or grounded. **The first version of the check shadowed this file's module-level `folded()` with a loop variable and raised `UnboundLocalError` 2,900 lines away**, in a check that had been passing for weeks, which is the 11-16 rule earning its place a second time: run the checker after installing, in the tree |
| a bound prefix that reaches the reader as a free word (`prefix_space`) | Added 2026-11-23 (QA pass). `hyphen_space`, added 11-20, reads `pre- emptively`, where the hyphen is there and a space follows it, and is blind to the other half of the same defect: **the hyphen absent altogether**, so the compound reaches the reader as two words and no check in this file can see it. Nine on eight dispatches that day, every one carried into the md twin and llms-full.txt with the page and three of them into the JSON-LD as well: `pre emptively` and `pre filled` on the chargeback dispatch, `non event` twice, `non zero`, `non personalized`, `mid payment`, `mid transit`, `mid route`. The prefixes the pattern names are the ones that are **never an English word standing in front of a lowercase word**, which is what makes it safe to run with no dictionary; `macro` and `micro` are deliberately absent because both are ordinary nouns and *a help-desk macro can send a tracking link* is correct, and `de` is absent for *de minimis*. Keyword lists are excluded in every rendition: a keywords field carries search phrases as a shopper types them, and `shopify multi location inventory report` is a query, not prose, which was four of the six hits on the first run and all four correct. **The one defect it found that nothing else could see was a rendition drift**: `how-to-stop-your-shopify-inventory-changing-by-itself` writes `pre-sale count` four times in the page and twice in its own md, and the third md instance and the llms-full.txt segment wrote `pre sale`. The page was right and the two renditions an answer engine is pointed at were not, which is the 11-20 feed.xml lesson once more |
| no card title names more than one dispatch (`card_title_two_targets`) | Added 2026-11-23 (QA pass). The site has enforced one name per **cited** document since 11-21 and enforced nothing at all on the names it gives **its own** dispatches. The card title *The reorder you always make too late* pointed at two different articles: 43 cards and the published tagline URL `/the-reorder-you-always-make-too-late.html` give it to `how-to-set-inventory-reorder-points`, and the transfers dispatch hung it on `how-to-stop-reordering-shopify-stock-you-already-have-on-order` in **all three** of its references, the prose link, the READING callout and the READ NEXT card, so a reader who knew the name landed on a different article. The card was self-contradicting as well: the wrong title sat above the other dispatch's dek. Settled by the stop-reordering dispatch's own callout, which calls the reorder-points piece by that name, and by the 82 tagline stubs, which are slugified taglines and so are the one published record of which name belongs to which document. Prose and callout now use *the reorder you already placed*, which two other pages already use for it, and the card uses the formal title its other 76 cards use. **Only the name-to-two-documents direction is enforced**, because it is wrong whichever document owns the name. The other direction is left to the report: 13 dispatches carry a second name in one to ten cards, and on four of them the tagline stub and the card grids disagree about which name is the name, which only a person can settle |
| a dispatch's page node names the document the way the document does (`page_node_name_not_headline`), and no page-node name carries the browser-tab suffix (`node_name_with_site_suffix`) | Added 2026-11-24. The 11-16 pass gave all 94 dispatches a `WebPage` node and set its `name` from the page's `<title>`, which is capped at 60 characters for the search result and on this site is written as a short keyword form. On 94 of 102 the two strings are equal, so the defect was invisible; on **8 the page node named the document something the article, the visible `<h1>`, the `og:title`, the Markdown rendition and the feed all disagreed with**, `Fix Shopify orders stuck in progress` against `How to catch the Shopify orders stuck in progress that never ship`. Two nodes on one page naming one document two ways is the 10-25 length-claim drift and the 11-17 `node_definition_conflict` drift in the one field a consumer reads first. The second check is the same cause in its other shape: `aanya-rao.html` carried its `ProfilePage` name as its `<title>` verbatim, **`Aanya Rao, workflow automation research \| Dugong`**, while `priya-singh.html` carried the same name without the suffix, and 10-25 settled that the suffix belongs to the browser tab and never to a name rendered inside the page. Nine names aligned, every replacement a string the same page already asserts in its own `headline` or `og:title`, so nothing new is published |
| every `ItemList` says what it collects (`itemlist_without_description`) | Added 2026-11-24. Nine of the twelve `ItemList` nodes carry a `description` and on all nine it is the page's own description verbatim, the same string as its `CollectionPage` description and its meta description, so the convention existed and **three lists sat outside it: the two author archives and the 529-question index**, which are the site's three largest. An `ItemList` is what an answer engine reads to decide what a collection is. Raised unchanged on the 11-16, 11-17, 11-20, 11-21, 11-22 and 11-23 reports, which is the argument for a check rather than a seventh mention: each description is now the string its own page already carried |
| every count the question index writes about itself agrees with its own list (`question_index_count_claim`) | Added 2026-11-24, and it is the largest finding of this pass. The 10-24 pass added *every count a page writes next to a list it owns agrees with that list* and read the mastheads and the `N DISPATCHES IN THIS GUIDE` headings. **It never read a dek or a sentence of body prose**, so on `shopify-automation-questions.html` the masthead read `529 QUESTIONS . 101 DISPATCHES` and was right, while the dek said **88 Dugong field dispatches**, 13 short, and the body said it *collects all 451 of them*, **78 questions short**, both since 10-24. The dek is not only visible prose: it is also that page's meta description, its `og:description`, its `twitter:description` and the `description` of both its `CollectionPage` and its `ItemList`, so one stale number was **the string a search result shows and the string an answer engine reads** for the one page on this site whose whole purpose is to index every question the archive answers. Both true values are read off the page's own list rather than chosen: the dispatch count from the distinct pages its `#faq-N` links reach, the question count from its own `ItemList`. The check is deliberately scoped to that page: `index.html`'s hero stat reads `148` over the label `dispatches published` against 102 dispatches, which is the issue number rather than a count of anything the site lists, and whether the number or the label is the thing to change is an editorial decision rather than a drift, so it is in the 11-24 report instead of being enforced either way |
| every rendition of a dispatch's headline agrees with the page's own (`headline_agreement`) | Added 2026-12-18, replacing the 2026-11-24 row, which read the convention backwards. That row said a `headline` is the `<h1>` with its `<em>` tail removed, on the strength of "97 headlines with no emphasis at all". Re-measured at `HEAD`: **108 of 108 dispatches carried an `<em>`, and 103 of them put the whole `<h1>`, tail included, into `headline`.** The rule had been read off the four exceptions. Under the real convention those four were defects, and the fifth page the row singled out was a sixth defect, not a special case. Seven surfaces are now held against the md twin's own `- Full headline on page:` field, which no rendition can contradict silently because it sits three lines under the heading it disagrees with: the rendered `<h1>`, the twin's first line, the `BlogPosting.headline`, the page node `name`, the feed item title, the index entries in llms.txt and llms-full.txt, and the llms-full.txt segment header. Anchor text inside prose and list entries written with a dispatch's essay title are not scored; those are editorial aliases and there are 60-odd of them |
| the seventh statement of a dispatch's own length (`howto_totaltime_claim`, `howto_totaltime_unparseable`, `howto_totaltime_missing`) | Added 2026-12-19 (QA pass). The 10-25 row above pins **six** renditions of a dispatch's length to each other. There is a seventh, `HowTo.totalTime`, on 117 of 119 dispatches, and `seo-check.py` named it **nowhere**: `totalTime` appeared in the file zero times. So it kept whatever it was written with, and the 10-25 pass that raised `timeRequired` on exactly the pages whose read time was wrong did not raise it. **12 dispatches disagreed**, and on **8 of them `totalTime` implied a words-per-minute outside the 150-320 band this file has enforced since that pass** - 324, 356, 323, 330, 326, 333, 333 and one at **22**. That last is `how-to-fix-shopify-shipping-rates-that-ignore-product-dimensions`, which said **`PT2H`** against its own article's `PT10M`: two hours of reading for 2,650 words, and the only `totalTime` on the site not written in minutes. Two of the twelve are the reverse drift, `totalTime` *ahead* of a read time that was later lowered. On all twelve the ticker spans, the byline, the md twin and `timeRequired` agree with each other and with the word count, so `totalTime` is the single outlier and the value written is one each page already asserts six times: **nothing new is published**. Semantically the two properties are different quantities - how long the procedure takes against how long the article takes to read - so they need not agree in principle; on this site the generator has written them equal on **105 of 117**, which makes equality the convention, and the convention is read off the 105 that keep it rather than the 12 that broke it, **the 12-18 lesson obeyed rather than recorded**. An unparseable or non-minute value fails rather than being skipped, the 12-05 and 12-07 rule: `PT2H` is precisely the shape a tolerant `continue` passes in silence while its output stays byte-identical to a clean run. Found by the 12-16 inventory rule pointed at the graph's **property names** rather than its node types, and it is the argument for that rule: nothing a reader, a rendered sweep, axe, `html-validate` or a link check can see was ever wrong |

### A ring of renditions is only as pinned as its least-known member

2026-12-19 (QA pass). This file has pinned a dispatch's length since 10-25 and
has described that invariant, in its own row, as holding **six** renditions.
It holds six. There were seven. `HowTo.totalTime` sat beside `timeRequired` in
the same `@graph`, on 117 pages, and the string `totalTime` appeared in
`seo-check.py` zero times, so the ring was named six because six was what the
pass that built it happened to find.

The cost is exact and measurable. The 10-25 pass corrected `timeRequired` on
the pages whose read time was out of band and wrote the new value into the six
renditions it knew about. `totalTime` kept the old one. Two of the twelve
pages found today are named *in the 10-25 row itself* - "2,584 words in 8 min
is 323 words per minute and 3,301 in 10 min is 330" - and both still carried
`PT8M` and `PT10M` today, **55 days** after the row describing their correction
was written. The row was true about the six and silent about the seventh, and
silence is what a later run reads as coverage.

So: **a check that pins N renditions of one fact should state how it knows N,
and a pass that adds one should count the renditions in the tree rather than
the ones in the previous row.** The way to count them is the 12-16 inventory
rule with the handle turned one notch: that rule has been pointed at node
types, at feed elements and at head channels, and pointing it at the graph's
**property names** - every `(type, property)` pair the site publishes, grepped
against this file's own source - took eleven seconds and returned five
properties this checker had never named. Four were benign (`logo`, `caption`,
`jobTitle` and `alternateName`, all covered generically by
`node_definition_conflict` or deliberate). The fifth was this.

Two harness notes, both the usual lesson that a harness is code:

- The inventory walker's list branch read `for x in n: walk(x); return` on one
  line, so it recursed into the **first element of every list and no other**.
  It reported 24 distinct properties; the tree publishes 53. A blind spot
  hunter with a blind spot, and it looked finished either way.
- The independent link checker reported 139 broken links on arrival. 138 were
  its own: it resolved only `.html` targets, so every link to `feed.xml`,
  `sitemap.xml`, `llms.txt` and `llms-full.txt` read as dead. The 139th was
  `404.html -> /#archive`, where it resolved a root-relative fragment against
  the *current* file instead of the root, so the site's own homepage anchor
  read as a self-link to an id 404.html does not carry. **Both are the same two
  bugs the 12-17 pass hit in the same checker**, which is the argument for
  keeping the link checker in `seo-check.py` and treating a QA pass's own
  re-implementation as the thing on trial.

### A green check has read something; count it before believing what

2026-12-08. Five reports in a row have found the same shape and it now has
four names: a glyph the check could not match (12-04), a tag it could not
parse (12-07), a page it skipped (12-05 and 12-07), and today a declaration
flag it could not read. Each was found by one person asking what a green check
had actually read, and each time the answer was in a number the check was
already printing or could have been.

`pill_label_contrast` printed `4658 pairings considered` for two days. The word
"considered" reads as coverage and was not: it counted the pairings its parser
could read, after three `None` guards it did not count. The total it looks at
is 6,178. **A count taken after the skips is not coverage, it is a subset, and
the two are indistinguishable in the output.** Where a check cannot evaluate
something, print that too, by cause, each cause on its own: one number
covering two causes is the "number in the prose that nobody recounts" in a
different place.

### A probe's output is evidence, not a finding

2026-12-08. `skip-probe.py` reported skip counts of 117, 113 and 123 at
`guide_card_count`, `index_date_vs_newest_member` and
`llms_author_expertise_mismatch`, and each one looked exactly like a check
walking past its own candidates, which is the 12-07 defect that was worth 222
internal links. All three are sound and read their full sets, 8 topic guides,
12 index pages and 2 authors. The arithmetic had been done against **124
rendered pages when there are 125**, and three healthy checks were a few
minutes from being written up as broken.

Before concluding anything from this probe, resolve the candidate total
against the tree rather than against memory of it.

### A test harness is code, so it has the defects code has

2026-12-08. Today's plant suite asserted `expect in output` with `expect` set
to the failure key. `pill_label_contrast` also appears in **this checker's own
coverage note**, so the planted low-contrast label was reported as caught
while the suite was running against yesterday's checker, which demonstrably
cannot see it. A false pass, one substring wide, in the one piece of evidence
the 11-16 lesson accepts.

The plant that proves a check works is itself a check, and it needs the same
scepticism: it now matches the FAIL category header, which appears nowhere
else. Two further cheap mistakes from the same hour, both worth avoiding
again. **A malformed plant tests nothing**: removing a JSON node's last
property left a trailing comma, the document stopped parsing, `jsonld_invalid`
fired first and the check under test was never reached, which looked identical
to a check that does not work. And **plant in a scratch copy, not the tree**:
nine plants at 32 seconds each overran the device shell's limit, the process
was killed between planting and restoring, and a planted defect was left
behind in `index.html`. In the tree that is a corrupted site; in a scratch copy
it cost nothing. Run the suite in batches, and plant in the tree only at the
end, with a backup of each victim file taken first.

### A legibility floor stops wherever its media query stops

2026-11-23 (QA pass). The 10-21 note above the micro-label block says the
floor "had been scoped to phones and left every tablet rendering the tags at
10.24px and the card dates at 11.2px", and then raised the bound from 560px
to 1024px, which left that sentence true one breakpoint up. Measured at 1280
on the 11-22 tree: **26,063 elements across 114 rendered pages painting below
12px**, 417 to 473 per page, and they are exactly the two sizes the 10-21 note
names, the tags at 10.24px and the card metadata at 11.2px. The ticker block
three rules above it had the same shape and the same history, raised from 560
to 1024 by the same pass, and was the whole of the 816 that survived the first
repair. Both now carry no upper bound: the micro-label block reads `@media
all` and the ticker block `@media (min-width: 561px)`, with the phone block
below 561px untouched. After: **0 elements below 12px at 320, 390, 768 and
1280**. The 390px rendering is byte-identical, ticker 38px and header 93px and
page height unchanged; at 1280 the ticker grows one pixel and a dispatch grows
52px, with no overflow and no clipped text at any of the four widths, plain or
under the WCAG 1.4.12 text-spacing override. **A legibility floor is not a
layout rule and has no width at which it stops applying**, so the lesson for a
later run is to read any repair phrased as "raised from X to Y" as a repair
that has only moved the boundary.

### What this pass left for a person

2026-11-23 (QA pass). Four things were found, measured and deliberately not
changed, because each needs an editorial decision rather than a rule:

**Thirteen dispatches carry a second name.** `card_title_two_targets` above
enforces only that no name points at two documents. On four of the thirteen
the published tagline stub matches the **minority** card title, so the two
published records disagree: `/the-sale-you-start-by-hand.html` against *The
sale you have to start by hand* on 36 cards, `/the-tracking-number-you-paste-by-hand.html`
against *paste in by hand* on 33,
`/the-preorder-that-holds-your-order-hostage.html` against *The pre-order that holds your whole order hostage*
on 34, and `/the-card-testing-attack-that-floods-your-store.html` against
*...that floods your store overnight* on 37. Changing the cards changes what a
reader sees; changing the stub changes a published URL. The other nine are
single cards giving a formal title where the grid uses a tagline, or the
reverse, mostly on `priya-singh.html`.

**`preorder` against `pre-order`.** 173 hyphenated against 17 closed, both in
running prose across many dispatches, so this is a house style question and
not a defect. `prefix_space` cannot see it: the closed form is one word.

**The byline separator reads at 3.03:1, and that is allowed.** The `·`
between byline items is `rgba(15,15,12,.45)` on `#f6f6f1`, against the 4.5:1 a
12 to 14px glyph would need, on 103 pages at every width and 383 instances at
768px and above where the article meta row adds its own. It is **not** a
violation: every one of those spans carries `aria-hidden="true"`, so it is the
"pure decoration" 1.4.3 exempts and axe agrees, reporting none of them. Noted
here because a contrast sweep written without reading the markup will report
383 failures on a clean site, which is the 11-22 hero-opacity lesson in a
different rule: **measure the thing, then check what the markup already says
about it.**

**134 paragraphs run past 140 words**, to a maximum of 304, and the longest
sentence is 129 words. Both read as deliberate register: the long sentences
are semicolon lists of the *the compiler fills in the rest: reading..., treating...*
shape. Mean sentence length across 11,674 sentences is 19.9 words and the
median is 17, which is unremarkable for the form.


### The browser pane reaches hosts neither shell nor WebFetch can

2026-11-23, and this is the fourth consecutive report to correct the
reachability picture, so it is worth stating as a table rather than a
sentence. Three tools, three different answers, for the same host:

| host | `curl` in either shell | `WebFetch` | Claude desktop browser pane |
|---|---|---|---|
| the 253 citation hosts | 403 on the CONNECT | reaches | reaches |
| `en.wikipedia.org` | 403 on the CONNECT | reaches | reaches |
| `wikidata.org` | 403 on the CONNECT | **refused** | **reaches** |

The 11-22 report had the first two rows right and concluded "it is the tool,
not the host, that decides". That is correct and it was one tool short. The
Wikidata half of the 11-17 grounding was recorded as unverifiable on 11-17,
11-20, 11-21 and 11-22, and it was verifiable on all four days by a route
nobody had tried.

Two practical notes for a later run. `WebFetch` refuses a long url outright,
`PROXY_REJECTED: url exceeds the maximum fetchable length`, which killed a
50-title MediaWiki batch and a 10-title one as well; the browser pane has no
such limit, so the API's own 50-value cap is the only thing to batch around,
and 111 items took three requests. And the pane returns `api.php` JSON as the
page text, so a read is a parse away from being usable.

**The lesson for this file: a host recorded as unreachable is a claim about
the tools that were tried, and it should name them.** One in twelve of the
site's entity groundings was wrong for five weeks behind a blocked host that
was not blocked.

### A publishing run shipped a dispatch into the middle of this pass

2026-11-23, 14:21 UTC, while this pass was applying. Dispatch Nº 148 arrived
with the usual tree-wide rewrite: the hero masthead, the ticker, the tag
cloud, the READ NEXT grids, the guide counts, `index.html`, `llms.txt`,
`llms-full.txt`, `sitemap.xml` and `feed.xml`. **This is the collision the
last three reports have each raised as a risk, happening.**

It was survivable, and only by luck of ordering: the entity writer had already
finished, the checker patch was already in the file, and the publishing run
does not touch entity groundings, so nothing was reverted. The 11-16
collision was not survivable and silently reverted a whole checker patch while
leaving the site writers' output in place, which is how this file came to
describe seven checks that did not exist.

What made it detectable here was a count, not a diff: the checker read 115
rendered pages and 102 dispatches where it had read 114 and 101 ninety minutes
earlier. **A pass should re-run the checker at the end and compare its header
line to the one it started with**, because a page count that moved mid-pass is
the cheapest possible signal that something else is writing. The lock file in
`_qa_tmp/` that three reports have now asked for would have prevented it
outright, and `_qa_tmp/` is gitignored, so a lock there costs nothing.

### render-diff.js must not wait on the network

2026-11-22: the tool opened every page over `file://` with no request routing,
so each page sat waiting on the `fonts.googleapis.com` stylesheet the site
links. The egress proxy now refuses that host, and a control run over the 196
pages did not finish inside two minutes, logging 71 refused connections. The
tool now routes both font hosts: with `RENDER_DIFF_FONT_CSS` naming a local
`@font-face` stylesheet the request is fulfilled from it and the diff is taken
on the real faces, and without it the request is aborted at once so the run is
deterministic on the fallback stack instead of waiting on a host it cannot
reach. Navigation carries a 15s timeout for the same reason. **Pass
`RENDER_DIFF_FONT_CSS` when a reflow that only happens on the real faces would
matter**; without it both sides render on the fallback stack, which is sound
for a diff and will not show such a reflow.

### The site has three animation families, not two

2026-11-22: the freeze recipe in the `render-diff.js` note above names
`.ticker-track` and `.reveal`. `index.html` carries a third:
`.view.active.home .hero > * { opacity: 0; animation: rise ... forwards }`.
A freeze that stops animation without naming that family's resting state
leaves all five hero elements **at opacity 0**, and a contrast sweep then
reports the masthead, the headline, the lede and both buttons as failures
with a ratio of exactly 1. Nine such findings were measured on 11-22 before
the cause was found. `render-diff.js` is unaffected, because it compares two
trees frozen the same way; any harness that measures one tree against a
standard has to name all three.

### Every harness that reads computed style needs the freeze, not just render-diff

2026-11-24 (QA pass). The three-family note above is written as advice to a
harness that "measures one tree against a standard". This is what it costs when
that advice is read as being about `render-diff.js` rather than about measuring
this site at all.

An axe-core 4.14.1 sweep with **no freeze** reported `color-contrast` on
**1,682 nodes across 44 pages**, all the same shape: `#64811e` on `#f6f6f1`,
4.12:1 against the 4.5:1 that 19.2px normal-weight text needs. The ratio is
arithmetically right and the colour is in no stylesheet on the site.
Compositing `--lime-deep` (`#4f7000`, the editorial link colour) over the sand
background at **alpha 0.874** produces it, solved the same from all three
channels (`246-167a=100`, `246-134a=129`, `241-241a=30`). axe was reading every
editorial link part-way through the `.reveal` transition and costing the ratio
of a colour that exists for a fraction of a second. **The same sweep with the
freeze injected through `addInitScript` reports 0 violations on all 116
pages.** So a contrast sweep on this site has now produced three different
false reports for three different reasons: 383 from not reading
`aria-hidden`(11-23), 9 from freezing the hero at opacity 0 (11-22), and 1,682
from not freezing at all. **Treat any contrast number on this site as wrong
until the harness that produced it names all three families.**

The same mistake has a second shape, found in the same pass. A WCAG 2.5.8
target-size sweep run *while* the 1.4.12 text-spacing override was applied
reported **515 targets under 24px**, every one the `Priya Singh` byline link at
95x23: forcing `line-height: 1.5` on an inline anchor costs its box a pixel. At
default styling the same sweep finds none, and default styling is where 2.5.8
is assessed. **Two accessibility overrides composed together measure a page no
user ever gets**, so apply one override per sweep and say which one in the
result.

### Snapshot only after the tree has held still

2026-11-24 (QA pass). The 11-23 note above says a publishing run landed in the
middle of that pass and cost it two aborted edits. It landed in the middle of
this one too, and cost the whole snapshot: today's SEO/GEO pass and the Nº 149
blog run wrote between 16:17 and 16:34 against a snapshot taken at 16:08, and
rendered pages went 115 to 116, dispatches 102 to 103. **Every measurement
taken before 16:17 was void** and all three rendered sweeps had to be run
again, about 25 minutes of rendering. The 11-23 pass kept its numbers only
because the run happened not to touch the pages it had measured.

The counts-in-every-edit rule protects the *tree*. It does nothing for
*measurements*, which is the other half, so: poll `md5sum index.html
sitemap.xml feed.xml llms.txt` and the `*.html` count until they hold still for
a couple of minutes, and snapshot after that. The daily run writes for about
fifteen minutes and is quiet either side, so the wait is usually zero.

### A writer whose replacement contains its search text appends twice

2026-11-24 (QA pass). The 11-22 idempotence lesson above says a writer that has
only ever been run once has not been tested. This pass produced a fresh
instance with a nameable shape. The fix writer guarded each edit with `new in h
and old not in h`, which is correct for an edit that *modifies* a rule and
**can never be true** for one that *appends a sibling* rule, because there the
old text is a prefix of the new one and survives the edit. The second run
appended `.hero-cta .btn { white-space: normal; }` a second time. An explicit
applied-marker per edit fixes it; three consecutive runs then report 16, 0, 0.
**Any edit that adds a rule next to an existing one needs a marker, not a
`new in h` test.**

### A fix that was measured and not shipped

2026-11-17: no rendered page carries an `@media print` block, which is a real
gap of the same shape as the `:focus-visible` and `prefers-reduced-motion`
gaps. A conservative block was written, shipped to all 109 pages, rendered,
and removed: dispatch Nº 142 printed to **14 A4 pages with no print CSS and 17
to 18 with it**, one of them holding nothing but an empty `.short-answer` box.
`break-inside: avoid` on a container taller than a page makes Chromium blank
the page and move the content, and unclamping `.card-dek` for print expands
every READ NEXT card. A correct version has to treat `.related` differently on
a dispatch, where it is navigation, and on a topic guide, where it is the
content. The lesson for this file: **render the output before believing a
stylesheet improves it.** A print rule cannot be reasoned about from source.

### A field with five renditions and no reader

2026-11-29. `length_claim_divergence` has held since 10-24 that a dispatch's
length agrees across all five places it is written: the two ticker spans, the
JSON-LD `wordCount` and `timeRequired`, the byline `MIN READ` span, and the md
twin's `- Word count:` and `N min read` lines. It is the strongest
rendition-parity check in the file and **nothing in it counts the words in the
article.** Five renditions of one number, mutually enforced, with no path from
any of them to the prose they describe. That is the 11-26 lesson in its purest
form: a check that compares summaries has verified summaries.

This pass went looking for the counting convention and found it. The claim is
the text of the page's `<article>` with `<pre>` and `<blockquote>` removed:
on `how-to-automatically-add-a-free-gift-with-purchase-on-shopify` that is
2,913 words against a stated 2,913, and it was found by removing every subset
of the article's removable blocks and seeing which subset landed. Applied to
all 105 dispatches that convention puts the median page **2 words** from its
claim, which is what says the convention is the right one.

**It is not, however, exact, and so no check shipped.** Two of 105 reproduce
to the word; 18 land within 5; the tail runs to 179 words on
`how-to-bulk-edit-product-prices-on-shopify` and -129 on
`how-to-automatically-clear-dead-stock-on-shopify`. The residue is tokenizer
difference, not drift: an inline `<em>` inside a word, an entity, a
non-breaking space. Whichever tool wrote these numbers counted slightly
differently from `str.split()`, and until that tool is identified **the tail
cannot be separated from the noise**, so a page 179 words out cannot be called
wrong and a band wide enough to pass all 105 would catch nothing. Per the rule
above, a check relaxed to pass is worth nothing, and this one would have been.

Two things for the next run. The convention is written down here so nobody
re-derives it. And the honest statement of the gap is the one worth carrying:
**five renditions agreeing is not one verified number, it is one number
written five times.** The next step is not a wider band, it is finding the
counter.

### A lock with no heartbeat now costs a pass, not just luck

2026-11-29. The 11-25 report asked for two things: the holder refreshes the
lock's mtime on a timer, and a lock is released by the pass that wrote it.
Neither is implemented. This pass opened the tree at 09:19 and found
`_qa_tmp/.seo-pass.lock` reading `pass=qa-2026-11-29 status=running` with a
start of 09:19:42 and an mtime of 09:20:04 that never moved again. The QA pass
wrote nothing to the tree for the whole of this pass.

Four reports have now recorded this collision and the first three were saved
by luck. This one was not saved by luck, it was paid for: with no heartbeat
there is nothing to measure, the standing rule is that a lock under an hour
old means a pass is running, and so this pass **built and tested its work on a
scratch copy and waited** rather than guess. That is the rule working as
written, and it is also the rule's bill arriving. The heartbeat is no longer a
tidiness item.

### A fix to every page is reverted by the next publishing run unless the checker holds it

2026-11-29 (second pass). `_qa_tmp/build-nNNN.py`, the throwaway builder each
publishing run writes, names a `TEMPLATE` page and uses it for **the tail after
the first JSON-LD block only**. The whole `<head>` is a literal inside the
builder, retyped each run. So the shape of a head is not inherited from the
tree by anything: a change applied to all 120 rendered pages is correct on all
120 and absent from tomorrow's dispatch, and the site splits silently in a way
no count notices.

This is the general case of the 11-16 collision, where a checker patch was
reverted while the site writers' output survived. The mechanism that makes a
head-level change stick on this site is **an invariant, not an edit**: the next
run's builder fails `seo-check.py` and has to match. Any later pass changing
something in the head should install the check in the same pass, or expect to
find its own work half-applied within a day.

### A check that requires a pattern will report the pattern as the defect

2026-11-29 (second pass). The non-blocking font triple ends in a `<noscript>`
fallback, which is by construction a stylesheet link with no `media="print"` —
exactly the shape `font_css_blocking` looks for. The first version of the check
scanned the whole page and **fired on all 120 pages it had just been written to
pass**, naming the fallback that makes the pattern correct.

The 11-25 rule is to suspect the check before the plant when a plant does not
fire, and the 11-29 one is that a check firing on something correct is fixed in
what it *reads* rather than how strictly it reads it. This is the narrow case
worth naming on its own: when a check requires a construct, the construct's own
parts are inside its search space, so the search space has to be cut before the
scan and not excused afterwards. The fix removes `<noscript>` regions from the
page before looking for a blocking link, and the blocking scan is therefore
about what a reader with JavaScript gets, which is what the check means.

A second plant in the same run paid for the other half of this. A plant that
emptied the meta keywords list by deleting its first phrase left the list
reading `", scheduled price change, ..."` and **nothing fired**, because the
check dropped empty entries before counting them. The plant was badly built and
the check had a real blind spot behind it: a stray or trailing comma is a
malformed list that every count in the check would have reported as fine. 0 of
the 333 keyword lists on the site carry one today, and `keywords_empty_entry`
now holds that.

### A claim can be true when it is written and false on a date nobody schedules

2026-12-04. The pass arrived with exactly one red invariant and nothing had
broken: `ticker_month` went red because the month turned. November held 16
dispatches, the homepage ticker said 16, and it had been false on every page
view since 00:00 on 2026-12-01.

That is a class and the checker held one member of it. A sweep for the rest
found two more, both on every page, both unread by any of the then 162
categories: the footer copyright year and the masthead's `VOL. NN · YYYY`
label. Neither is wrong today. Both are wrong at midnight on 2027-01-01, on
202 pages and in `feed.xml`, simultaneously, with no publishing run between
them and the reader.

The 11-25 lesson is that a field right everywhere it is checked is unread
rather than verified. This is the sharper version: **a field can be right
everywhere, read by nothing, and already scheduled to be wrong.** The test
that finds this class is not a comparison between renditions, because every
rendition agrees. It is a comparison against the calendar, which is the only
thing in the system that moves on its own.

Worth saying what this does not cover. These checks fire *after* the claim
goes false, which on 2027-01-01 means a red checker on 202 pages until one sed
runs. That is the `ticker_month` bargain and it is deliberate: the alternative
is a check that predicts the rot date, and a check that fires early is a check
that gets switched off.

### A plant that does not fire has two explanations and the boring one is likelier

2026-12-04. Four of eleven plants in this pass failed to fire and **three of
them were the plant's fault, not the check's**. One `sed` targeted `◆ VOL. 04`
when the span reads `◆ FIELD NOTES VOL. 04`. One targeted a `©` on `404.html`,
which carries no footer at all. One targeted `&copy;` on a page that spells it
`©`. Each was a no-op that reported PASS, and PASS after a plant reads exactly
like a check with a hole in it.

The 11-25 rule says to suspect the check before the plant. That rule was
written for a plant that fired nothing while the defect was real, and it still
holds there. The cheaper first move is to **assert the plant landed**: print
the planted string back out of the file before running the checker. Two of the
three no-ops here were visible in one `grep`.

And the third was worth the detour. Chasing the `&copy;` no-op is what found
that the copyright notice has two spellings on this site, 46 literal against
73 as the entity, and that the check written minutes earlier read only the
first group. It would have gone red on 46 pages on 2027-01-01 and stayed
silent on the other 73, and that is **worse than not having the check, because a category
that fires looks like a category that is reading everything.** A badly built
plant is cheap to fix and sometimes pays for itself on the way.

### A check that matches a glyph reads a fraction of the pages

`glyph(ch)` near the top of the file builds a pattern matching every spelling
one character can have in this tree: the literal, the named entity from
`html.entities.codepoint2name`, and both numeric forms in both hex cases. Use
it for any glyph, including ones the site currently writes only one way.

This site writes the same character as a literal and as an HTML entity with no
rule about which. Eight glyphs are split today:

```
glyph        literal pages   entity pages
.  U+00B7         121            122
<> U+25C6          36            121
-> U+2192          23            121
(c) U+00A9         46             75
<- U+2190          34             86
o  U+00BA          36             75
*  U+2726          35             74
^  U+2191           1              8
```

The 12-04 pass found the `(c)` split when a badly built plant fired on one
spelling and not the other. The 12-05 sweep found the class has eight members
and that the costly one was the diamond, not the copyright sign: the READING
callout parity check, which guards the rendition answer engines are pointed
at, was reading 75 of 109 dispatches. **The fraction a glyph check misses is
invisible, because the pages it does read pass.**

A glyph hole does not always silence a check. Rewriting one guide's heading to
the literal diamond and making its count wrong made the *question index*
complain about an aggregate, two files away, while the guide that was actually
wrong said nothing. A check with a glyph hole can misattribute as easily as it
can go quiet.

### The output of a check that skipped a page is identical to one that passed

Anywhere this checker writes a bare `continue` after a failed match, a page
that could not be parsed and a page that was approved produce the same output:
nothing. There are 38 such sites. They were instrumented and counted on
2026-12-05; most skip a legitimate population (114 of 122 pages have no guide
heading because only eight are guides), three skipped exactly one dispatch
each and are now named exemptions, and the rest are counted in the 12-05
report and not yet audited.

Two habits follow. **A skip that is intended belongs in `EXCEPTIONS` with a
reason, not in a silent `continue`** - otherwise the first *other* page to
fall out of the check is silent too. And **when a check guards something that
matters, make an unparseable target a failure**, which is the rule the ticker
check has carried since 2026-10-25 and the callout check did not inherit until
12-05: a check that reports nothing because it found nothing to read is the
same as no check at all.

### Count what a check read; do not infer it from PASS

A widened check that now reads every page and a check that still reads nothing
print the same line. One counter and one run tells them apart. On 2026-12-05
the callout check was instrumented to report `109 considered, 109 parsed`
before the widening was believed; the number before was 75. This is the same
habit as asserting a plant landed, one level up: assert the *coverage*, not
only the firing.

### Deliberate exceptions

`EXCEPTIONS` near the top of the file holds the handful of cases where a
check is intentionally not applied, each with the reason in a comment:
`index.html` and `404.html` keep hand-written og:/twitter: copy, the lead
essay's `lastmod` and `dateModified` legitimately differ, `404.html` is
noindex and unlinked by design, and `wikidata_only_entity` lists entities
whose concept has a Wikidata item but no English Wikipedia article. That last
one is a tightening rather than a loosening: an entity on that list must
carry Wikidata and must **not** carry a Wikipedia URL, because the only
candidate pages are disambiguation pages or near-miss concepts. Add to it only
with a reason, and only after checking both APIs in both directions.

### If a check fires on something that is actually correct

Do not loosen the check. Either fix the page or add the page to the matching
`EXCEPTIONS` entry with a comment saying why it is intended. A checker that
has been relaxed to pass is worth nothing.

### Adjacency is not an edge, one level up as well

2026-12-14. The 12-08 and 12-09 reports both carried "the #website node is
absent from 12 of the 126 rendered pages" as the largest structural gap in the
graph. Both counts were right and both descriptions were wrong, and reading
the graph rather than the count is what settled it.

The 11 indexable pages among those 12 were not missing a membership edge. They
carried `isPartOf` to an inline **Blog** (`#blog`) where a dispatch carries it
to an inline **WebSite** (`#website`). The real defect was one level up and
site-wide: **all 125 rendered pages that carry a graph write a `#blog` node,
and not one of them said the Blog was part of the site.** Not the 113
dispatches, which name `#website` from their `WebPage` node and leave `#blog`
dangling. And not `index.html`, where `#blog` and `#website` are defined side
by side in a single graph with no stated relationship between them.

So a crawler reading one topic guide in isolation saw no `WebSite` at all, and
a crawler reading the home page saw a WebSite and a Blog with the same name and
the same url and no edge. This file has enforced exactly this lesson for
`hasPart` on articles since 10-18 - adjacency in a `@graph` array asserts no
relationship, the edge has to be written - and had never applied it to the two
nodes at the top of its own graph.

Fixed on all 126 by nesting an inline `WebSite` inside the `Blog` stub, spelled
as the dispatches already spell it, and on `index.html` by a bare `@id`
reference because `#website` is in the same graph. Held by `website_node_absent`
and `blog_not_in_website`. `404.html` carries no JSON-LD and is named in
`website_edge_exempt`.

**The count was the wrong unit again.** 12-09 closed on "the unit to audit is
not the skip, it is the read"; this one says the unit is not the page count,
it is the edge. Twelve pages looked like twelve pages to fix and were in fact
one edge missing from every page on the site.

### Two writers in one tree, and the lock did not prevent it

2026-12-14, and this is the collision the last four reports said had been
avoided four times in a row. This pass took the lock at 12:37 against a
`qa-2026-12-09` lock whose heartbeat had not moved for five days. **Today's
publishing run then wrote the tree from roughly 12:38 to 12:53, straight
through this pass, and never looked at the lock.** It published dispatch
`how-to-stop-gift-card-fraud-on-shopify.html`, rewrote `index.html`, extended
READ NEXT grids, regenerated `404.html`, and bumped `CITATION_SWEEP_DATE` and
`CITATION_SWEEP_URLS` in `seo-check.py` itself.

The lock protocol of 11-25, 11-29, 12-08 and 12-09 is a protocol **between
SEO and QA passes**. The publishing run is the one writer that has never
participated in it, and it is also the only writer that touches every file.
Four quiet mornings read as the protocol working; they were four mornings when
the publishing run happened to finish first. Today it did not.

What that cost, and every item is a misreading this pass made before it found
the cause:

- The arrival run of `seo-check.py` failed `curly_apostrophe` on `404.html`,
  and the file was clean by the time it was opened. The publishing run had
  regenerated `404.html` in between. The failure was real when measured and
  gone when read, which looks exactly like an instrument fault.
- A `cp` of `seo-check.py` taken as a pre-patch baseline captured the file one
  minute before the publishing run bumped the sweep constants, so the baseline
  differed from the live checker by two lines nobody in this pass wrote, and
  the first plant run reported two unexplained failures against it.
- Recorded md5s of `index.html` and one dispatch stopped matching mid-pass.

**The lesson is not "re-read the file".** It is that a checksum, a baseline
copy and a planted-then-restored page are all instruments that assume one
writer, and all three silently produce findings rather than errors when that
assumption breaks. Before concluding anything about an instrument, check
whether the publishing run was in the tree: `ls -t *.html | head` and
`blog-run-<today>.md` answer it in one command.

The protocol item this earns: **the publishing run should take the same
lock**, and until it does, a pass should record the newest `*.html` mtime at
arrival and compare it at exit, so a second writer is detected rather than
inferred from three confusing symptoms.

### Plant on a copy, not in the tree

2026-12-14. The plant harness reverts in a `finally` with the revert asserted,
which is sound right up until the process does not reach the `finally`. Two
instances of exactly that, five days apart:

- The 12-09 QA pass was killed during plant 0 of
  `03-plant-curly-apostrophe.py` and left `Latest&rsquo; dispatches` live in
  `404.html`. It sat in the tree for **five days**, through four scheduled
  runs, and was only removed by chance when today's publishing run regenerated
  the page. Its own docstring warned that "a run killed mid-plant leaves the
  plant live", having already paid for it once that morning on
  `llms-full.txt`.
- This pass then did the same thing. Two plants were batched into one shell
  call, the call hit the 120-second limit during plant 1, and a dispatch was
  left with its site edge stripped. It was caught because the edge audit was
  re-run afterwards, not because the harness reported anything.

A `finally` cannot protect a tree from `SIGKILL`, and the device shell's time
limit makes `SIGKILL` routine rather than exotic. **Plants belong on a copy
outside the mounted folder**, which is what the 12-09 QA pass did for its
measurements (`measures on a container copy`) and what this pass should have
done from the start. `$HOME/plantbed` costs 24 MB and one `cp`; the checker
runs there unchanged apart from `publish_state`, which correctly reports that
a copy is not a git work tree. Verified: all four plants and the negative case
behave identically on the copy and on the tree.

The other half of the discipline is to **re-audit the invariant after
planting, not just assert the restore.** The restore assertion passed on every
plant that completed; the one that mattered never ran.

## skip-probe.py

```
python3 _tools/skip-probe.py              # every site that fired, busiest first
python3 _tools/skip-probe.py --top 20     # the twenty busiest
python3 _tools/skip-probe.py --cold       # the sites that never fired
```

Added 2026-12-08. It rewrites `seo-check.py`'s AST in memory to bump a counter
immediately before every `continue`, runs it against the tree, and prints how
many times each skip site actually fired with its nearest enclosing clause. It
writes nothing and changes nothing on disk.

It exists because the 12-07 report closed by observing that the two checks
repaired that day print their coverage and **nothing else in the file does**,
and that is still true: there are now 173 `continue` statements here and they
cannot each be instrumented by hand. They can all be counted in one command.
The output of a check that skipped a page is byte-identical to the output of
one that approved it, so a silent skip cannot be found by reading the report.
It has to be measured.

A `settrace` tracer was the obvious instrument and is roughly ten times too
slow for the device shell's limit, where a plain run already takes 30 seconds.
The AST rewrite costs nothing measurable. One trap, recorded in the file: the
counter must be called by a name the checker does not bind anywhere, because
an earlier version called it `_skip`, which `main()` already binds at the
`.skip-link` check, so Python read it as a local and the probe died on the
first page.

Two shapes in its output are worth opening. A count that **equals the
candidate set** means the loop skipped everything it looked at, which is the
`readnext_section_unparseable` defect of 12-07 that read 0 of 111 dispatches
for nineteen days and passed. And a `continue` that fires because **a pattern
did not match**, rather than because a documented exemption applied, which is
where the last four findings in this file came from. Read the caution above
before trusting a count: the candidate total has to come from the tree.

As of 2026-12-08 it reports **81 of 173 sites firing and 92 never firing**.
Those 92 were read on 2026-12-09 and none of them is a dead check; see
`reach-probe.py` below, which is the instrument that settled it. A cold
`continue` turned out to be the wrong unit to audit.

## reach-probe.py

The other half of `skip-probe.py`. Run it when you want to know whether a
check can fire at all:

```
python3 _tools/reach-probe.py            # only the sites that cannot fire
python3 _tools/reach-probe.py --all      # every fail() site with its chain
python3 _tools/reach-probe.py --keys     # one line per check key
python3 _tools/reach-probe.py --clean    # read its inputs, never matched
python3 _tools/reach-probe.py --blocks   # loop/function bodies never entered
```

Added 2026-12-09. `fail(key, detail)` is the only way this checker reports
anything, so every `fail()` call site is a check. This instruments every loop
**and function** body, then prints, for each `fail()` site, the iteration count
of every block enclosing it, outermost first. It writes nothing.

As of 2026-12-09: **319 fail() sites, 0 unreachable.** Every check in this file
reads at least one input. That is the question the 12-08 report left open and
it now has an answer.

### Audit the chain, not the innermost count

The output that matters is the whole chain, and the first version of this probe
printed only the innermost count and produced **two false findings in one
afternoon** before that was fixed.

```
for name in rendered:                        # 126 - the candidate set
    for bad in re.findall(BAD, read(name)):  #   0 - nothing matched
        fail("site_name_in_link_text", ...)
```

An innermost 0 there means the check read 126 pages and found no defect, which
is a check doing its job. The dead shape is the **outermost** count at 0:
nothing was ever read. Three healthy checks were written up as dead on the
first reading, which is the 12-08 caution recurring in a new instrument the
same week it was written: a probe's output is evidence, not a finding.

### A check written as a helper is driven from its call site

The second false finding, and the subtler one. `rendition_heading_gap` lives
inside the nested helper `heading_gap`, and the loop that drives it is the
`for md_path in glob(...)` **outside the `def`**, at the call site. No walk of
AST ancestors will ever find it, so the probe reported a check that reads all
227 renditions as unreachable.

The fix is to count **function entries** as blocks alongside loop iterations: a
`fail()` inside a helper is driven by however many times that helper was
entered, which measures the call-site loop without having to find it. This file
has fourteen such helpers. Any probe of `seo-check.py` that stops at a `def`
will mis-read every check written as one.

It is also what makes `--blocks` worth reading: a **function** that is never
entered is the purest form of the 11-16 failure, a check written, checked in,
and never wired to a caller. On 2026-12-09 there are four, and all four are
sound: `fail` and `date_days` because the run passed and nothing needed the
three-day exemption, and `entity_diff`, `source_diff` and `anchor_diff` because
they are detail formatters called only as the second argument of a `fail()`.

### A generator read twice is a check that reads nothing

2026-12-09, and this is what the probe was built to find.

`_graph = nodes(docs[name])` bound a **generator**. The next statement,
`_post = [n for n in _graph ...]`, drained it. Two later reads in the same loop
body therefore iterated an exhausted iterator and silently saw nothing:

| line | what it was supposed to do | what it read |
|---|---|---|
| 5446 | resolve an author given by bare `@id` | nothing, on every page |
| 5476 | compare `og:locale` against every `inLanguage` in the graph | nothing, on every page |

125 of 126 rendered pages carry `inLanguage` on a top-level graph node, and the
check that exists to compare it against `og:locale` had **never once read
one**, nor had the `len(_in) > 1` branch that catches a page stating two
languages. Both were green because both were blind.

The fix is `list(nodes(...))`, and `genscan`-style detection is cheap: the AST
knows which functions contain a `yield`, so a variable bound to a bare call of
one and then read more than once in the same scope is mechanically findable.
**One such site existed in 5,750 lines**, which is the argument for having
looked rather than against it.

The generalisation, in the register the last five findings share: a glyph the
check could not match (12-04), a tag it could not parse (12-07), a declaration
flag it could not read (12-08), and now **an iterator it had already consumed**.
Each was a green check that had read less than its note claimed. The unit to
audit is not the skip, it is the read.

## wikidata-entities-2026-11-23.txt

Every entity the site is `about`, `mentions` or `knowsAbout`, asked of the
Wikipedia and Wikidata APIs on 2026-11-23 through the Claude desktop browser
pane, beside the address each concept gives for itself. 111 Wikidata items,
1,173 references, 110 Wikipedia targets, 9 entities carrying an address that is
not the concept's. It sits here rather than in `_qa_tmp/` for the same reason
`canonical-citations-2026-11-22.txt` does: `.gitignore` excludes that
directory, and the evidence for a correction belongs in the commit that makes
it.

## canonical-citations-2026-11-22.txt

Every url in `BlogPosting.citation`, fetched 2026-11-22, beside the address the document
gives for itself in its own `rel=canonical`, and its h1. 253 urls, all HTTP 200, 27
non-canonical. It sits here rather than in `_qa_tmp/` because `.gitignore` excludes
`_qa_tmp/` and this is evidence a later run has to be able to read: the enforcement lives
in `NON_CANONICAL_CITATION` inside `seo-check.py`, and this is what that table was built
from. Nothing in it is private - every url in it is already published on the site.

## knowsabout-grounding-2026-12-04.txt

The verified Wikidata candidates for the 12 bare-string `knowsAbout` entries
on the two author nodes and the `Organization` node, which ten reports have
raised as open item 5 and left for a person.

Two things in it change the shape of that item. The lookups are done, through
the **browser pane**, which reaches hosts neither shell nor WebFetch can; every
candidate marked VERIFIED was read from wikidata.org's own `wbgetentities`
response, label, description and `enwiki` sitelink together, not from a search
result title. And the policy question those reports kept asking, may a concept
introduce an IRI the site does not otherwise use, turns out to govern **two
of the twelve**. Nine of them have a close concept the site already identifies
on other pages (`E-commerce` Q484847, `Product return` Q166778, `Order
processing` Q7100700, `Wholesale` Q220695, and so on), and nobody had compared
the bare list against the 112 concepts already in the graph.

Still a person's call, and the file says why: five of the twelve are compounds
that honestly ground as two entities rather than one, four narrow or widen what
the author node means, and one has nothing worth pointing at.

## spell-sweep.py

Reads every md rendition against a dictionary and reports only the words that
are new since the last sweep. Needs `pyspellchecker`, which the device shell
does not have, so it runs in the cloud container beside the rendered
harnesses.

```
pip install --break-system-packages pyspellchecker
python3 -I _tools/spell-sweep.py md _tools/spell-accepted-2026-12-14.txt
```

Added 2026-12-14 (QA pass), because `house_spelling` had been the only
spelling instrument here and it is a BrE-to-AmE table, not a dictionary. It
can only catch a word somebody has already typed once and been caught at. The
first dictionary pass over this corpus read 333,975 word tokens across 114
renditions and returned 391 unknown words, of which **two were defects and 389
were the vocabulary this site is written in**:

- `interpretted` for "interpreted", inside a paraphrase of Shopify's
  carrier-timeout documentation, and `jewellery` in the site's own narration
  against the AmE enforced everywhere else. Both on
  `how-to-catch-shopify-checkouts-with-no-shipping-rates-available`, the
  2026-12-09 dispatch, and both in three renditions each: the page, the md
  twin and `llms-full.txt`. That is the 2026-11-04 shape again, one typed
  word and three published ones.
- Both are now in `HOUSE_SPELLING`, so a regression of those two is caught on
  the device with no dictionary. That is the division of labour worth keeping:
  **the dictionary finds the class, the table holds the ground.**

The accepted list is not an ignore list to grow by reflex. Each of the 389
was read once and put in one of five classes, and a word that is in none of
them is a defect: trade vocabulary (`metafield`, `chargeback`, `stockout`),
Shopify API identifiers, proper nouns the tokenizer splits at a digit or a
space (`Cin7` becomes `cin`, `Des Moines` becomes `des` and `moines`),
deliberate examples of a customer's own typo inside a quotation (`Jhonn`,
`hotnail.com`, `asdfgh`, `gmial`, and a merchant's own *"I dont understand
why"*), and ordinary English the dictionary itself does not carry (`metadata`,
`deduplication`).

**It reads the metadata header lines on purpose.** `- Sources:`,
`- Entities:` and `- Publisher:` are published in the md twins and in
`llms-full.txt`, a reader sees them, and six of the 389 come from nowhere
else. A sweep that strips the headers is reading less of the site than ships.

## render-diff.js

Proves a change moved nothing a reader can see. Renders each page from two
directories in headless Chromium at 1280 and 390 CSS pixels and compares four
channels: the rendered DOM with the `ld+json` blocks stripped, the geometry and
paint of every element, the visible text, and the full-page screenshot.

```
node _tools/render-diff.js <dir-A> <dir-B> [page.html ...]
node _tools/render-diff.js <dir-A> <dir-B> --control   # A against itself
```

Needs Chromium and Playwright, which are in the cloud container and not in the
desktop shell, so stage both trees and run it there.

Added 2026-11-17 because the recipe the 11-16 report left behind did not work.
That report's lesson was "freeze animation before diffing this site, or the
masthead marquee reports a false positive on every page", and it is half the
story. **This site has two animation families**: the marquee (`.ticker-track`)
and the `.reveal` entrance transition that every article paragraph and heading
carries. And a freeze injected after `load` does not help with either, because
it stops the animation at whatever phase it had reached and that phase is not
reproducible. Measured on 2026-11-17, with the post-load freeze the 11-16
report describes: rendering **one file twice** reported 4 of 8 page-widths
different and 116 of 1185 elements off by a single pixel, with identical DOM
and identical visible text. The freeze here is injected with `addInitScript`,
before the first paint, and names the resting state of both families.

**Always run `--control` first.** On this site a harness that cannot report one
tree identical to itself cannot report two trees identical to each other, and
the failure looks exactly like a real regression.

### A lock is a claim, not a heartbeat

2026-11-25 (QA pass), and this is the sixth report to raise the collision and
the first one where the lock those reports asked for existed and did not help.

`_qa_tmp/.seo-pass.lock` read `pid=7 start=2026-11-25T10:37:46
pass=seo-2026-11-25` when the QA pass opened the tree at 10:46. The pass
polled the tree for 75 seconds, saw nothing move, judged an eleven-minute-old
lock stale, and took it over. **That pass was running and had nine minutes
left.** It wrote `seo-check.py`, `feed.xml`, `priya-singh.html` and the lead
essay between 10:54 and 10:55, and released the lock at 10:59 by overwriting
the line the QA pass had written into it.

It cost nothing because the two passes touched disjoint files, which is the
same luck the 11-23 report recorded. Three reports in a row have now been
saved by luck.

The fault is in the protocol, not the judgement. **A pass that writes for
fifteen minutes is quiet for most of it**, because it spends that time
reading and deciding, so no sample of file writes short enough to be worth
taking can distinguish a working pass from a dead one. Two rules:

- **The holder refreshes the lock's mtime on a timer**, and a taker reads the
  **mtime** rather than the start time. Without a heartbeat there is nothing
  to measure and the only safe reading of a lock under an hour old is that a
  pass is running.
- **A lock is released by the pass that wrote it.** The `released=` line that
  closed this one named `seo-2026-11-25` and overwrote a lock belonging to
  `qa-2026-11-25`, which means the releasing pass never read what it was
  releasing. Compare the `pass=` field before writing, and leave a lock you
  do not own alone.

Until the holder refreshes, waiting is correct and taking over is a guess.

### A check that reads the index and not the contents

2026-11-25 (QA pass). `llms_full_section_anchors_mismatch` has passed every
day since 11-19 while 83 of 103 llms-full.txt segments headed their FAQ a
name their own header line did not use. The check reads the segment's
`Section anchors:` header and compares it against pairs derived from the md
twin. Both sides of that comparison are correct. **Neither side is the
segment's body**, which is the thing the header describes and the thing an
answer engine reads.

This is the `.short-answer` lesson of 10-31 in a different register. There the
markup shipped and the stylesheet rule did not; here the index shipped and
nothing read what it indexed. The generalisation worth keeping: when a check
compares a file's table of contents against another file, it has verified two
summaries and zero content, and the gap is invisible precisely because the
check is green.

### A note is where a check files the cases it cannot explain

2026-11-26 (QA pass). `llms_full_link_stripped` walks every markdown link in a
dispatch's md twin and asks two questions of the llms-full.txt segment: is the
URL there, and if not, is the anchor text there as plain prose. A link that
fails both is counted into `_absent` and printed as a note, in the words
"could not be located in llms-full.txt because its prose paraphrases the
anchor text; those are a rendition difference, not a stripped URL".

The note had read 4 for days and nobody had opened it. Two of the four were
not paraphrases. They were the first bullet of a `## Read next` block that
llms-full.txt had dropped whole, on two of the three segments that advertise
`Read next (...#related-heading)` in their own `Section anchors:` header and
carry no such section. The other two were real: a backticked API identifier,
`` `priceListFixedPricesAdd` ``, whose URL llms-full carries on its `Sources:`
line in `name (url)` form rather than as a markdown link, and whose anchor
text the segment writes without the backticks.

**A check that cannot explain a case must not name the explanation.** The note
asserted a cause for all four and was right about two. Written honestly it
would have said "4 md links are in neither form in llms-full.txt", which is a
sentence somebody opens. Two rules worth keeping:

- A bucket of unexplained cases is a finding with the severity filed off. If
  a pass prints a count it cannot account for, that count is the work.
- The note is now accurate because the defect behind it is fixed, and it still
  reads 2. Re-read it when it moves.

### Every freeze harness has to assert that the freeze landed

2026-11-26 (QA pass). The 11-24 note says every harness that reads computed
style needs the three-family freeze. This is what it costs when the freeze is
written, passed to `addInitScript`, and silently does not run.

A scratch probe injected the freeze with
`document.documentElement.appendChild(style)` and no `DOMContentLoaded`
fallback. At init-script time `document.documentElement` is null, the append
throws, the init script dies, and Playwright reports nothing. The probe then
read the home hero 500ms after load and found `hero-cta` and `hero-stats` at
**opacity 0** and the headline at 0.766, and a screenshot taken the same way
showed 770px of empty page below the nav at 390px. That is not a defect. It is
the `rise` entrance partway through its 0.65s delay plus 0.9s duration, and at
2.5s every element is at opacity 1.

The tell was in the numbers and was nearly missed: the run **with** the freeze
and the run **without** it reported the same opacities to five decimal places.
A freeze that changes nothing has not been applied. So:

- Inject the freeze with the `documentElement ? append : DOMContentLoaded`
  guard, give the style element an id, and have the harness assert that
  `document.getElementById(...)` finds it before it measures anything.
- A control pair is as cheap here as it is for `render-diff.js`: measure one
  page frozen and unfrozen and refuse to continue if they agree.

Worth recording separately, because it is true of the site and not of the
harness: the home hero's last element reaches full opacity **1.55s** after the
stylesheet applies, from `animation-delay: 0.65s` plus `animation 0.9s`. The
`prefers-reduced-motion` block does not name the hero family the way it names
`.reveal`, and does not need to, because `animation-fill-mode: forwards` with
`animation-duration: 0.01ms !important` lands the end state immediately. The
entrance is deliberate and nothing is hidden from a reader or a crawler, but
any measurement of first paint on the home page has to say which second it was
taken in.

### A lock that says what it is doing turns a judgement into a read

2026-11-29 (QA pass), and the eighth report to raise the collision. Three
writers overlapped today: this pass (lock taken 09:19), two blog runs at about
10:29, and a SEO/GEO pass that wrote 121 files between 10:37 and 11:11. Every
rendered measurement taken before the tree settled at 11:16 was void, and
three full sweep sets were run where one was needed.

Two things came out of it that are worth more than the lost time.

**The SEO/GEO pass read this pass's lock, waited, and said so in its report.**
That is the first time a taker has honoured the lock. It also found the
liveness signal the 11-25 report was reaching for: **the holder's scratch
directory mtime**, because a pass writes scratch continuously across the long
stretches where it writes nothing to the tree. This pass refreshed the lock's
own mtime on every device call, exactly as 11-25 asked, and still left gaps of
twenty minutes and more, because the work was in the cloud container and the
device shell was idle. **A heartbeat that is a side effect of the protocol is
not a heartbeat.** Read the scratch directory, not the lock file.

**The second SEO pass wrote a `note=` field into the lock**, reading
`pass=seo-2026-11-29b status=running note=report-write-only-site-writes-complete`.
That is the first lock here that says what its holder is still doing, and it
is the only reason this pass could take the tree back without guessing. A lock
that distinguishes "writing the tree" from "writing a report" removes the
hardest judgement in this protocol. Write the field; read the field.

### A sweep that reports only `violations` has not read half of what axe said

2026-11-29 (QA pass). Every axe sweep in every report on this site has printed
`violations` and none has printed `incomplete`, which is where axe files the
nodes it could not measure. That bucket held **1,160 color-contrast nodes
across 117 pages** and had never been opened. It decomposed cleanly, 725
"content too short to determine" and 435 "background could not be determined
due to a background gradient", and both turned out fine: the short ones are
all inside `aria-hidden="true"` (checked against the live DOM, 0 outside, not
assumed), and the gradient ones are the `<h1> <em>` highlighter band, measured
by hand at **15.85:1 over the lime and 17.45:1 over the page background**
against a 3:1 need.

So the bucket cost nothing this time. That is not the lesson. The lesson is
that **a green sweep on this site was green because a thousand nodes were
filed under a heading nobody printed**, and one of them, the exposed
`.quote-mark` glyph, was a real defect found by hand on the same page. Print
the incomplete count, and account for it to zero, or the number is doing the
`llms_full_link_stripped` trick of 11-26 at a thousand times the scale.

### A no-op fallback is still a rendering change until you render it

2026-11-29 (QA pass). `.nav` is `rgba(246,246,241,.72)` with
`backdrop-filter: blur(14px)` on 119 pages and the site carried **no
`@supports` block of any kind, anywhere**. With the blur disabled the article
text scrolling under the sticky masthead runs straight through the wordmark
and the nav links, which no contrast sweep can see because axe cannot resolve
a translucent panel over arbitrary content.

Two things had to be rendered, not reasoned about, and the first one was wrong
on the first try. A fallback at `.97` alpha still left a readable ghost of the
article behind the nav links; without the blur there is nothing for the
transparency to do, so the right value is the page's own sand at full opacity.
And the block's own no-op-ness has to be shown: Chromium reports the rule
parsed and retained as a `CSSSupportsRule`, `CSS.supports` true, and the
computed `.nav` background still `.72`. The fallback itself was rendered by
flipping `@supports not` to `@supports` and killing the blur, because
`@supports` tests support and not the computed value, so forcing
`backdrop-filter: none` does **not** exercise the fallback.

### A threshold that moves from 0 to 73 between passes is a definition, not a regression

2026-11-29 (QA pass). The 11-26 report states "no page above 420 words per
section". The same threshold measured in this pass finds 73 dispatch `<h2>`
sections above it, the largest at 638. Neither report had written down its
extraction, so the two numbers cannot be compared and neither can be trusted
against the other. The method used on 11-29, recorded so the next pass can
repeat it or replace it deliberately: dispatches only, card markup removed,
prose words counted from `<p>` elements between consecutive `<h2>`s.
**Any readability figure printed in a report needs its extraction written
beside it**, or the next pass is comparing two different statistics and will
read the difference as drift.

### `html-validate@9.8.0` does not exist

2026-11-29 (QA pass). Several reports name it. The 9.x line in the npm
registry stops at 9.7.2. This pass ran 9.7.2 and the rule counts match 11-26
exactly, so nothing turned on it, but a version in a report that cannot be
installed is a verification step the next pass cannot repeat.

### The three llms.txt lists all carry the previous dispatch's line

2026-12-05 (dispatch run, Nº 155). "Markdown versions", "Full index" and
"Articles" each hold one line per dispatch, and the Full index and Articles
lines open with the same `- [Headline](https://blog.dugong.live/<slug>.html)`
prefix. A writer that inserts by `str.replace(prev_line, new + prev_line, 1)`
therefore puts both of its new lines into the Full index, because after the
first insertion the first occurrence of the anchor is still the Full index
one. `llms_list_incomplete` caught the missing Articles entry, and nothing
would have caught the duplicate in the Full index on its own. **Scope each
insertion to its own `## ` section** before searching for the anchor, which is
what `_tools/dispatch-2026-12-05/03-wire-site.py` now does.

### llms-full.txt is chunked on bare `---`, and the md rendition contains two

2026-12-05 (dispatch run, Nº 155). The per-article Markdown puts a `---` rule
before `## Common questions` and another before `## Read next`. Copying that
body into llms-full.txt verbatim split one dispatch into three chunks, which
`llms_full_orphan_chunk` reported as two chunks carrying no `URL:` line and a
file holding 111 chunks against 109 dispatches. Stripping the rule on its own
then left two blank lines before each of those headings where every other
heading in the renditions has one, which `rendition_heading_gap` caught. The
blank line either side of the rule belongs to the rule: replace
`"\n\n---\n\n"` with `"\n\n"`, not `"\n---\n"` with `"\n"`.

### An editorial inbound link is an edit to the linking page, not a free action

2026-12-05 (dispatch run, Nº 155). `editorial_inbound` is satisfied by adding
a paragraph to an older dispatch, and that paragraph is prose the page's md
rendition, its llms-full.txt segment and its six length statements all describe.
Adding 69 words to how-to-ship-shopify-orders-by-requested-delivery-date left
the checker green, because every length check is an internal-consistency check
rather than a recount, while the md rendition answer engines are pointed at was
a paragraph short and `wordCount` understated the page by 69. The link cost
five edits, not one: the page, its md, its llms-full segment, the two length
claims on the page plus the one in index.html's `blogPost` node, and the
page's own `dateModified` with its sitemap `lastmod`.

### An axe `incomplete` is a check that did not run

2026-12-05 (QA pass). The 11-29 report put it well for `backdrop-filter`:
"this is not a contrast question a sweep can reach, because axe cannot
resolve a translucent element over arbitrary scrolling content". The same
sentence is true one property over and nobody went looking. `body::before`
paints a lime glow on every page, so **every** text node on this site sits
on a gradient, and axe answers that with `color-contrast` in its
`incomplete` array, not its `violations` array. Every sweep this site has
run reported zero violations and was correct, and 109 incompletes per run
went unread.

The 11-25 row above says a harness that reports only `violations` has not
read half of what axe said. That row was written after a sweep that did read
the incompletes and found nothing. **Reading them is not enough: an
incomplete has to be resolved, and axe cannot resolve this one at all.** The
way to resolve it costs two screenshots:

1. Render the page full-page in Chromium with the freeze from
   `render-diff.js`, and screenshot it.
2. Add `*{color:transparent!important;text-shadow:none!important}` and
   screenshot it again at the same scroll height.
3. The glyph mask is where the two images differ by more than about 170 of
   765 summed channel units. The second image at those pixels is the real
   painted background, whatever gradient, pseudo-element or overlay produced
   it, and the ratio against the element's computed `color` is the real one.

Two traps in that measurement, both of which produced a false finding here
before the method settled. **The minimum over the element's whole rect is
not the answer**: a rect contains pixels no glyph covers, and one stray dark
pixel from a neighbouring border reported `.card-dek` at 2.55:1 when it is
7.40:1. Use only masked pixels, and require the offending background to hold
at least 5% of them. **The decorative glow is not an overflow bug**:
`.cta-band-inner::before` is a 380px circle at `right: -90px` under
`overflow: hidden`, which reads as 90px of clipped content on 35 pages and
is the design.

### The number in the prose is the one nobody recounts

2026-12-05 (QA pass). Every count on this site that a check reads has been
right for weeks. The four counts in llms.txt's `Source citations:` paragraph
were not read by anything, and three of them were wrong by 114 references,
111 publishers and three third parties. They were wrong because the 11-22
pass wrote them as prose into a constant, which was the right fix for the
problem it had, two writers reverting each other, and no fix at all for
this one.

**A count belongs in the checker, not in the sentence.** What cannot be
derived offline, here the canonical sweep, belongs in a constant beside the
date it was taken and a check that compares it with the corpus. That is the
difference between `CITATION_SWEEP_URLS`, which a run bumps deliberately
after fetching, and the four counts, which no run should ever type again.

Worth keeping for the next pass that reads this: a publishing run that names
a drift under "Known stale, not touched" and ships anyway is behaving
correctly. The 12-05 SEO/GEO report did exactly that and it is why this was
found the same morning. **A named stale number is a QA pass's work order.**

### Those urls are reachable from WebFetch and from nowhere else

2026-12-05 (QA pass). 86 distinct urls had been cited since the 11-22 sweep
and none had been checked. `help.shopify.com`, `shopify.dev` and
`community.shopify.com` answer **403 to CONNECT from both proxies**, the
cloud container's and the device VM's, so neither shell can fetch them and
no amount of retrying changes that. WebFetch reaches all three. All 86
answered 200, and every one declared a `rel=canonical` equal to the url the
site cites or declared none, so nothing needed correcting: the 2026-11-22
finding of 27 misaddressed urls has not recurred. Fanned out over four
subagents, the sweep cost about 35 seconds.

### A render probe that runs long enough stops being reproducible

2026-12-05 (QA pass), and it is a footnote to the 11-17 freeze lesson rather
than a new one. A geometry probe over all 122 pages at two widths, in one
long-lived browser context with the `render-diff.js` freeze in place,
reported 4 pages different on one run and 8 on the next, **and they were not
the same pages**. Every one of them came back identical when the page alone
was re-rendered, and on the pages where it did not, the control, the same
tree against itself, differed by exactly as much.

The freeze is correct and the probe is still not trustworthy at that length.
`render-diff.js` is short-lived per page for a reason. **Before believing a
geometry difference from a long sweep, re-render that page on its own with
the control beside it.** The channels that stayed clean across both runs are
the ones worth quoting: visible text identical on all 244 page-widths, and
document scroll width and height identical on all 244.

### An attribute added to a tag is a checker outage

2026-12-07. This is the narrower, more useful twin of the 12-05 glyph lesson,
and it cost more. Two checks matched a tag's exact opening form:

```
<section class="related">              the 10-21 archive READ NEXT check
<h2>The short answer</h2>              the 10-24 speakable/abstract check
```

Both read zero pages. The first stopped matching on 2026-11-18, when the
accessibility pass gave every landmark section an `aria-labelledby`. That
commit touched the pages and touched this file and did not touch the pattern.
The second stopped whenever the heading gained an `id`. **Neither said a
word**, because both were a `continue` on a failed match, and behind the first
one three dispatches sat in zero of 74 archive grids for three days while the
checker reported PASS.

`tag_open(name, cls=None)` is the fix, and it is the structural twin of
`glyph()`: a pattern matching one tag's opening form whatever attributes it
carries, with `class` matched as a whole word so `class="related"` and
`class="related hub-grid"` both match and `class="related-grid"` does not. It
is named `tag_open` and not `tag` because `tag` is already a loop variable in
`main()`; the first version shadowed it and died on the first page.

**Any check that reads structure should go through it, whether or not the site
currently needs it to**, which is the same rule the 12-05 pass wrote for
`glyph()`. The accessibility and anchor-slug passes are the ones that add
attributes, they are both right to, and they will both do it again.

### A target that exists and cannot be parsed is a failure, not a skip

2026-12-07, and it is the 10-25 ticker rule finally generalised. Both repaired
checks now say so: `readnext_section_unparseable` fires when a page holds a
`class="related"` section or a `related-grid` that the pattern cannot find,
and `short_answer_heading_unparseable` fires when a page holds a
`.short-answer` container with no heading the pattern can find. A third
spelling cannot make either go quiet again.

Both also count what they read and the counts are printed on exit rather than
inferred: `readnext considered 111 parsed 111`, `short answer considered 124
parsed 111`. Both were 0. **Nothing else in the file prints its coverage**,
and the whole 12-05 lesson is that a widened check reading everything and a
check still reading nothing produce the same line of output.

### The publishing pipeline has steps that live in one day's scripts

2026-12-07, and this is the open question rather than a closed lesson.
`blog-run-2026-12-04.md` closes with "74 archive-shaped READ NEXT grids
extended with the new dispatch at the head." No such step exists in
`_tools/dispatch-2026-12-05`, `-12-06` or `-12-07`. Each of those wires the
new dispatch into the hub grids on its topic guide and author archive, which
is where `HUB_CARD` goes, and stops.

So a step that existed on one day was gone the next, with nothing anywhere
asserting it had run. The checker is instrumented against drift in the site;
**the writer is instrumented against nothing**. The question for whoever is
next: diff the 12-07 dispatch scripts against the 12-04 ones and ask which
other steps went missing on 12-05. `_tools/seo-2026-12-07/08-extend-archive-grids.py`
holds the grid logic, idempotent and sourcing its card copy from `content.py`,
so the step can be called from the publishing run as-is.

### A closed `<details>` hides 58.8% of this site's text from every rendered sweep

2026-12-07 (QA pass), and it is the largest finding of this pass because it
is the reason three of the others were invisible.

Every sweep this site runs filters elements the same way: skip
`display:none`, skip `visibility:hidden`, skip `opacity:0`, skip an empty
rect. **Content inside a closed `<details>` passes all four.** It reports
`display:block`, `visibility:visible`, `opacity:1` and a full-size
`getBoundingClientRect`, at coordinates derived from a layout that is never
painted. Measured on today's tree: **34,033 of 57,912 text elements, 58.8%,
on 77 of the 124 rendered pages.** On a dispatch it is 594 of about 790.

Two different failures come out of that, and they point in opposite
directions.

**It invents defects.** A pixel sweep that samples "the background under the
glyphs" inside one of those phantom rects samples whatever is really painted
at those coordinates. On `index.html` the `.card-dek` of a card inside
`<details class="grid-more">` reports a rect that lands on the newsletter
block, and the white `subscribe →` glyphs on its near-black button are read
as the background under the dek: **2.55:1**. The 12-05 report recorded
exactly that number, attributed it to "22 stray dark pixels from a
neighbouring border", and drew the lesson "take the ratio under the element's
own glyphs rather than the minimum over its rect". That lesson is good and it
does not help here, because the element has no glyphs of its own anywhere on
the page. With the details opened the same dek measures 6.96:1.

**It hides defects, which is worse.** The 12-05 contrast sweep reported
"54,802 text elements across the 122 pages" and zero under the floor. The
majority of those elements were measured against a background they do not
have, and the content a reader sees after clicking *show more* had never been
rendered at all. Opening every `<details>` first and re-running the same
sweep found the three tag-pill failures in the row above, and raised the
element count on `index.html` from 887 to 1,203.

So: **any harness on this site that reads computed style or samples pixels
must open every `<details>` first**, in both passes of an A/B diff and
identically, and must say in its output how many elements it read with them
open. This belongs next to the freeze in `render-diff.js`: the freeze makes a
render reproducible, and opening the details makes it complete.

### `SURFACE_GLOW_FLOOR` is not a floor, and a cross-product check cannot have one

2026-12-07 (QA pass). The constant is commented as "the darkest background
found under a faint glyph anywhere on the site". Re-measured with the details
open across all 124 pages at 390 and 1280, **1,362 text elements sit on a
base surface darker than it**, the darkest being `rgb(225,213,218)` under
`.art-glyph` on `index.html` against the constant's `rgb(227,248,163)`. It
was sampled under *faint* glyphs only, while chasing `--text-faint`, and with
every `<details>` shut.

The repair is not to lower it, and that is the part worth keeping.
`text_token_contrast` pairs **every** text token with **every** surface
token. Most of those pairs never occur: nothing paints `--lime-deep` on the
pink card art. Lower the floor to the true darkest surface and the check fires on
pairings the site does not paint; leave it where it is and it cannot see the
pairings it does. **A check built on a cross-product has to be tuned until it
is green, and once it is tuned that way its green means only that the tuning
held.** It was left alone deliberately, and `SURFACE_ART_FLOOR` was added
beside it for `pill_label_contrast`, which is exempt from the problem because
a single rule declaring both a background and a colour states a pairing the
page really paints.

### A contrast defect can exist at one viewport width and not the other

2026-12-07 (QA pass). The three tag labels read 4.37:1, 4.08:1 and 4.09:1 at
390px and 4.91:1, 4.77:1 and 5.49:1 at 1280px, on the same markup with the
same tokens. The pill is translucent and the glow behind it is sized to the
viewport, so at phone width the pill sits deeper in the glow and its
background darkens. **A sweep run at one width is a sweep of one page per
page.** Run the contrast sweep at 390 as well as 1280; the 11-23 font-floor
repair already learned the four-width version of this lesson for sizes, and
sizes were the easy half, because a font size does not depend on what is
painted behind it.

### A background with an alpha makes contrast a property of the page

2026-12-07 (QA pass), the generalisation of the row above. `--lime-tint` is
`rgba(198,254,30,.22)` and the `.tag-essay` fill is `rgba(10,143,84,.12)`.
The same label on the same pill measured between 4.37:1 and 5.47:1 across the
7,142 pills on the site, entirely according to what each page painted behind
it. No arithmetic on the stylesheet can settle that, and no rendered sweep
settles it either once somebody paints a new surface. The fix chose the label
colours the way the 12-05 pass chose `--text-faint`, against the worst
surface measured rather than the common one: `--tag-lime #455f00`,
`--tag-green #095c35`, `--tag-pink #93156b`, worst case now 5.30:1 against
4.08:1 before. The durable alternative, if this class returns, is to make the
pill opaque, which is the only version of it a check can decide.

### A detached heartbeat does not survive the device shell

2026-12-07 (QA pass). The 11-25 and 11-29 reports both asked for a lock whose
holder refreshes its mtime on a timer. This pass implemented it the obvious
way, `setsid nohup` on a loop that touches the lock every 30 seconds, and
confirmed the loop's pid at the time of writing. **The lock's mtime never
moved again.** Each `device_bash` call is its own `bash -c` and nothing
survives it, so a heartbeat cannot be a process on this side; the mtime was
refreshed by hand on every call instead, which is exactly the "heartbeat that
is a side effect of the protocol" the 11-29 report already rejected. The
honest options left are a heartbeat written by whatever does survive, or the
11-29 standing rule, which is that a lock under an hour old means a pass is
running and waiting is correct. Do not spend another pass re-implementing the
loop.

### Clipped by design, so a later pass does not chase it

2026-12-07 (QA pass). `.signup-inner` on `index.html` reports 70px of
horizontal overflow under `overflow: hidden` at 390px. It is
`.signup-inner::before`, a 340px decorative circle at `right: -70px`, and it
is the same construction as the `.cta-band-inner` 90px the 12-05 report
already cleared. Both are the design. The full list of clipped containers at
390 is those two and `.ticker`, and nothing else on the site clips text
horizontally or vertically at that width.

### Checked this pass and clean, so a later pass can spend its hour elsewhere

2026-12-07 (QA pass). Each of these was measured, not assumed, and the number
is what was read:

- **Tap target size**, WCAG 2.5.8. 48 anchors under 24x24 across 41 pages at
  390px, every one of them a link inside a sentence of running prose, which
  is the standard's own inline exception. No standalone control is under the
  bound. This is not a defect class on this site and does not need measuring
  again unless the card or nav furniture changes.
- **Prose**, over all 111 md renditions, raw and unstripped: 2 doubled words,
  `is is` in "deciding what a customer is is not a slot to fill" and `in in`
  in "double opt-in in particular", both correct English. No double spaces, no
  trailing whitespace, no space before punctuation, no unbalanced brackets.
  Note that stripping inline code and link targets before this check
  manufactures all four of those classes out of nothing; run it on the raw
  text.
- **Structure**, all 124 rendered pages: no heading-level skips, no `<img>`
  without `alt`, every page declares `lang` and a viewport, every page carries
  a `prefers-reduced-motion` block and that block covers both animation
  families plus `scroll-behavior`.
- **Layout at 390px**: no document-level horizontal overflow on any page, no
  text element painting below 12px, no vertically clipped text.
- **Link distinguishability**, WCAG 1.4.1: only 4 of 11,596 anchors carry a
  `text-decoration` underline because `.article-body a` and `.callout a`
  underline with `border-bottom` instead. That border is `--lime-line` over
  paper, **1.25:1**, which is close to invisible, but the link colour is
  3.29:1 against the surrounding prose, clearing the 3:1 of technique G183,
  and hover and focus both change the fill. It passes. It is recorded here
  because a later pass will measure that border, and because a redesign that
  moves the link colour closer to the body colour removes the only cue that
  is actually carrying the requirement.

### A tree that passes every invariant is not therefore a tree anyone is reading

2026-12-08 (QA pass), and it is the largest finding available to this project
because every invariant in this file was silent about it.

`seo-check.py` was green on arrival: 125 rendered pages, 82 redirect stubs,
112 dispatches, 124 sitemap URLs, 112 feed items. The live site answered with
**120 sitemap URLs and a newest `lastmod` of 2026-12-04**. Four dispatches had
shipped into the working tree, one per day:

```
2026-12-05  how-to-catch-shopify-orders-that-miss-their-fulfill-by-date
2026-12-06  how-to-stop-staff-refunding-shopify-orders-without-approval
2026-12-07  how-to-run-a-shopify-stock-count-that-explains-the-variance
2026-12-08  how-to-catch-shopify-translations-that-go-stale-after-a-product-edit
```

All four were untracked. 129 tracked reader-facing files were modified and
uncommitted beside them, including `index.html`, `sitemap.xml`, `feed.xml`,
`llms.txt`, `llms-full.txt`, `404.html`, and every page the 12-07 pass
recoloured to clear the AA floor. `git rev-list --count origin/main..HEAD`
read **0**: this was not a push that had been forgotten, it was four days of
work that was never committed at all. The last commit is `7fd1f48`,
2026-12-05 15:23, and it predates all of it.

Three things about it are worth keeping.

**Every daily report said the work was done, and each was telling the truth.**
`blog-run-2026-12-08.md` closes with a QA section that reads correctly, names
the right counts, and records fifteen cited urls fetched and checked against
their own `rel=canonical`. The run did its job. Nothing in the pipeline's
vocabulary distinguishes "written and checked" from "published", so there was
no sentence any of those reports could have written that would have been
false.

**It is the 11-16 lesson one level out.** "Agreement is not truth" was about a
`dateModified` agreeing with its own sitemap `lastmod` while both were two
weeks stale. This is the same shape with the repository as the unread
rendition: the tree is self-consistent, every count agrees with every other
count, and the whole of it is invisible. The site has had checks for six weeks
on whether its md twin, its llms.txt segment and its feed agree with the page.
It had none on whether the page exists anywhere a reader can reach.

**The fix for a measurement gap is a check, not a habit.** `publish_state` is
in the file above. It is a note rather than a failure for the reason the table
row gives, and the honest consequence is that a note can be ignored; the
argument for a note anyway is that this pass runs unattended and a red
checker could stop tomorrow's dispatch from shipping at all, which trades a
stale site for no site.

Nothing was committed or pushed by this pass. Publishing is the owner's call,
four dispatches of unreviewed content is not a QA pass's decision to make
unattended, and the finding was sent to the owner instead.

### A git fixture cannot live inside the mounted folder

2026-12-08 (QA pass), found by the `publish_state` plant and worth the four
lines because it will bite any later pass that tests a check with a real
repository.

The first plant harness built its fixtures under `_qa_tmp/`. Two of the seven
branches could not pass there and neither failure looked like its cause:

- **`git commit` exits 128.** The device shell cannot delete files inside a
  connected folder, git replaces tracked files by deleting them and removes
  its own lock files, so `.git/index.lock` survives the first commit and
  every later git call fails on it. This is the documented device behaviour,
  not a git problem, and no amount of staring at the fixture shows it.
- **The "not a git work tree" branch can never be reached.** A plain
  directory under `_qa_tmp/` is still inside this repository's work tree, so
  `git rev-parse --is-inside-work-tree` succeeds and `git status` reports the
  whole site. The plant reported the real tree's 137 uncommitted files as the
  fixture's answer, which reads like a pass of a different check.

Fixtures go in `$HOME/plant-fixtures`, outside `mnt/`, where deletion works
and no enclosing repository exists. `PLANT_DIR` overrides it.

### Checked this pass and clean, so a later pass can spend its hour elsewhere

2026-12-08 (QA pass). Each number is what was read, not what was assumed, and
every rendered figure comes from a harness that injected the three-family
freeze, asserted the freeze element resolved before measuring, opened all 77
`<details>` and reported its own coverage.

- **Contrast against real pixels**, both widths, every rendered page. 125
  pages, **56,678 of 57,403 text elements measured at 390px** and 56,926 of
  57,651 at 1280px, each ratio taken under the element's own glyphs against
  the modal colour actually painted behind them. **Zero below the floor at
  either width.** 601 elements carry no glyph of their own anywhere on the
  page and are reported unmeasured rather than scored, which is the 12-07
  phantom-rect lesson being obeyed. The 12-07 tag-pill fixes hold.
- **Freeze control pair**, as the 11-26 note requires: 73 of 143 probed
  elements differ frozen against unfrozen, so the freeze is doing something.
  Unfrozen at 250ms the home `h1` sits at opacity 0 and `.hero-meta` at
  0.397, which is the entrance, not a defect.
- **Layout at 390px**, all 125 pages: no document-level horizontal overflow
  anywhere; **zero** horizontal scrollers, so nothing repeats the 11-17
  `<pre>` clipping; zero text clipped vertically outside a line-clamp. The
  only containers that clip horizontally are the three the 12-07 report
  cleared as design, at the same magnitudes: `.ticker` on 113 pages,
  `.cta-band-inner` 90px on 35, `.signup-inner` 70px on 1. No text under
  12px on any page.
- **Prose**, all 112 md renditions, raw and unstripped. No trailing
  whitespace, no double spaces, no unbalanced brackets, no empty section. The
  only three classes that reported anything were all harness artifacts and
  are recorded so the next pass does not chase them: `get Get` twice on
  `how-to-rebalance-shopify-inventory-between-locations` is "you get" before
  Shopify's action named *Get inventory item data*; five
  space-before-punctuation hits on `how-to-bulk-edit-product-prices` are
  decimal prices (`end in .99`, `round to .95`); and 111 "empty sections" are
  `## Common questions` followed immediately by its `### ` questions, which
  is the house structure.
- **Near-duplicate content**, a class nothing here has ever read, and the one
  this archive's shape invites most: 112 dispatches titled "how to <verb> on
  Shopify" to one house pattern. Over 6,216 page pairs, boilerplate lines
  stripped, the **highest whole-body 5-shingle Jaccard is 0.107** and only
  two pairs clear 0.10, so there is no near-duplicate page. **Zero FAQ or
  short answers are shared between pages.** Three stock transition sentences
  appear on two pages each ("Once a merchant feels this, they reach for one
  of a few workarounds...") and are left alone as house voice, the 12-07
  `rendition_section_structure` precedent: a writer's call, not a defect.
- **Readability**, measured and deliberately not acted on. 15,225 sentences
  over the 112 renditions: mean 22.2 words, median 20, p95 48. Flesch reading
  ease averages 59.1 across pages and never leaves 49.3 to 67.1. The 155
  sentences past mean+3sd are almost all one deliberate device, a
  semicolon-separated catalogue after a colon ("The compiler fills in the
  rest: reading plus-addressing and dot tricks for what they are; treating
  ..."), and the 24 paragraphs past 225 words are nearly all FAQ answers that
  open "Yes, and ...". Dense is this site's register and a Flesch target is
  not an invariant, so nothing was rewritten. Recorded so a later pass knows
  the distribution rather than re-deriving it, and so that a page drifting
  far outside it is visible.
- **The 12-07 open question is closed.** `blog-run-2026-12-04.md` claimed a
  READ NEXT grid-extension step that existed in no 12-05, 12-06 or 12-07
  dispatch directory. It is back: `_tools/dispatch-2026-12-08/06-extend-archive-grids.py`,
  and `readnext_archive_stale` passes on all 112 dispatches. The pipeline has
  also grown `05-inbound-link.py` since 12-06. The underlying worry stands,
  that each day's pipeline is a fresh copy of the last and a step can fall
  out of it silently, and `publish_state` is the first check that reads the
  publishing side of the work at all.
- **The citation sweep claim was checked and is honest.** `CITATION_SWEEP_DATE`
  reads 2026-12-08 and `CITATION_SWEEP_URLS` 370, and both are moved by the
  publishing run's `03-wire-site.py` rather than by a sweep in this
  directory, which looks exactly like a threshold bumped to silence
  `citation_sweep_stale`. It is not: `blog-run-2026-12-08.md` records all
  fifteen of the day's cited urls fetched through WebFetch and read for
  `rel=canonical`, with one corrected to its canonical form before the build.
  The only evidence file on disk is still the 11-22 one because that sweep is
  where the 27 non-canonical findings were; the daily increments are recorded
  in the daily reports. Checked rather than assumed, and not a finding.


### A help-centre url that serves the right page can still canonicalise elsewhere

Recorded 2026-12-09, after the daily run's first build failed
`citation_shared_last_segment`, `citation_name_two_urls` and
`citation_url_two_names` together. Three of the nine newly cited
help.shopify.com urls returned exactly the documentation they claimed to and
declared a `rel=canonical` pointing at a different path:

| fetched | canonical it declares |
|---|---|
| `/manual/shipping/setting-up-and-managing-your-shipping/shipping-zones` | `/manual/fulfillment/setup/shipping-rates/setting-up-shipping-rates` |
| `/manual/shipping/setting-up-and-managing-your-shipping/shipping-rates/backup-rates` | `/manual/fulfillment/setup/shipping-rates` |
| `/manual/orders/abandoned-checkouts` | `/manual/promoting-marketing/create-marketing/abandoned-checkouts` |

A fourth, `/manual/shipping/setting-up-and-managing-your-shipping/shipping-profiles`,
was a second live address for a document the corpus already cited at
`/manual/fulfillment/setup/shipping-profiles`. The whole
`shipping/setting-up-and-managing-your-shipping/` tree appears to be a legacy
path that search results still surface and that still serves content.

The failure mode this guards against is specific and silent: a run that
verifies a citation by reading the page, which feels like the thorough check,
ships a url that is correct about the facts and wrong about the document. It
collides with the corpus's existing citation of the same page under its real
address, and the collision is what the checker sees, one dispatch later, as
two names for one url or two urls sharing a last segment.

So fetching a citation is two reads, not one: the prose, to confirm it says
what the dispatch claims, and the `rel=canonical`, to confirm the address is
the document's own. Cite the canonical, and before adding a url, check whether
the corpus already cites that document under another path.

### Three writers, and a fix credited to the wrong one

2026-12-14 (QA pass). The 12-14 SEO report records two writers in the tree and
names the cost of each. There were three. This QA pass opened the tree at
12:35, failed `curly_apostrophe` on `404.html`, and **removed the 12-09 plant
by hand at 12:41**, four minutes before the SEO pass took the lock and
fourteen before the publishing run regenerated that page.

That report reads the same evidence and concludes "today's publishing run
regenerated that page and overwrote it by chance". The detail that should have
given it away is in its own sentence: the file it then opened was **three
bytes shorter**, which is one `U+2019` removed from an otherwise byte-identical
page, and not what a regenerated page looks like. A regeneration rewrites a
page's list of latest dispatches; a hand fix changes three bytes.

Nothing was lost, because both writers wanted the same byte gone. The lesson
is the one that report was already drawing, one writer further out: **a pass
that finds the tree different from how it left it cannot assume there is only
one other writer.** Today's count was a publishing run, an SEO pass and a QA
pass in the same twenty minutes, two of them scheduled and none of them aware
of the other two. `ls -t *.html | head` settles what the publishing run did.
Nothing on disk settles which pass made a one-word edit, so a pass that makes
one should say so in its report in the terms another pass can match: the file,
the byte count, and the clock time.

### What the lock is actually worth, measured

Same pass. The protocol was followed on both sides and it still did not
serialise anything:

```
12:35  QA pass opens the tree, reads it rather than the lock (11-29 rule)
12:37  SEO pass takes the lock from the 5-day-old qa-2026-12-09 lock
12:40  QA pass takes the lock, not having read it since 12:35
12:41  QA pass removes the 404.html plant
12:43  publishing run starts, reads no lock, writes every page in the tree
12:45  SEO pass takes the lock back, overwriting the QA pass's line
12:58  tree still; QA pass re-stages and re-measures everything from scratch
13:08  SEO pass releases
13:10  QA pass takes the lock again
```

Three passes held one lock in thirty-three minutes and not one of them waited
for another. The QA pass paid for it in the only currency that matters here:
**every rendered measurement taken before 12:58 was of a tree that no longer
exists**, 126 pages of contrast and layout work thrown away and re-run.

Two things would have cost less than this paragraph:

- **The publishing run takes the lock.** Twelve reports have now asked. It is
  the only writer that touches every file and the only one outside the
  protocol.
- **A taker that finds a lock from another pass with a fresh mtime waits**,
  rather than taking it and writing its own line. The 11-25 rule says compare
  `pass=` before releasing. The same comparison belongs on the taking side.

### A closed `<details>` answers `display: block` and a stale rect

2026-12-15 (QA pass). Every rendered sweep this site has run has filtered
elements with `getComputedStyle(el).display === 'none' || visibility ===
'hidden'`. A node inside a **closed `<details>` passes that filter**:
Chromium answers `display: block` for it and `getClientRects()` returns a
rect, and that rect is **stale** - it is where the element would be, not
where anything is painted.

What that does to a pixel harness is worse than skipping the element. On
`index.html` the `h3.card-title` of a collapsed card reported a rect at
`(123, 15231)`, which is where the **author avatar** is painted. The harness
masked the white `PS` glyphs sitting on that dark tile, read the tile as the
heading's background, and scored the heading at **1.00 against its own
colour**. Four such headings and two `.card-dek` at **2.55** came out of one
seven-page subset.

That 2.55 is almost certainly the same number the 12-05 row above records,
where it was diagnosed as "one stray dark pixel from a neighbouring border"
and answered with the `MIN_SHARE` rule. **The rule did not fix it and could
not**: the avatar held **18.5%** of the element's masked pixels, nowhere near
a 5% floor. A share threshold cannot separate a wrong background from a real
one, because the wrong background is not a stray pixel, it is a whole
element.

Two things follow, and both are in `_tools/qa-2026-12-15/`:

- **Use `el.checkVisibility({checkVisibilityCSS:true, checkOpacity:true,
  contentVisibilityAuto:true})`**, which is the only test that answers false
  here. `display`/`visibility` does not.
- **Open every `<details>` before measuring**, in both renders, and assert
  `details:not([open])` is zero after load the same way the freeze is
  asserted. A reader can open them, so the text inside has to meet the same
  bar. It is a lot of text: **27,227 of index.html's 63,275 characters, 43%
  of that page**, and the 11-xx row above puts it at 58.8% site-wide. Opening
  them took index.html from 16,274px to 25,325px tall at 1280. That text had
  never been contrast-checked, overflow-checked or axe-checked by any pass.

The control still holds with details open: plain against plain, 0 differing
pixels of 32,416,000.

### A glyph mask thresholded at 170 is blind to the defect it hunts

2026-12-15 (QA pass). The glyph-mask method in the 12-05 row calls a pixel a
glyph pixel when the plain and ink-removed renders differ by more than "about
170 of 765 summed channel units". That threshold is the one number in the
method that cannot be chosen on the high side, and 170 is too high.

The 11-16 rule caught it: the harness was planted with a `#d9d9d4` hero-meta,
the same plant the 12-14 report records at 1.29, and **it did not fire**. A
`#d9d9d4` glyph on a `#f6f6f1` background differs by `38+38+43 = 119`. Under
a 170 threshold the glyph has no mask, the element is reported `unmeasured`
rather than scored, and `unmeasured` is where a pass does not look. **The
lower the contrast, the smaller the diff, so the threshold excludes exactly
the elements the harness exists to find.**

Set `DIFF = 0` and count any non-zero difference. The two renders are
byte-identical except for glyph ink - the control proves it - so `d > 0` *is*
the glyph footprint, antialiased edges included. The plant then fires at
**1.31**, and across the full tree the change moved `unmeasured` from 618 to
31 on the subset and produced **no new finding**: 119,973 of 121,272 elements
measured, zero below floor, lowest 4.67.

A threshold here is not a noise filter. There is no noise to filter.

### A large, page-clustered seo-check FAIL is a collision signature

2026-12-16 (QA pass). The arrival `seo-check` returned **FAIL, 238 problems in
one category**, `rendition_prose_divergence`, spread over ten pages. It looked
like the worst single finding any pass here has opened with.

It was not a finding at all. One reported paragraph, *'look in any operations
channel for a busy'*, was grepped straight out of the HTML it was reported
absent from. The tree hash had moved from `6b30c51d` to `27893019` **during
the checker's own run**: the Geo pass was replacing 116 reader-facing files
between 10:47 and 10:49, and `seo-check` read some of them half-written. Re-run
at 10:53 against a settled tree, the same checker returned PASS on every
invariant.

The signature is worth naming, because it is cheap to read and the alternative
is a pass spent chasing 238 phantoms:

- **one** category, not several, holding a large count
- the pages cluster into a contiguous alphabetical run
- the defect is always of the form "X is present in A and absent from B",
  which is what a half-written file looks like to any two-source check

**Check the tree hash before believing a large category.** Take it before the
checker starts and again after it ends; if it moved, the run is void and
nothing in it is evidence. This file has said since 11-29 that every rendered
measurement taken before the tree settles is void. It had never said that the
field-level checker, which reads no pixels and renders nothing, is void under
exactly the same condition. It is.

### The three routines are scheduled to collide, and that is the whole cause

2026-12-16 (QA pass). Eight reports in a row have logged a writer collision and
each one treated it as luck. It is not luck, it is the crontab:

| routine | cron (Europe/Paris) | fired UTC | ran for |
|---|---|---|---|
| Write a blog | 11:00 | 10:09 | 25 min, to 10:34 |
| Geo (SEO/GEO) | 11:30 | 10:30 | 29 min, to 10:59 |
| Blog qa | 11:45 | 10:46 | starts 16 min INTO Geo |

Three passes that each write the whole tree are started 30 and 15 minutes
apart, against runs that take 25 to 30 minutes. QA is scheduled to begin while
Geo is mid-write, **every single day**, and the blog run overlaps Geo's start
on any day it runs long. The lock protocol this file has been refining since
September is a workaround for a scheduling defect, and no amount of heartbeat
engineering will fix it.

The fix is one edit to the `Blog qa` routine's cron, not more protocol: move it
to 12:30 Europe/Paris, which leaves Geo 90 minutes. That is a change to the
user's own scheduled task, so this pass reported it and did not make it.

### A lint preference is not a defect, and 116 pages is the wrong thing to churn

2026-12-16 (QA pass). `html-validate@11.29.0` over all 129 rendered pages
returns **zero structural errors** and 1,124 messages, every one of them from
three preference rules. The interesting one: 116 dispatches open their content
as `<article class="article" id="main" role="main">`, 11 topic guides and
`index.html` use `<main ... role="main">`, and `404.html` uses a `<div>`. Three
spellings of one landmark.

It was tempting, and it was left alone. `role="main"` on the `<article>` does
suppress the article role, but each dispatch *is* one article and it *is* the
main content, so the landmark the reader navigates to is correct in all three
spellings. **axe returns 0 violations, including `landmark-one-main`.** Against
that, the fix is 116 pages that `01-build-page.py` would write back the next
morning unless the generator changed and an invariant held it, which is the
11-xx lesson about a fix to every page being reverted.

A checker that has been relaxed to pass is worth nothing, and so is a pass that
rewrites 116 pages to satisfy a rule nothing is failing. Recorded here so the
next pass recognises it and spends its hour elsewhere.

### A literal about today's topic, living in a script that gets copied

2026-12-17 (blog run). Dispatch Nº 162 shipped **dispatch Nº 161's HowTo
description** in its JSON-LD. `HOWTO_DESC` was a literal inside
`01-build-page.py`; the script is copied forward every day; the 12-16 run
rewrote the two paragraphs its own report names and not this one. The page was
otherwise correct, so nothing looked wrong, and no invariant compares a HowTo
description to the page it describes.

Fixed on Nº 162, and then fixed properly: `HOWTO_DESC`, the playbook preamble
and the closing call for case studies now live in `content.py` as
`C.HOWTO_DESC`, `C.PLAYBOOK_PREAMBLE` and `C.CLOSING_CALL`. The 12-16 report
asked for this and the Nº 162 defect is the argument. **A writer edits
content.py every day and cannot miss what is in it; a literal three hundred
lines into a generator is inherited in silence.**

The cheap invariant, if a later pass wants one: require a HowTo `description`
to contain its dispatch's `SHORT_NAME`. That would have failed Nº 162 on the
day it was built.

### Teaching the pages and not the generator reverts on the next build

2026-12-17 (blog run). `pagenode_without_description` and
`pagenode_without_publisher` fired on the new dispatch and on nothing else. Both
fields are on all 129 pages that existed, because a QA pass added them, and
`01-build-page.py` has never written either, so the first page built afterwards
came out missing both.

This is the 11-xx lesson about a fix to every page being reverted by the next
publishing run, except it ran in the one direction that lesson predicted and the
invariant added to hold it did its job on the first dispatch after the fix. Both
fields are now written by the generator. **The checker holds the fix; the
generator has to learn it, or the checker just keeps catching the same page.**

### A third-party citation credited to Shopify is a count, not a byline

2026-12-17 (blog run). `01-build-page.py` gave every citation `SHOPIFY_PUB`, the
Organization node carrying Shopify's Wikidata id. That is correct for the 14
Shopify sources on a typical dispatch and wrong for anything else, and it is not
a cosmetic wrongness: `llms_source_note` counts citations whose publisher `@id`
is Shopify's to write the "N of M references are first-party Shopify
documentation" sentence in llms.txt. Nº 163 cites USPS and UPS. Crediting two
carrier claims pages to Shopify would have moved both into the first-party count
and made that sentence quietly false, with every invariant still green.

The generator now reads an optional `C.THIRD_PARTY`, a map of url to publisher
name, and writes `{"@type": "Organization", "name": ...}` with no identifier for
those, which is the shape the corpus's other thirteen third-party references
already use. **A count the checker derives from a field is only as true as the
field, and a generator that fills one field for every row is not deriving
anything.**

### A dependency installed in the device VM does not survive the session

2026-12-17 (blog run). `spell-sweep.py` needs `pyspellchecker`, which the 12-16
report records as installed in the device VM's user site-packages. It was not
there this run: the VM is per-session. `pip3 install --user pyspellchecker`
takes about four seconds and the sweep then runs, so this is a step in the
procedure rather than a problem, but a run that reads the 12-16 note and expects
the import to work will waste a call finding out.

The usage line in the file itself was also wrong, as the 12-16 report said, and
is now fixed: it documented `python3 -I`, and `-I` isolates exactly the user
site-packages the install writes to. **A tool whose documented invocation cannot
work is a tool the next run skips**, and two runs did.

### A source that answers 403 is an unverified claim, not a missing one

2026-12-17 (blog run). Three FedEx claims urls, including the one Nº 163 would
have cited for its filing deadlines, answered with an access-denied page through
WebFetch. USPS and UPS both answered normally, so the dispatch states their
numbers and makes no numeric claim about FedEx at all rather than carrying one
from memory.

Worth recording because the corpus already contains one: `how-to-catch-shopify-
orders-stuck-in-transit` says FedEx "runs on a similar order of 60 days". It is
hedged and it is probably right, and it is unverified from this surface. Left
alone and listed for a pass that can reach fedex.com, because **softening a
claim you cannot check is a judgement a publishing run should not make
silently.**

### A file that describes itself is describing a past version of itself

2026-12-17 (QA pass). `llms.txt` and `llms-full.txt` each carry a sentence
that tells a fetcher how much site there is before it decides whether to read
all of it. On this date all three numbers in those sentences were wrong:

| claim | where | said | was |
|---|---|---|---|
| dispatches in llms-full.txt | llms.txt | 108 | **117** |
| size of llms-full.txt | both files | 1.7 MB | **2.68 MB** |
| size of one `/md/` twin | both files | 10 to 25 KB | **7.7 to 36.0 KB** |

`108` dates the rot: the sentence was last true nine dispatches earlier. The
daily pipeline maintains the citation totals and the question-index count by
explicit `edit()` calls in `03-wire-site.py` and has never named these lines,
so nothing wrote them; and the checks that surround these two files compare
`llms.txt` against the md twins and `llms-full.txt` against its own
`Section anchors:` headers, so nothing read them either.

This is the 11-25 lesson in a third register. There a check compared a
segment's table of contents against a twin and read neither body. Here the
prose that an answer engine actually acts on sat between two indexes that
were both being checked, and was the only text on the surface that no
invariant had an opinion about. **A file's own description of itself is
content, not metadata, and it goes stale in exactly the way content does.**

The sentences are not decorative. Both are fetch-budgeting instructions, in
their own words "if your fetcher truncates long responses, read the
per-article files instead" and "which most fetchers truncate". An engine
told 1.7 MB budgets for 1.7 MB; an engine told 108 has no reason to look for
the other nine.

Fixed in place and held by a new invariant, `rendition_self_description`,
which reads all three claims out of both files and scores them against the
filesystem: exact on the dispatch count, because the tree knows it, and a
15% band on the two sizes, because a dispatch a day moves `llms-full.txt`
about 1% and a check that goes red on ordinary growth gets muted within a
week. Planted and watched firing on all three shapes before it was kept,
per the 11-16 rule. 1.7 against 2.68 is 37% low and could never have sat
inside that band.

The generalisation for the next pass: **grep the tree for its own numbers.**
Any sentence on this site that counts something is a claim, and the ones
nobody generates are the ones nobody updates.

### A rule read off its own exceptions

2026-12-18 (QA pass). The 11-24 row this replaced said a dispatch's
`headline` is the visible `<h1>` with its `<em>` tail removed, and gave the
count that made it look settled: 97 headlines with no emphasis at all, 5 with
an italic tail, 4 of the 5 exact. Re-measured at `HEAD`, which is three weeks
older than the tree this pass read, **108 of 108 dispatches carried an `<em>`
and 103 of them wrote the whole `<h1>` into `headline`.** There was no
97-page class. The rule had been inferred from the only four pages that broke
it, and the row then recorded those four as correct and left them alone.

That is the failure worth naming, because it is cheap to repeat: **a
convention measured on the pages that disagree is the inverse of the
convention.** Nothing else caught it for 24 days. `title_length` holds
`<title>`, which is deliberately shorter than the headline on 55 of 118
dispatches and so cannot be compared to it. The feed, llms and md checks
compare these renditions to each other, and on five of the six pages all of
them carried the same stale string, so they agreed.

The anchor that fixed it was already in the tree. Every md twin states
`- Full headline on page:` three lines under its own `# ` heading, which
makes the file its own witness: on six dispatches those two lines said
different things, and the field matched the rendered page every time, on 118
of 118. Score renditions against the page, never against each other.

The fix moved 46 strings across six dispatches and seven surfaces, and
`render-diff.js` reported all five rebuilt pages identical to their
predecessors in DOM, geometry, text and pixels at both widths, with the
control clean first. None of it was visible to a reader; all of it was
visible to a machine.

### A plant that does not fire: model the consumer before touching either side

2026-12-19. `whole_site_blocked` was first planted as `Disallow: /` added to
the PerplexityBot group, to prove the new `robots_blocks_own_content` fires on
a group that blocks the whole site. It did not fire. The 12-17 rule says a
plant that does not match has two explanations and to check whether the check
matches either, so that is what was done, and here **the boring explanation was
wrong and the check was right**: the group still carried its own `Allow: /`,
and `Disallow: /` against `Allow: /` is a tie at one character, which RFC 9309
awards to Allow. A real crawler is not blocked by that group, so neither is the
check.

Re-planted as the shape that actually blocks, `Disallow: /` with that group's
`Allow: /` removed, it fires on all 254 paths. The tie is kept as a negative
branch, `whole_site_tie`, and must stay silent.

This is the 12-17 lesson with its sign reversed. That morning three plants
failed to match and the check shared their wrong assumption about the markup.
This morning a plant failed to match because **the plant modelled a block that
is not a block**, and believing it would have meant loosening a correct check
until a non-defect fired. Both are resolved the same way: when a plant does not
fire, work out what a real consumer would do with the planted file before
changing either side.

### A deliberately loose check is not a drifted one

2026-12-19. The claim sweep measured four numbers in llms.txt as stale and two
of them are **correct as designed**: `8 to 36 KB` against a real 7.70 to 36.01
and `roughly 2.7 MB` against a real 2.87 both sit inside
`rendition_self_description`'s tolerance, which the 12-17 QA pass set at +/-1 KB
and 15% deliberately, because a dispatch a day moves llms-full.txt about 1% and
a check that goes red on growth gets muted. The reasoning was in that check's
own comment the whole time.

An inventory finds channels. It does not tell you whether a channel is already
covered, and reporting a tolerance band as a defect would have been the mirror
of relaxing a check to pass: churning a correct, documented decision to make a
sweep look productive. **After an inventory hit, read the check that surrounds
it before writing anything down.**

### A key that reads as unnamed because the checker spells it in lower case

2026-12-19. The md twins publish thirteen metadata keys and the membership test
reported two unread. `Updated` really is unread, and is recorded in the 12-19
report rather than checked, because it is on 74 of 119 twins (those whose
modification date differs from publication) so its presence carries information
rather than drifting, and because a check here has to settle which of six
renditions of `dateModified` is authoritative on a day when none of them
disagree.

`Keywords` is read, heavily, by the whole `keywords_*` family of 11-29, which
spells it lower case and matches case-insensitively (`_KEYWORD_LINE`). The
12-17 note warns that substring membership **over**-reports; this is the same
test **under**-reporting, and it is the more dangerous direction, because an
over-report costs a grep and an under-report invites a second check beside a
working one. Both directions are settled the same way the note already says:
confirm every hit by grep before it becomes a finding.

### Every invariant here read the site; none read the commit

2026-12-25, and this is the pass's finding. `publish_state` was added on
12-08 to ask whether the tree these invariants certify is the tree a reader
gets, and on 12-19 it finally answered yes: clean, level with `origin/main`,
131 live sitemap URLs matching the tree. Answering it exposed the question
nobody had asked in a hundred passes. Not *is what we check published* but
**what else is published**.

91 tracked files were, and nothing in this file could see them: 89
`.fuse_hidden*` snapshots totalling 4.02 MB, one `.DS_Store`, and
`.claude/settings.local.json`. No Disallow rule in any of the 40 user-agent
groups covers them. Verified live rather than assumed - the real path serves
content, a control path under the same prefix answers a client error.

**They have been live since 2026-07-22.** `git log --diff-filter=A` puts 8 of
them in the 06-13 commit and 81 in the 07-22 one. Every SEO/GEO and QA pass
since has run green over the top of them, because every check in this file
takes its universe from `glob.glob`, the sitemap, or the graph - that is, from
what the site *says* it publishes. A file nothing references is invisible to
all of them, and `git ls-files` was read by exactly one function, for one
purpose.

Each snapshot is a byte copy of an older version of a real page, which is why
this is a GEO defect before it is an SEO one. The canonical link inside each
points at the real URL, so a search engine that fetched one should consolidate
it, and nothing links them. But each also carries that page's JSON-LD
verbatim - `#article`, `#webpage`, `#organization` - served from a second URL
and holding an older value for every count and date on the page. The 11-17
pass spent itself making one entity resolve to one `@id` so a consumer could
merge on it; a stale duplicate of the *document* that asserts those ids is the
same defect arriving from the other direction, and it was already in the
repository while that pass was fixing the first one.

The lesson generalises past this file. **A checker whose universe is derived
from the site's own manifests cannot find anything the manifests omit.** The
sitemap, the feed, llms.txt and the graph are all written by the same pipeline
whose output they describe, so the whole set is self-consistent by
construction and silent about everything else. `served_junk` reads the one
list written by something other than the pipeline.

### A claim the tree can contradict need not contain a digit

2026-12-25. The 12-19 report left a named task: sweep llms.txt, llms-full.txt,
robots.txt's comment block and 404.html for "every sentence containing a
digit" and ask of each whether the tree can contradict it. The sweep was
written and run, and the first thing it proved was that its own criterion was
too narrow.

The two claims that report had already identified by hand - that the build
logs are "not linked from any page", and that "the full list is in llms.txt
under Markdown versions" - **contain no digit**. Neither would ever have
surfaced in a digit sweep. Both are fully contradictable: one editorial link
from a dispatch to a report falsifies the first, one md twin missing from that
section falsifies the second.

So the axis is not the digit. It is whether the tree can disagree. A digit is
a useful *hint* that a sentence is making a checkable claim, and it found the
question-index claim (`All 631 questions these 118 dispatches answer`, a third
corpus claim sitting one line below the two the 12-19 pass held, same shape).
But quantifiers do the same work and leave no trace a regex can find: "every",
"all", "no", "the full list", "not linked from any".

Four such claims are now read and counted, and the count is the point: the
coverage note drops from `4 of 4` to `2 of 4` when two sentences are deleted,
and nothing fails, which is the 12-05 counting rule doing exactly what it is
for. All four were **true** when measured this pass. The one false claim found
was in robots.txt's own header comment, which had said since 10-21 that
`_qa_tmp/` and `_to_delete/` were "no longer in the served commit" - and 254
files under those prefixes are in it. Same shape as the 10-24 correction at the
top of this file: a comment about what is published, wrong, and read by later
runs as fact.

### A claim about the repository cannot be green on a copy

2026-12-25, and it is the plantbed rule meeting its first real limit. The
12-14 rule says plants belong on a copy outside the mounted folder, and that
the checker "runs there unchanged apart from `publish_state`, which correctly
reports that a copy is not a git work tree". That exception is no longer
single.

`robots_comment_served_claim` reads a count of tracked files out of robots.txt
and checks it against `git ls-files`. On the bed, with a fresh `git init` over
a 25 MB extract, the honest answer is 1 rather than 254, so the check fires -
correctly, on a true statement about the bed. The same is true of
`served_junk`: on the bed it reported its own scratch copies as reachable junk,
which was right, and nothing to do with the tree.

The bed is still the right place to plant. What changes is what a green bed
means: **a check that reads the repository is verified on the bed for its
mechanism and only on the tree for its verdict.** The way to tell the two apart
is whether the check's universe comes from the files or from git. The three
plants that mattered here were run on the bed and the arithmetic they prove -
longest-match against 40 groups, per-group coverage, the note/fail split on a
dirty tree - is identical either side.
