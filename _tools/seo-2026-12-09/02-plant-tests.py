#!/usr/bin/env python3
"""Plant the defects today's fix makes visible, and assert they fire.

    python3 _tools/seo-2026-12-09/02-plant-tests.py                 # all
    python3 _tools/seo-2026-12-09/02-plant-tests.py 1 2             # a batch
    python3 _tools/seo-2026-12-09/02-plant-tests.py --checker PATH  # another checker

2026-11-16: "a report that says a check was added is not evidence that it
runs." Today nothing was added; one word was changed, from a generator to a
list, and the claim is that three readers of `_graph` were blind and two of
them can now see. That claim is only worth anything if the same plant is
SILENT on the pre-fix checker and FIRES on this one, so every plant here is
run against both.

Plant 0 is a control. It is an ordinary defect that both checkers must catch.
Without it, a pre-fix run that failed to start for any reason would report
every plant as silent and look exactly like proof.

Each plant restores the file in a `finally`, and plants run one per batch by
default because the device shell's limit killed a nine-plant run on 12-08
between planting and restoring.
"""
import argparse
import json
import os
import re
import subprocess
import sys

PAGE = "how-to-block-a-customer-on-shopify.html"

parser = argparse.ArgumentParser()
parser.add_argument("batch", nargs="*", type=int)
parser.add_argument("--checker", default="_tools/seo-check.py")
args = parser.parse_args()


def run():
    out = subprocess.run([sys.executable, args.checker, "--quiet"],
                         capture_output=True, text=True, timeout=300)
    return out.stdout + out.stderr


def plant(path, edit, expect, label):
    original = open(path, encoding="utf-8").read()
    changed = edit(original)
    if changed == original:
        print("  ERROR %-44s plant did not change the file" % label)
        return False
    open(path, "w", encoding="utf-8").write(changed)
    try:
        output = run()
    finally:
        open(path, "w", encoding="utf-8").write(original)
        assert open(path, encoding="utf-8").read() == original, "restore failed"
    # The FAIL category header, not the bare key: on 12-08 a substring test
    # matched the key inside the checker's own coverage note and reported a
    # plant as caught while running against a checker that could not see it.
    fired = ("\n  %s (" % expect) in output
    print("  %-6s %-44s expects %s" % ("FIRES" if fired else "SILENT", label, expect))
    return fired


AUTHOR_INLINE = ('        "@id": "https://blog.dugong.live/#priya-singh",\n'
                 '        "name": "Priya Singh",\n')
AUTHOR_BYREF = '        "@id": "https://blog.dugong.live/#priya-singh",\n'


def add_person_node(text):
    """Make the author an @id-only reference and give that @id a Person node.

    This is the only shape that reaches the author-@id loop. Every author on
    this site carries `name` inline beside its `@id`, so the loop that
    resolves a bare reference has never run, and before today it could not
    have run: `_graph` was an exhausted generator by the time it was read.

    The JSON-LD on this site is pretty-printed, one property per line. The
    first version of this plant matched a single-line spelling of the author
    object, changed nothing, and was saved from reporting a false SILENT only
    because the second replacement did land and the harness therefore saw a
    changed file. A plant that half-applies is worse than one that does not
    apply, so both halves are asserted here.
    """
    assert AUTHOR_INLINE in text, "author anchor missed"
    assert '"@graph": [\n' in text, "graph anchor missed"
    text = text.replace(AUTHOR_INLINE, AUTHOR_BYREF)
    return text.replace(
        '"@graph": [\n',
        '"@graph": [\n'
        '    {"@type": "Person", '
        '"@id": "https://blog.dugong.live/#priya-singh", '
        '"name": "Someone Else"},\n', 1)


PLANTS = [
    (lambda t: t.replace("<title>", "<title>" + "x" * 70, 1),
     "title_too_long", "[control] a 70-character title"),

    (lambda t: t.replace('"inLanguage": "en"', '"inLanguage": "fr"'),
     "og_locale_claim", "every inLanguage says fr, og:locale says en_US"),

    (lambda t: t.replace('"inLanguage": "en"', '"inLanguage": "en-GB"', 1),
     "og_locale_claim", "two inLanguage values in one graph"),

    (add_person_node,
     "article_author_claim", "author by @id resolves to the wrong name"),
]

print("checker under test: %s" % args.checker)
selected = args.batch or list(range(len(PLANTS)))
results = []
for i in selected:
    edit, expect, label = PLANTS[i]
    print(" [%d]" % i, end="")
    results.append((i, plant(PAGE, edit, expect, label)))

print()
for i, ok in results:
    print("plant %d: %s" % (i, "fired" if ok else "silent"))
