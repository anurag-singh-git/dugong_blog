# SEO/GEO pass, 2026-12-08

`seo-check.py` was green on arrival and green on exit:

```
arrival 11:34   125 rendered pages, 82 redirect stubs, 112 dispatches, 124 sitemap URLs, 112 feed items
                PASS - every invariant holds
                note: 4658 background+colour rule pairings considered for pill_label_contrast
exit    11:49   125 rendered pages, 82 redirect stubs, 112 dispatches, 124 sitemap URLs, 112 feed items
                PASS - every invariant holds
                note: 5650 background+colour rule pairings considered for pill_label_contrast
                note: 528 pairings were not evaluated: 280 gradient fill, 248 cascade keyword, 0 unreadable surface
```

Both PASSes are true. The difference between those two notes is this pass:
**992 pairings that the contrast check had never once evaluated, behind a note
that called 4,658 of them "considered".** 5,650 plus 528 is 6,178, which is
what the check looks at, and that total had never been printed.

The headline finding is not in the checker, though. It is that **the two
renditions this site's entire GEO architecture rests on were named in no
page's HTML at all.**

## Part 1 - What this pass found

### 1. llms.txt and llms-full.txt were reachable only by guessing

Every dispatch advertises its own Markdown twin, and has since the twins were
written: 112 of 112 carry
`<link rel="alternate" type="text/markdown" href="/md/<slug>.md">`, and this
pass checked all 112 hrefs for the first time (see item 4). That is the
per-page rendition, and it is wired correctly.

The two **site-level** renditions were not wired at all. `llms.txt` is the
file an answer engine reads first. Three passes have extended it: entity
identifiers on 11-17, section anchors on 11-19, source citations on 11-21,
each one adding a paragraph telling a model how to address any section, entity
or cited document on the site directly. `llms-full.txt` carries the complete
text of all 112 dispatches.

Nothing in this site's markup named either file. Not the homepage, which is
the crawl entry point and the page that carries the `WebSite` and `Blog`
nodes. Not one dispatch. The only route from this site's HTML to either
rendition was **one sentence on `404.html`**, at line 195, which is the page
the site asks crawlers not to index and the page a reader reaches by mistake.

Everywhere else the files appear is a place nothing parses as a directive:
four `#` comment lines in robots.txt, and llms.txt's own header, which you
have to have found the file to read. robots.txt is otherwise exemplary here,
40 user-agent groups, every major answer-engine crawler allowed by name, with
a comment saying the allowance is deliberate and why. The site invited the
crawlers and then published the address of the good stuff in a comment.

This is the `.short-answer` defect of 2026-10-31 with the halves swapped.
There the markup shipped and no stylesheet rule ever described it, so every
machine was told the block was the liftable answer while the reader saw
ordinary prose. Here the rendition shipped, three passes improved it, and no
page ever told a crawler it exists.

### 2. A declaration's flag is a checker outage

An AST probe counted every `continue` in `seo-check.py` against the real tree.
`pill_label_contrast` looks at 6,178 background-and-colour pairings. Its note
reported 4,658 "considered", and the gap of 1,520 was skipped in silence:

| skipped because | pairings |
|---|---|
| the `color` ends in `!important`, which `_flat_rgb` cannot parse | 992 |
| the background is a `linear-gradient` | 280 |
| the background is `none` | 248 |

The 992 are the interesting ones. An `!important` declaration is the one that
wins the cascade, so **the check was blind to exactly the rules most certain
to apply**: `.btn-primary`, `.nav-cta`, `.btn-ghost` and `.cta-band
.btn-primary`, as `color: #11110e !important` on 496, `var(--text) !important`
on 248 and `#fff !important` on 248.

All 992 are clean, 15.85:1 to 18.91:1, so this is a blind spot and not a live
defect. It is worth the same as a live defect anyway, because a restyle of the
site's primary button is one `!important` away from being unmeasurable, and
that is a rule on all 124 pages that have a button.

This is `glyph()` (12-04) and `tag_open()` (12-07) in a third register. Those
two closed the class where a check matched one spelling of a character and one
spelling of a tag. This one is: **a check that parses a CSS value must read the
declaration, flag and all.** The fix is in `_flat_rgb` rather than in the
check, so `text_token_contrast` and `control_border_contrast` stopped sharing
the blind spot in the same edit.

### 3. `background: none` is a pairing, and a gradient is a pairing nobody read

`none` and `transparent` do not mean unreadable. They mean the label sits on
whatever is behind the rule, which is the surface the check is already
iterating, so those 248 pairings are real and are now evaluated against the
base. That is most of why the evaluated count rose by more than 992.

