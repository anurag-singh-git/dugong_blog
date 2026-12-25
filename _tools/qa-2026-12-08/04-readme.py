#!/usr/bin/env python3
"""Records the 2026-12-08 pass in _tools/README.md. Idempotent by marker."""
import sys

TARGET = "_tools/README.md"
MARKER = "### A tree that passes every invariant is not therefore a tree anyone is reading"

ROW_ANCHOR = "| llms-full.txt's dropped-link note distinguishes a citation carried in the segment's `Sources:` list from one the rendition has lost (`llms_full_link_stripped`, two notes) |"

ROW = """| whether the tree these invariants certify is the tree a reader is served (`publish_state`, a note) | Added 2026-12-08 (QA pass). The checker was green on 125 rendered pages and 112 dispatches while `blog.dugong.live` served 120 sitemap URLs whose newest `lastmod` was 2026-12-04. **Four dispatches, one per day from 12-05 to 12-08, had been written, wired into every rendition, certified by every check in this table and never committed**, along with the 12-07 contrast fixes and two new invariants. `origin/main` equalled `HEAD`, so nothing was even waiting to be pushed. It is emitted as a note rather than a failure because whether to publish is the owner's call and a checker that goes red inside an unattended publishing run is the worse failure; promote it to `fail()` once the pipeline is known to tolerate a non-zero exit. All seven branches were planted and watched to fire, the negative case included |
"""

LESSONS = '''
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
'''

src = open(TARGET, encoding="utf-8").read()
if MARKER in src:
    print("already applied, nothing to do")
    sys.exit(0)
assert src.count(ROW_ANCHOR) == 1, "table anchor is not unique"
i = src.index(ROW_ANCHOR)
end = src.index("\n", i) + 1
src = src[:end] + ROW + src[end:]
src = src.rstrip("\n") + "\n" + LESSONS
open(TARGET, "w", encoding="utf-8").write(src)
print("applied: table row + three sections")
