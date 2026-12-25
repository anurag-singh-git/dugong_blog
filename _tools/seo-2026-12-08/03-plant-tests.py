#!/usr/bin/env python3
"""Plant each defect this pass's checks exist to catch, and assert it fires.

2026-11-16: "a report that says a check was added is not evidence that it runs.
Run it against a planted defect, in the tree, at the end of the pass." Every
check added today is planted here, one at a time, and the tree is restored
after each. A plant that does not fire is a check that does not exist.

The last case is the one that matters most: a low-contrast label whose `color`
carries `!important`. Before today's `_flat_rgb` edit that rule was skipped in
silence, so the plant would have fired nothing at all.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHECKER = "_tools/seo-check.py"


def run():
    out = subprocess.run([sys.executable, CHECKER, "--quiet"],
                         capture_output=True, text=True)
    return out.stdout + out.stderr


def plant(path, edit, expect, label):
    original = open(path, encoding="utf-8").read()
    changed = edit(original)
    if changed == original:
        print("  SKIP  %-38s (plant did not change the file)" % label)
        return False
    open(path, "w", encoding="utf-8").write(changed)
    try:
        output = run()
    finally:
        open(path, "w", encoding="utf-8").write(original)
    # Match the FAIL category header, not the bare key. `pill_label_contrast`
    # also appears in this checker's own coverage note, so a substring test
    # reported the planted defect as caught while running against yesterday's
    # checker, which could not see it. The harness had the defect the checks
    # exist to catch: a pattern loose enough to match the wrong thing.
    fired = ("\n  %s (" % expect) in output
    print("  %s  %-38s expects %s" % ("FIRES" if fired else "SILENT", label, expect))
    return fired


results = []
ONLY = [int(a) for a in sys.argv[1:]] or None
_n = [0]


def plant_if(*args, **kw):
    """Run a plant only when it is in the selected batch.

    Each plant costs a full checker run, about 32 seconds, and nine of them
    overran the device shell's limit on the first attempt, which killed the
    process between planting and restoring and left a planted defect in the
    scratch tree. Batching keeps every run inside the limit so the restore
    always happens.
    """
    _n[0] += 1
    if ONLY is not None and _n[0] not in ONLY:
        return True
    print(" [%d]" % _n[0], end="")
    return plant(*args, **kw)

# --- the two head links -----------------------------------------------------
results.append(plant_if(
    "index.html",
    lambda t: t.replace(
        '<link rel="alternate" type="text/markdown" '
        'title="llms.txt site summary for answer engines" href="/llms.txt" />\n', "", 1),
    "llms_rendition_unadvertised", "head link for /llms.txt removed"))

results.append(plant_if(
    "index.html",
    lambda t: t.replace(
        '<link rel="alternate" type="text/markdown" '
        'title="Full article text for answer engines" href="/llms-full.txt" />',
        '<link rel="alternate" '
        'title="Full article text for answer engines" href="/llms-full.txt" />', 1),
    "llms_rendition_untyped", "type stripped from the llms-full link"))

# --- the graph half ---------------------------------------------------------
results.append(plant_if(
    "index.html",
    lambda t: re.sub(r'\n      "encoding": \[.*?\n      \],', "", t, count=1, flags=re.S),
    "llms_rendition_not_in_graph", "encoding removed from the WebSite node"))

results.append(plant_if(
    "index.html",
    lambda t: t.replace(
        '"@id": "https://blog.dugong.live/llms-full.txt",\n'
        '          "contentUrl": "https://blog.dugong.live/llms-full.txt",',
        '"@id": "https://blog.dugong.live/llms-full.txt#rendition",\n'
        '          "contentUrl": "https://blog.dugong.live/llms-full.txt",', 1),
    "llms_rendition_id_drift", "encoding @id drifts from contentUrl"))

results.append(plant_if(
    "index.html",
    lambda t: t.replace('"encodingFormat": "text/markdown",\n          "name": "llms.txt"',
                        '"encodingFormat": "text/plain",\n          "name": "llms.txt"', 1),
    "llms_rendition_format", "encodingFormat changed to text/plain"))

results.append(plant_if(
    "index.html",
    # The comma goes with it: description is the last property in the entry,
    # so removing the line alone leaves a trailing comma, the JSON stops
    # parsing and `jsonld_invalid` fires instead of the check under test. A
    # malformed plant tests nothing.
    lambda t: re.sub(r',\n          "description": "Site summary and index[^"]*"',
                     "", t, count=1),
    "llms_rendition_undescribed", "description dropped from llms.txt entry"))

# --- the markdown alternate href -------------------------------------------
VICTIM = "how-to-block-a-customer-on-shopify.html"
results.append(plant_if(
    VICTIM,
    lambda t: t.replace('href="/md/how-to-block-a-customer-on-shopify.md"',
                        'href="/md/how-to-win-chargeback-disputes-on-shopify.md"', 1),
    "markdown_alternate_wrong_href", "md alternate points at another dispatch"))

# --- an ink the parser cannot read -----------------------------------------
results.append(plant_if(
    VICTIM,
    lambda t: t.replace(
        ".tag-tactics    { background: #11110e; color: #fff;",
        ".tag-tactics    { background: #11110e; "
        "color: color-mix(in srgb, #fff, #000);", 1),
    "pill_label_colour_unreadable", "a color-mix() ink on a tag pill"))

# --- and the one the !important blind spot was hiding -----------------------
# A label at about 1.5:1 on the lime pill, declared the way the four rules
# this check could not read declare theirs. Before today this planted nothing.
PLANT_RULE = ("\n.tag-tactics{background:var(--lime) !important;"
              "color:#d8f0a8 !important}\n")
results.append(plant_if(
    VICTIM,
    lambda t: t.replace("</style>", PLANT_RULE + "</style>", 1),
    "pill_label_contrast", "low-contrast label behind an !important flag"))

print()
if all(results):
    print("03-plant-tests: every plant fired")
    sys.exit(0)
print("03-plant-tests: %d of %d plants fired" % (sum(results), len(results)))
sys.exit(1)