A `linear-gradient` genuinely cannot be flattened to one colour, and those 280
are now **counted and named in a note** instead of skipped. That is the 12-05
lesson, which was expensive: axe reported `color-contrast` **incomplete** on
every page of this site, 109 times, reason "background color could not be
determined due to a background gradient", every sweep walked past it, and 444
runs of 12px metadata sat between 4.27:1 and 4.50:1 behind that silence. An
unevaluated pairing has to be visible.

An ink this parser cannot read now fails outright as
`pill_label_colour_unreadable`, with one carve-out found by testing: the
cascade keywords. `.article-body pre code` is `background: none; color:
inherit` on 113 pages and is correct, because the rule declares no new ink and
the rule that sets the colour is the one with a pairing to check. The first
version of this edit failed all 113.

### 4. Three checks were weaker than the table said, and three were not

`markdown_alternate_missing` has only ever asserted that the string
`type="text/markdown"` appears **somewhere on the page**. A dispatch carrying
another dispatch's Markdown url would have passed it since the twins were
written. All 112 hrefs are correct; nothing had ever read one. It now reads the
href and counts the dispatches it read.

Three others looked wrong and were not, which is worth recording because the
first reading of the probe's output got them wrong. `guide_card_count`,
`index_date_vs_newest_member` and `llms_author_expertise_mismatch` have skip
counts of 117, 113 and 123, and each looked like a check walking past its
candidates. Each is reading its full set: 8 topic guides, 12 index pages and 2
authors respectively. The arithmetic was done against 124 rendered pages when
there are 125. **A probe's output is evidence, not a finding.**

## Part 2 - What was changed

Two files, and the second is the checker.

**`index.html`**, by `_tools/seo-2026-12-08/01-advertise-renditions.py`:

1. Two `<link rel="alternate" type="text/markdown">` elements in the head,
   beside the RSS alternate that has been there since the page was written,
   one for `/llms.txt` and one for `/llms-full.txt`.

2. `encoding` on the canonical `WebSite` node, two `MediaObject` nodes, each
   carrying `@id`, `contentUrl`, `encodingFormat: text/markdown`, `name` and a
   `description` saying which of the two renditions it is. `@id` is the url,
   which is the identity rule every citation has followed since 11-21, so no
   new address is published.

**One file and not 125, deliberately.** `rel="alternate"` on a dispatch would
be a claim that llms.txt is an alternate rendition of *that dispatch*, which
is false. On `index.html`, whose canonical url is the site root, it is exactly
true. The `encoding` half sits on the canonical node for the 11-19 reason: the
112 dispatches each carry a deliberately partial restatement of `#website`
holding `@type`, `@id`, `name` and `url`, and a site-level node's canonical
definition lives on the page its own `url` names. A consumer that merges on
`@id`, which is the whole argument of the 11-17 pass, reaches it from any
dispatch on the site.

**`_tools/seo-check.py`**, by `02-patch-checker.py`, as anchored idempotent
edits rather than a new copy of the file, for the reason in Part 3 item 0:

- `_flat_rgb` strips a trailing `!important`.
- `none` and `transparent` evaluate against the base; gradients are counted
  and named; an unreadable ink fails; cascade keywords declare no pairing.
- `_pill_seen` carries five slots and the note prints each cause separately.
- `markdown_alternate_missing` reads the href;
  `markdown_alternate_wrong_href` and `markdown_alternate_coverage` are new.
- Eight `llms_rendition_*` keys hold item 1: both links present, both typed,
  both named in `encoding`, each entry a node whose `@id` is its `contentUrl`,
  with a Markdown `encodingFormat` and a description, and both files actually
  in the tree.

**`_tools/skip-probe.py`** is new and is the instrument that found item 2.
`python3 _tools/skip-probe.py --top 20` prints how many times each `continue`
in the checker actually fired; `--cold` lists the ones that never did. It
rewrites the checker's AST in memory and writes nothing. The 12-07 report
closed by saying the two checks repaired that day print their coverage and
nothing else in the file does. That is still true of the file, and this is the
cheaper answer: 173 skip sites cannot each be instrumented by hand, but they
can all be counted in one command. Today it reports 81 of 173 firing.

### Every change was planted and asserted, both ways

Nine defects planted in the tree, one at a time, each restored after. All nine
fire. `03-plant-tests.py` is checked in and takes a batch argument, because
nine checker runs at 32 seconds each overran the shell limit on the first
attempt, which killed the process between planting and restoring and left a
planted defect behind. It was in a scratch copy, which is why that cost
nothing.

The two that matter were then run **against yesterday's checker**, and both
are silent on it:

| plant | yesterday | today |
|---|---|---|
| a label at 1.5:1 whose `color` carries `!important` | silent | `pill_label_contrast` |
| a `color-mix()` ink on a tag pill | silent | `pill_label_colour_unreadable` |

That is the proof the blind spot was real and is closed, and it is the only
form of evidence the 2026-11-16 lesson accepts.

