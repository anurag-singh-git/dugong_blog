#!/usr/bin/env python3
"""
Priya Singh's archive masthead claimed her dispatches ran to OCT 24 2026. Her
own list on the same page ends NOV 25 2026.

Nine pages on this site write a date range beside a list of dispatches they
own: the eight topic guides and the two author archives. On 2026-11-25 all nine
were read against their own lists for the first time. The eight guides agree
exactly. `priya-singh.html` did not: it claimed MAY 28 2026 -> OCT 24 2026
while the first card ten lines below it was dated NOV 25 and 12 of her
dispatches were published after the date the masthead named as her last.

The publishing run had touched that page the same morning: its dateModified is
2026-11-25, its card grid holds all 103 dispatches newest first, and the count
beside the range had been updated to 103. The range beside the count had not.
That is the 2026-11-24 shape again, a number written twice on one page
disagreeing with itself, and the correct value is readable off the page's own
list rather than chosen.

Only the end of the range is touched. The start is asserted, not written.
"""
import glob
import json
import re
import sys

MONTHS = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
PAGES = ["priya-singh.html", "aanya-rao.html"] + sorted(glob.glob("shopify-*.html"))


def die(msg):
    print(f"02-fix-author-date-range: REFUSED - {msg}")
    sys.exit(1)


def read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def published():
    """datePublished for every dispatch page, off its own BlogPosting."""
    out = {}
    for name in sorted(glob.glob("*.html")):
        text = read(name)
        for block in re.findall(
            r'<script type="application/ld\+json">(.*?)</script>', text, re.S
        ):
            try:
                doc = json.loads(block)
            except Exception:  # noqa: BLE001
                continue
            for node in doc.get("@graph", [doc]):
                if isinstance(node, dict) and node.get("@type") == "BlogPosting":
                    date = (node.get("datePublished") or "")[:10]
                    if re.fullmatch(r"\d{4}-\d\d-\d\d", date):
                        out[name] = date
    return out


def stamp(iso):
    year, month, day = iso.split("-")
    return f"{MONTHS[int(month) - 1]} {day} {year}"


def main():
    pub = published()
    if len(pub) < 100:
        die(f"only {len(pub)} dated dispatches found; refusing to compute a range")

    changed = 0
    for name in PAGES:
        try:
            text = read(name)
        except OSError:
            continue
        # a range reads "MAY 28 2026 -> OCT 24 2026" or "JUN 04 -> NOV 18 2026";
        # whichever spelling the page uses is preserved, only the end moves
        ranges = list(re.finditer(
            r"([A-Z]{3} \d\d(?: \d{4})?) &rarr; ([A-Z]{3} \d\d \d{4})", text
        ))
        if not ranges:
            continue
        if len(ranges) > 1:
            die(f"{name} writes {len(ranges)} date ranges; expected 1")
        match = ranges[0]
        linked = [u for u in set(re.findall(r'href="([a-z0-9\-]+\.html)"', text)) if u in pub]
        if not linked:
            die(f"{name} writes a date range and links no dated dispatch")
        dates = sorted(pub[u] for u in linked)
        want_start, want_end = stamp(dates[0]), stamp(dates[-1])

        have_start, have_end = match.group(1), match.group(2)
        start_cmp = have_start if len(have_start) > 6 else f"{have_start} {want_start[-4:]}"
        if start_cmp != want_start:
            die(f"{name}: range starts {start_cmp}, its own list starts {want_start}; "
                f"this writer only moves the end of a range")
        if have_end == want_end:
            print(f"02-fix-author-date-range: {name} already reads "
                  f"{have_start} &rarr; {have_end} ({len(dates)} dispatches), nothing to do")
            continue

        before = text.count(have_end)
        new_text = text[:match.start(2)] + want_end + text[match.end(2):]
        with open(name, "w", encoding="utf-8") as handle:
            handle.write(new_text)

        # ------------------------------------------------------ read back
        back = read(name)
        again = list(re.finditer(
            r"([A-Z]{3} \d\d(?: \d{4})?) &rarr; ([A-Z]{3} \d\d \d{4})", back
        ))
        if len(again) != 1:
            die(f"read-back: {name} now writes {len(again)} ranges")
        if again[0].group(1) != have_start:
            die(f"read-back: {name} start moved from {have_start} to {again[0].group(1)}")
        if again[0].group(2) != want_end:
            die(f"read-back: {name} end is {again[0].group(2)}, expected {want_end}")
        if back.count(have_end) != before - 1:
            die(f"read-back: {name} replaced {before - back.count(have_end)} occurrences "
                f"of {have_end!r}, expected exactly 1")
        if len(back) - len(text) != len(want_end) - len(have_end):
            die(f"read-back: {name} changed by an unexpected number of bytes")
        print(f"02-fix-author-date-range: {name} {have_end} -> {want_end} "
              f"(off its own {len(dates)} dated dispatch links)")
        changed += 1

    print(f"02-fix-author-date-range: {changed} range(s) moved, "
          f"{len([p for p in PAGES if p])} range-bearing page(s) checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
