#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Close the attribute-brittleness class in seo-check.py.

Two checks on this site matched a tag's exact opening form and read nothing
from the day a run added an attribute to that tag:

  `<section class="related">`      the 10-21 archive READ NEXT check, dead
                                   since 2026-11-18 when the accessibility
                                   pass added aria-labelledby. 0 of 111.
  `<h2>The short answer</h2>`      the 10-24 speakable/abstract check, dead
                                   since the heading gained an `id`. 0 of 124.

The first had a live defect behind it, on 74 pages. The second did not.

Three edits, each idempotent by explicit marker per the 11-24 lesson that an
edit appending next to an existing construct cannot be guarded by a
`new in text` test:

  1. a `tag_open()` helper, the structural twin of `glyph()` (named `tag_open`
     rather than `tag`, because `tag` is already a loop variable in `main()`)
  2. both checks moved onto it, each with a coverage assertion so that a
     third spelling fails loudly instead of going quiet
  3. the two playbook-free dispatches named in EXCEPTIONS, with a failing
     category for any other dispatch that loses its playbook
"""
import re, sys

PATH = "_tools/seo-check.py"
src = open(PATH, encoding="utf-8").read()
orig = src

MARK = "# ---- added 2026-12-07: tag(), coverage assertions, playbook exemptions"
if MARK in src:
    print("already applied")
    sys.exit(0)

# ----------------------------------------------------------------- 1. tag()
HELPER = '''

def tag_open(name, cls=None):
    """A pattern matching one tag's opening form whatever attributes it carries.

    Added 2026-12-07. `glyph()` closed the class where a check matched one
    spelling of a character. This closes the class underneath it, where a
    check matched one spelling of a *tag*. Two checks on this site were dead
    for the same reason: `<section class="related">` stopped matching on
    2026-11-18 when the accessibility pass added `aria-labelledby` to that
    tag on all 124 pages, and `<h2>The short answer</h2>` stopped matching
    when the heading gained an `id`. Neither said a word; both were a
    `continue` on a failed match, and the output of a check that skipped a
    page is byte-identical to the output of one that approved it.

    An attribute is added to a tag by any accessibility or anchor pass, so a
    check written against the bare form is one such pass from reading nothing.
    `cls` is matched as a whole word inside `class`, so `class="related"` and
    `class="related hub-grid"` both match and `class="related-grid"` does not.
    """
    if cls is None:
        return r"<%s\\b[^>]*>" % re.escape(name)
    return r'<%s\\b[^>]*\\bclass="[^"]*\\b%s\\b[^"]*"[^>]*>' % (
        re.escape(name), re.escape(cls))

'''
anchor = "\ndef heading_slug(inner_html):"
assert anchor in src, "heading_slug anchor missing"
src = src.replace(anchor, HELPER + "\ndef heading_slug(inner_html):", 1)

# ------------------------------------------------ 2a. archive READ NEXT grid
OLD_GRID = '''        text = read(name)
        start = text.find('<section class="related">')
        if start < 0:
            continue
        section = text[start:text.find("</section>", start)]'''
NEW_GRID = '''        text = read(name)
        # ---- added 2026-12-07: tag(), coverage assertions, playbook exemptions
        # Was `text.find('<section class="related">')`. The 11-18
        # accessibility pass added aria-labelledby to this tag on every page
        # and this check read 0 of 111 dispatches for the 19 days after, which
        # is how Nos 155, 156 and 157 came to sit in zero archive grids
        # against 34 to 75 for every other dispatch. A section that exists and
        # cannot be parsed is now a failure rather than a skip, per the 10-25
        # rule that a check reporting nothing because it found nothing to read
        # is the same as no check at all.
        _sec = re.search(tag_open("section", "related"), text)
        _readnext_seen[0] += 1
        if _sec is None:
            if 'class="related"' in text or "related-grid" in text:
                fail("readnext_section_unparseable",
                     f"{name}: has a READ NEXT grid this check cannot find; "
                     f"the archive-staleness check would skip it in silence")
            continue
        _readnext_seen[1] += 1
        start = _sec.start()
        section = text[start:text.find("</section>", start)]'''
assert OLD_GRID in src, "archive grid block not found verbatim"
src = src.replace(OLD_GRID, NEW_GRID, 1)

# declare the counter just before the loop
OLD_LOOP = '''    for name in rendered:
        # Topic guides, the author pages and the front page carry curated'''
NEW_LOOP = '''    _readnext_seen = [0, 0]   # considered, parsed - counted, not inferred
    for name in rendered:
        # Topic guides, the author pages and the front page carry curated'''
assert OLD_LOOP in src, "archive grid loop head not found"
src = src.replace(OLD_LOOP, NEW_LOOP, 1)

# ------------------------------------------------------- 2b. the short answer
OLD_SA = '''    for name in rendered:
        text = read(name)
        if "<h2>The short answer</h2>" not in text:
            continue
        i = text.find("<h2>The short answer</h2>")
        head = text[max(0, i - 200):i]'''
NEW_SA = '''    # Pattern widened 2026-12-07. Was the literal `<h2>The short answer</h2>`;
    # every page writes `<h2 id="h-the-short-answer">The short answer</h2>`,
    # so this check - the one the 10-24 pass added because the short answer is
    # the paragraph an answer engine is meant to lift whole - read 0 of 124
    # pages. Nothing was broken behind it, which is luck and is the argument
    # for the check. A page carrying a .short-answer container whose heading
    # this cannot find is now a failure.
    _shortans_seen = [0, 0]
    _SA_H2 = re.compile(tag_open("h2") + r"\\s*The short answer\\s*</h2>")
    for name in rendered:
        text = read(name)
        _shortans_seen[0] += 1
        _sa = _SA_H2.search(text)
        if _sa is None:
            if 'class="short-answer"' in text or 'id="short-answer"' in text:
                fail("short_answer_heading_unparseable",
                     f"{name}: carries a short-answer container and no "
                     f"heading this check can find, so the speakable and "
                     f"abstract assertions below would skip it in silence")
            continue
        _shortans_seen[1] += 1
        i = _sa.start()
        head = text[max(0, i - 200):i]'''
assert OLD_SA in src, "short answer block not found verbatim"
src = src.replace(OLD_SA, NEW_SA, 1)

# -------------------------------------------------- 3. playbook exemptions
OLD_PB = '''        block = re.search(r'<pre id="playbook"[^>]*>(.*?)</pre>', page, re.S)
        if not block:
            continue'''
NEW_PB = '''        block = re.search(r'<pre id="playbook"[^>]*>(.*?)</pre>', page, re.S)
        if not block:
            # Named 2026-12-07, following the 12-05 precedent for the lead
            # essay's three skips: an exemption that lives in a `continue`
            # is indistinguishable from a defect nobody checked. Two of the
            # 111 dispatches carry no playbook on purpose; any third one is
            # a dispatch that lost its playbook block.
            if name in posts and name not in EXCEPTIONS["playbook_exempt"]:
                fail("dispatch_without_playbook",
                     f"{name}: a dispatch with no <pre id=\\"playbook\\">, so "
                     f"the step-text and step-count checks skip it")
            continue'''
assert OLD_PB in src, "playbook block not found verbatim"
src = src.replace(OLD_PB, NEW_PB, 1)

OLD_EXC = '''    # 404.html is noindex by design and is intentionally not linked from
    # anywhere, so it is exempt from the orphan and sitemap checks.'''
NEW_EXC = '''    # The two dispatches that carry no `<pre id="playbook">` on purpose: the
    # lead essay, which is an essay and not a how-to, and the pillar page,
    # which is an index of the playbooks rather than one of them. Named
    # 2026-12-07; before that both relied on a bare `continue`.
    "playbook_exempt": {"the-death-of-the-drag-and-drop-builder.html",
                        "best-shopify-automations-to-set-up.html"},
    # 404.html is noindex by design and is intentionally not linked from
    # anywhere, so it is exempt from the orphan and sitemap checks.'''
assert OLD_EXC in src, "EXCEPTIONS anchor not found"
src = src.replace(OLD_EXC, NEW_EXC, 1)

# ----------------------------------------------- coverage lines in the report
OLD_REPORT = '''    # --------------------------------------------------------------- report'''
NEW_REPORT = '''    # Coverage, counted rather than inferred. The 12-05 lesson is that a
    # widened check that reads everything and a check that still reads nothing
    # print the same line, so the two checks repaired on 12-07 say how many
    # pages they actually read.
    if _readnext_seen[1] < _readnext_seen[0] and _readnext_seen[1] == 0:
        fail("readnext_section_unparseable",
             "the READ NEXT check parsed 0 of %d candidate pages"
             % _readnext_seen[0])
    if _shortans_seen[1] == 0:
        fail("short_answer_heading_unparseable",
             "the short-answer check parsed 0 of %d pages"
             % _shortans_seen[0])

    # --------------------------------------------------------------- report'''
assert OLD_REPORT in src, "report anchor not found"
src = src.replace(OLD_REPORT, NEW_REPORT, 1)

open(PATH, "w", encoding="utf-8").write(src)
print("seo-check.py: %+d chars" % (len(src) - len(orig)))
