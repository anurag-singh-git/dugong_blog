# SEO/GEO pass, 2026-12-15

Lock taken 10:32 UTC against a released `qa-2026-12-14` lock, released at the
end of this file. The publishing run had written the tree until 10:27, three
minutes before this pass opened it, so the tree was polled until it held still
before anything was measured, which is the 11-24 rule. Derived files were
byte-identical across a 95-second interval and the page count did not move.

Newest `*.html` mtime at arrival `1797330426`
(`how-to-stop-multiple-shipping-confirmation-emails-on-shopify.html`), and the
same at exit, so **no second writer was in the tree during this pass**. That is
the 12-14 interim measure being followed rather than recorded.

Arrival and exit header lines are identical:

```
seo-check: 128 rendered pages, 82 redirect stubs, 115 dispatches, 127 sitemap URLs, 115 feed items
```

Arrival: **PASS**, every invariant holds. Exit: **PASS**, every invariant
holds, with two new categories and one new coverage note.

## Part 1 - What this pass found

### 1. The publisher had no legal name, and no edge to its own authors

Both findings sit on the single canonical `#organization` definition, and
neither had been read by anything. The pass began by dumping the node rather
than counting it, which is what the 12-14 report recommended for an item that
has carried the same description for several passes.

**`legalName` was absent.** The node named the publisher `"Dugong"`. Meanwhile
**127 of the 128 rendered pages** print `(c) 2026 Dugong AI Inc.` in their own
footer, and dugong.live's footer reads the same. So the one node an answer
engine attributes a citation to carried a brand name and no legal entity, while
the string it needed was in the visible page on 127 of them. Nothing new is
published by fixing it: the value is one the site already asserts 127 times.

**`employee` was absent, so `worksFor` was never reciprocated.** Measured
across all 128 pages, `#priya-singh` declares `worksFor` the organization on
**116** of them and `#aanya-rao` on **3**, and the Organization named neither
back: no `employee`, no `founder`, no `member`. A consumer merging on `@id`
could reach the publisher from any of 119 author references and could not get
from the publisher to a single author.

That is the fifth instance of one shape in this file: the article and its
`HowTo` before 10-18, the guides and their dispatches before 11-04, the part
nodes before 11-18, the Blog and the WebSite before 12-14. **Adjacency in a
`@graph` asserts no relationship; the edge has to be written.**

The node structure, measured because the first version of the check guessed it
wrong: **463 bare `@id` references, 126 partial restatements holding exactly
(logo, name, url), and one full definition** carrying
(description, knowsAbout, logo, name, sameAs, url), on index.html. The 126
partial restatements are correct JSON-LD and deliberately partial, which is the
11-19 rule, so `legalName` and `employee` belong on the canonical node alone -
the same placement the 12-08 pass chose for the `encoding` block on `#website`.

### 2. A check that read the raw file let the graph vouch for itself

`organization_legalname_not_visible` exists to assert the legal name is a
string a reader is shown and not only one the graph asserts. Its first version
read the raw bytes, and **the JSON-LD block it was checking is inside those
bytes**, so the property satisfied its own visibility test and the check could
not fail. Planted by stripping the footer string from all 127 pages while
leaving `legalName` at the exact constant: nothing fired. Reading
`visible_text()` instead, the same plant fires while index.html's raw bytes
still contain the string, which is the proof that it now reads the page. The
11-04 self-vouching lesson in a new place, and written up in the README.

### 3. A regex escape did not survive being written by a generator

The word-boundary escape in that check reached `seo-check.py` as a **literal
backspace byte** (0x08). The pattern then matched nothing and the check fired
on a correct tree, which reads exactly like a defect in the site rather than in
the instrument. Found with `cat -A`, where the byte renders `^H` and is
invisible in every other reading of the file. The bound is now a pair of
lookarounds over `[a-z0-9]`, the only characters `folded()` can emit, so the
pattern contains no backslash and cannot be mangled on the way to disk. A
control-byte grep is now the last step of the install.

## Part 2 - What was changed

`_tools/seo-2026-12-15/01-ground-organization.py`, on `index.html`:

- `"legalName": "Dugong AI Inc."` on `#organization`
- `"employee": [{"@id": ...#priya-singh}, {"@id": ...#aanya-rao}]`

Nine lines, all inside the `ld+json` block. **Visible text is byte-identical
and all markup outside the `ld+json` is byte-identical**, so no rendered sweep
was needed and none was run. Idempotent by an explicit per-edit marker rather
than a `new in h` test, which is the 11-24 lesson for an edit that inserts
siblings; three consecutive runs report 1, 0, 0.

`_tools/seo-2026-12-15/02-add-organization-checks.py`, on `seo-check.py`, four
invariants, installed **in the same pass as the edit** because the publishing
run's throwaway builder retypes each `<head>` from a literal and an invariant
is the only thing on this site that makes a head-level change stick (11-29):

```
organization_without_legalname      the canonical node carries it, and correctly
organization_legalname_not_visible  the page says the same string
worksfor_not_reciprocated           every worksFor is named back
organization_employee_unresolved    every employee ref is a defined Person
```

New coverage note, printed rather than inferred, per the 12-05 counting rule:

```
note: publisher identity: https://blog.dugong.live/#organization carries
      legalName 'Dugong AI Inc.', visible on 127 of 128 rendered pages
```

### Planted on a copy, every branch, with the negative case

All work was built and tested in `$HOME/plantbed`, a 24 MB copy **outside the
mounted folder**, which is the 12-14 rule: a `finally` cannot survive the
device shell's `SIGKILL`, and two passes five days apart left a plant live in
the tree for exactly that reason. **Nothing was ever planted in the tree.** The
copy reproduced the real tree's header line and PASS before anything was
changed, so it is a faithful bed.