**The harness had the defect its checks exist to catch.** The first version
asserted `expect in output`, and `pill_label_contrast` also appears in the
checker's own coverage note, so the planted defect was reported as caught
while running against a checker that could not see it. One substring away from
a false pass written into this report. It now matches the FAIL category
header.

## Part 3 - For you

**0. Two passes ran concurrently again, and this time the protocol worked.**
`qa-2026-12-08` took the lock at 10:49 and released it at 11:24. This pass
opened at 11:02, read `pass=qa-2026-12-08 status=running
note=measuring-no-site-writes-yet`, and **waited**, building and testing
everything on a scratch copy of the tree outside the repository until the lock
cleared. The `note=` field is what made that cheap rather than a guess: at
11:12 it changed to `writing-checker-only-no-page-writes`, which said exactly
the thing this pass needed to know, because the checker is the one file both
passes wanted. That is the 11-29 recommendation working as designed. It is
also why the checker changes here are an anchored patch over the live file
rather than a copy of it: the 11-16 collision lost a checker patch to a
mid-pass rollback while the site writers' output survived, and this README
then described a checker that did not exist for twelve days. Today's patch
applied cleanly on top of the QA pass's own new `publish_state` check.

**1. Nothing here is live, and that is now 137 files deep.** The QA pass added
a `publish_state` note this morning and it reads: 137 reader-facing files not
committed, 8 of them never tracked, against HEAD `7fd1f48` of 2026-12-05.
Today's work adds `index.html` to that. **The two links and the `encoding`
block do nothing for the site until it ships**, and neither do the eight new
invariants, because the live domain is still serving a tree from three days
ago. No autonomous run has ever committed or pushed here, by deliberate
precedent, and this one did not either.

**2. The `#website` node is absent from 12 of the 125 rendered pages**, and
they are not a random 12: `404.html`, both author archives, the question index
and all eight topic guides. The 112 dispatches carry it. So the 11 indexable
index pages assert no membership of the site as a `WebSite` at all, and they
are the pages a crawler reaches first from the sitemap. This pass did not
touch it: adding `#website` to 11 pages' graphs brings them inside
`node_definition_conflict` and `node_list_conflict`, which is a real change
with real cross-check consequences and wants a pass of its own. It is the
largest structural gap left in the graph.

**3. Items 1 to 13 of the 12-04 report, 1 to 6 of the 12-05 report and 0 to 7
of the 12-07 report.** By exception, what moved:

- **The archive-grid step is back.** The 12-07 report's item 0 predicted that
  Nº 158 would land in zero grids. It did not:
  `_tools/dispatch-2026-12-08/06-extend-archive-grids.py` was carried into
  today's publishing run and `readnext_archive_stale` is green. The 12-07
  report asked for a diff of the dispatch script sets, which this pass did:
  12-05 dropped **two** steps, not one, `05-inbound-link.py` as well as the
  grid step, and 12-06 restored the first and 12-08 the second. The pipeline
  is whole today for the first time since 12-04.
- **The two New Year failures are now 24 days out**, `copyright_year_stale`
  and `masthead_year_stale`, and the masthead still needs the decision
  nothing on the site records: whether `VOL. 04 · 2026` becomes Vol. 05 or
  Vol. 01 in January.
- **The ticker month question** is unchanged and recurs on 2027-01-01.
- `Organization.sameAs` resolves nothing, the newsletter form still claims a
  subscription that never happened, and the homepage still says 154-plus
  dispatches published where 112 are. Fourteenth pass for all three.
- The READ NEXT card title convention, the CSS duplication, the `knowsAbout`
  grounding table, the keyword-list disagreement, `totalTime`, the font
  origin, `og:image` and the tracked `.pyc` are unchanged.

## Note for the next run

**The instrument is worth more than today's finding.** Every finding in this
file's last five reports has the same shape, and the shape is now named four
ways: a glyph the check could not match, a tag it could not parse, a page it
skipped, a declaration flag it could not read. Each was found by someone
asking what a green check had actually read. That question now has a command,
`_tools/skip-probe.py`, and the answer today is **81 of 173 skip sites fired
and 92 did not**. The 92 are unexamined. A `continue` that never fires is
usually a sound exemption; it is occasionally a check that cannot be reached
at all, which is the 11-16 failure in its purest form, and nobody has looked
at a single one of them.

**Run `--cold` and read them.** That is the highest-value hour left in the
checker, and it is the same sentence the 12-05 report wrote about the skip
sites it did not audit. That audit was worth 222 missing internal links and
two dead checks when 12-07 spent the hour.

**And one caution learned the hard way twice today.** A probe's output is
evidence, not a finding: three healthy checks were briefly written up as
defective because their skip counts were compared against the wrong page
total. And a test harness is code, so it has the defects code has. The plant
that proves a check works is itself a check, and the first version of today's
reported a pass it had not earned.
