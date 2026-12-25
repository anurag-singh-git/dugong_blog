#!/usr/bin/env python3
"""Record today's invariants and lessons in _tools/README.md.

Anchored and idempotent, and applied after qa-2026-12-08 released the lock, so
it lands on top of that pass's own README edit rather than over it.
"""
import sys

PATH = "_tools/README.md"
text = open(PATH, encoding="utf-8").read()
before = text
did = []

ROWS = """| the site's own HTML names llms.txt and llms-full.txt (`llms_rendition_unadvertised`, `llms_rendition_untyped`, `llms_rendition_not_in_graph`, `llms_rendition_id_drift`, `llms_rendition_format`, `llms_rendition_undescribed`, `llms_rendition_not_a_node`, `llms_rendition_missing`) | Added 2026-12-08, and it is the largest GEO gap this file has recorded. All 112 dispatches advertise their own Markdown twin and have since the twins were written. The two **site-level** renditions the whole architecture rests on were named in **no page's markup at all**: not the homepage, which is the crawl entry point and carries the `WebSite` and `Blog` nodes, and not one dispatch. The only route from this site's HTML to either file was **one sentence on `404.html`**, the page the site asks crawlers not to index. Everywhere else they appear is a place nothing parses as a directive: four `#` comment lines in robots.txt, whose 40 user-agent groups otherwise allow every major answer-engine crawler by name and say the allowance is deliberate, and llms.txt's own header, which you must already have found the file to read. So the site invited the crawlers and published the address of the good stuff in a comment. Checked on `index.html` alone and deliberately: `rel="alternate"` on a dispatch would claim llms.txt is an alternate rendition of *that dispatch*, which is false, and on `index.html`, whose canonical url is the site root, it is exactly true. The `encoding` half sits on the canonical `WebSite` node for the 11-19 reason, that the 112 restatements of `#website` are deliberately partial and a site-level node's canonical definition lives on the page its own `url` names; a consumer that merges on `@id` reaches it from any dispatch. Each `MediaObject`'s `@id` is its `contentUrl`, the identity rule every citation has followed since 11-21, so no new address is published. The `.short-answer` defect of 10-31 with the halves swapped: there the markup shipped and nothing described it, here the rendition shipped, three passes improved it, and no page ever said it exists |
| a `color` or `background` declaration is read with its `!important` flag (`pill_label_contrast` coverage, `pill_label_colour_unreadable`) | Added 2026-12-08. An AST probe counted every `continue` in this file against the real tree. `pill_label_contrast` looks at **6,178** background-and-colour pairings and its note reported **4,658 "considered"**; the gap of 1,520 was skipped in silence, **992 because the `color` ended in `!important`**, which `_flat_rgb` returned `None` for, plus 280 gradient fills and 248 `background: none`. An `!important` declaration is the one that wins the cascade, so the check was blind to **exactly the rules most certain to apply**: `.btn-primary`, `.nav-cta`, `.btn-ghost` and `.cta-band .btn-primary`, on all 124 pages that carry a button. All 992 are clean, 15.85:1 to 18.91:1, so this is a blind spot and not a live defect, and it is worth the same as one: a restyle of the site's primary button was one flag away from being unmeasurable. `glyph()` (12-04) closed the class where a check matched one spelling of a character and `tag_open()` (12-07) one spelling of a tag; this is the third register, **a check that parses a CSS value must read the declaration, flag and all**. Fixed in `_flat_rgb` rather than in the check, so `text_token_contrast` and `control_border_contrast` stopped sharing the blind spot in the same edit. Evaluated pairings went 4,658 to **5,650** |
| `background: none` is a pairing, and a gradient is a pairing that is named rather than skipped | Added 2026-12-08, with the row above. `none` and `transparent` are not unreadable: they mean the label sits on whatever is behind the rule, which is the surface the check already iterates, so those **248** pairings are real and are now evaluated against the base. A `linear-gradient` cannot be flattened to one colour and those **280** are counted and named in the note instead of skipped, which is the 12-05 lesson and an expensive one: axe reported `color-contrast` **incomplete** on all 109 pages, reason "background color could not be determined due to a background gradient", every sweep walked past it, and 444 runs of 12px metadata sat between 4.27:1 and 4.50:1 behind that silence. An ink this parser cannot read now fails outright, with one carve-out found by testing rather than by reading: the cascade keywords. `.article-body pre code` is `background: none; color: inherit` on 113 pages and is correct, because the rule declares no new ink and the rule that sets the colour is the one with a pairing to check. The first version of the edit failed all 113 |
| a dispatch's Markdown alternate points at its own rendition (`markdown_alternate_wrong_href`, `markdown_alternate_coverage`) | Added 2026-12-08. `markdown_alternate_missing` has only ever asserted that the string `type="text/markdown"` appears **somewhere on the page**, so a dispatch carrying another dispatch's Markdown url would have passed it since the twins were written. All 112 hrefs are correct and **nothing had ever read one**. The check now reads the href and counts the dispatches it read, which is the 12-05 counting rule applied to a check that was green for the wrong reason |

"""

ANCHOR = "\n### A writer that is not idempotent fails on its second run, not its first"
if "llms_rendition_unadvertised" in text:
    did.append("table rows already present")
elif ANCHOR not in text:
    sys.exit("FAIL: could not find the end of the invariant table; re-anchor")
else:
    text = text.replace(ANCHOR, "\n" + ROWS + ANCHOR.lstrip("\n"), 1)
    did.append("4 invariant rows")

LESSONS = '''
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

'''

L_ANCHOR = "\n### A legibility floor stops wherever its media query stops"
if "A green check has read something" in text:
    did.append("lessons already present")
elif L_ANCHOR not in text:
    sys.exit("FAIL: could not find the lesson anchor; re-anchor")
else:
    text = text.replace(L_ANCHOR, "\n" + LESSONS.strip("\n") + "\n" + L_ANCHOR, 1)
    did.append("3 lesson sections")

SECTION = '''## skip-probe.py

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

As of 2026-12-08 it reports **81 of 173 sites firing and 92 never firing**,
and the 92 are unexamined.

'''

S_ANCHOR = "## wikidata-entities-2026-11-23.txt"
if "## skip-probe.py" in text:
    did.append("skip-probe section already present")
elif S_ANCHOR not in text:
    sys.exit("FAIL: could not find the section anchor; re-anchor")
else:
    text = text.replace(S_ANCHOR, SECTION + S_ANCHOR, 1)
    did.append("skip-probe.py section")

if text != before:
    open(PATH, "w", encoding="utf-8").write(text)
print("04-readme: " + "; ".join(did))
