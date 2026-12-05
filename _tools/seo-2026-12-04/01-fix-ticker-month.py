#!/usr/bin/env python3
"""Rewrite the homepage ticker's month count to the count the site can prove.

`ticker_month` was the one red invariant on arrival, 2026-12-04 17:03 UTC:

    index.html: the ticker says 16 new dispatch(es) this month, 2026-12 holds 0

Nothing broke. The month turned. The last publishing run shipped Nº 153 on
2026-11-29 and November held 16 dispatches, so the span was true when it was
written and false from 00:00 on 2026-12-01 onward, on every page view since.
The check's own note prescribes the repair: "A run that finds it red and is
not publishing should rewrite the span to the true count." This is not a
publishing run.

The count is recomputed here rather than taken from the checker's message, so
this writer is correct on any day it is run. The ticker track is duplicated
for the marquee loop, so both spans are rewritten and the writer refuses
unless it finds exactly the two it expects.

Idempotent: a second run reports the span already states the true count.
"""
import datetime
import glob
import os
import re
import sys

HOME = "index.html"
SPAN = re.compile(r"(<span>◆ )(\d+)( NEW DISPATCH(?:ES)? THIS MONTH</span>)")


def main():
    if not os.path.exists(HOME):
        sys.exit("run me from the repository root")
    month = datetime.datetime.now().strftime("%Y-%m")

    # the dispatches: a rendered page carrying a published_time, which is the
    # same population the checker's ticker_month reads.
    actual = 0
    counted = []
    for name in sorted(glob.glob("*.html")):
        with open(name, encoding="utf-8") as handle:
            page = handle.read()
        if 'http-equiv="refresh"' in page:
            continue
        found = re.search(r'article:published_time" content="([^"]+)"', page)
        if found and found.group(1)[:7] == month:
            actual += 1
            counted.append(name)

    # read immediately before writing, every time (11-29b)
    with open(HOME, encoding="utf-8") as handle:
        before = handle.read()
    spans = SPAN.findall(before)
    if len(spans) != 2:
        sys.exit("expected 2 ticker month spans in %s, found %d" % (HOME, len(spans)))
    said = {int(s[1]) for s in spans}
    if said == {actual}:
        print("01-fix-ticker-month: already states %d for %s, nothing to do"
              % (actual, month))
        return 0
    if len(said) != 1:
        sys.exit("the two ticker spans disagree with each other: %s" % sorted(said))

    after = SPAN.sub(lambda m: m.group(1) + str(actual) + m.group(3), before)
    # nothing but the digits may move
    assert after.replace(str(actual), "\0") != after
    assert len(SPAN.findall(after)) == 2
    assert {int(s[1]) for s in SPAN.findall(after)} == {actual}
    stripped_before = SPAN.sub("\0", before)
    stripped_after = SPAN.sub("\0", after)
    assert stripped_before == stripped_after, "something outside the spans changed"

    with open(HOME, "w", encoding="utf-8") as handle:
        handle.write(after)
    with open(HOME, encoding="utf-8") as handle:
        back = handle.read()
    assert {int(s[1]) for s in SPAN.findall(back)} == {actual}, "write did not land"
    print("01-fix-ticker-month: %s -> %d for %s (%d dispatch(es) published this month)"
          % (sorted(said)[0], actual, month, actual))
    for name in counted:
        print("    counted:", name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