Six branches, planted in batches of two to stay inside the shell's time limit,
each asserted against the FAIL **category header** rather than a bare substring
because a key name can also appear in a note (12-08):

```
legalname_absent      FIRES   organization_without_legalname
legalname_wrong       FIRES   organization_without_legalname
canon_ambiguous       FIRES   organization_without_legalname
worksfor_dropped      FIRES   worksfor_not_reciprocated
employee_unresolved   FIRES   organization_employee_unresolved
footer_stripped       FIRES   organization_legalname_not_visible
```

Negative case: the copy is green after every plant was restored, and each
restore was asserted. Two of the six were silent on their first run and both
were instrument defects rather than check defects, written up as Part 1 items
2 and 3 - which is the 11-25 rule arriving at the opposite answer from usual,
and worth saying so: this time the plant was right and the check was wrong.

### Checked this pass and clean, so a later pass can spend its hour elsewhere

- **The 82 redirect stubs.** All 82 carry an instant `meta refresh`, a
  `rel=canonical` to the target, `robots: noindex`, a JS `location.replace`
  and a crawlable anchor fallback. Nothing to do; this is textbook and is not
  a defect class on this site.
- **`WebSite.potentialAction`** is absent on all 128 pages and should stay
  absent: the site is static and has no search endpoint, so a `SearchAction`
  would be a false claim. Recorded so a later pass does not add one by reflex.
- **`HowTo`** already carries `totalTime`, `image`, `author`, `publisher`,
  `about`, both dates, `isPartOf` and a `url` naming `#playbook`;
  **`BlogPosting`** already carries `abstract`, `articleSection`, `keywords`,
  `wordCount`, `timeRequired`, `isAccessibleForFree`, `speakable`, `citation`
  and `hasPart`. There is no cheap missing field here.

## Part 3 - For you

**1. Nothing is live, and it is now eleven days.** This is still the largest
SEO/GEO problem on the site by a wide margin and the only item here that needs
you rather than a pass. `publish_state` reads **146 reader-facing files not
committed, 14 of them never tracked**, against HEAD `7fd1f48` of **2026-12-05**.
Verified against the live domain this pass: `blog.dugong.live/sitemap.xml`
serves **120 URLs with a newest `lastmod` of 2026-12-04**, against 127 and
2026-12-15 in this tree.

What a crawler cannot see today: **seven finished dispatches** published 12-09
through 12-15, the 222 internal links restored on 12-07, the two
`rel="alternate"` links and the `encoding` block that are the only markup on
this site naming `llms.txt` and `llms-full.txt`, the 126-page Blog-to-WebSite
edge written on 12-14, and the publisher identity written today. `git rev-list
--count origin/main..HEAD` is 0, so this is not a forgotten push; it is eleven
days of work that was never committed at all.

No autonomous run has ever committed or pushed here, by deliberate precedent,
and this one did not either. **Four of the last five passes have now closed on
this same item, and the backlog has roughly doubled since the 12-08 pass first
raised it.** Everything else in this report is worth less than resolving it,
and the edges written today are worth exactly nothing until a crawler can see
them. You were sent a notification about this at the top of the pass.

**2. `Organization.sameAs` is blocked on a fact about the world, not on
effort.** Twelve reports have carried it as the top GEO item after the backlog.
This pass had web search and looked: there is **no Wikidata item, no
company-directory entry and no social profile for this Dugong**, and
dugong.live's own homepage publishes none - its only outbound links are the
blog and the app. The three "Dugong AI" hits that do exist are a Guangzhou
medical-software company, and asserting one would merge this publisher with it,
which is worse than the status quo. The full table is in the README so the
next pass does not repeat the search. **Unblocking it is one action by you:
name or create a LinkedIn company page, a Crunchbase profile or a Wikidata
item, and a pass can ground it in minutes.** `legalName` was the half of
publisher identity that needed nothing from outside, and it is done.

**3. All 128 pages share one `og:image`.** Every social card and link preview
on the site is the same `og-image.png`. Measured, not fixed: per-page cards
mean generating and checking 128 images against the stated `og:image:width`
and `og:image:height`, which is a content and design decision rather than a
drift, and not one to make unattended. Flagged because it is the largest
remaining presentation gap once the backlog clears.

**4. The New Year failures are 17 days out**, unchanged from 12-14.
`copyright_year_stale` and `masthead_year_stale` go red at 00:00 on
2027-01-01, on 202 pages and in `feed.xml` simultaneously. The copyright half
is one sed. The masthead half still needs the decision nothing on the site
records: whether January is **Vol. 05 or Vol. 01**. `ticker_month` recurs on
the same date.

**5. The publishing run still does not take the lock**, thirteenth ask. It is
the only writer that touches every file and the only one outside the protocol.
This pass was lucky: the run finished three minutes before it started.

**6. The newsletter form still claims a subscription that never happens**,
seventeenth pass.

## Note for the next run

**Dump the node, do not count it.** The 12-14 report recommended this and it
produced both of today's findings in one command. `Organization.sameAs` has
been described accurately for twelve passes while `legalName` and `employee`
sat absent beside it, unmentioned, because every report read the one property
it already knew about.

**Two of six plants were silent, and both times the check was wrong rather
than the plant.** The 11-25 rule says suspect the check before the plant and
the 12-04 rule says assert the plant landed first. Both were followed, the
plant was confirmed landed in each case, and the check was at fault in each
case. The rule still holds; it is the assertion order that earned its place.

**Grep a generated patch for control bytes.** Part 1 item 3. One command, and
the failure it catches presents as a defect in the site.
