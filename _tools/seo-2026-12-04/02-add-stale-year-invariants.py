#!/usr/bin/env python3
"""Hold the two year claims on this site that nothing reads.

2026-12-04. The pass arrived with one red invariant and it was not a break:
`ticker_month` went red because the month turned. That is a class, not an
incident -- a claim that is true the day it is written and false on a date
nobody schedules -- and the checker held exactly one member of it. A sweep
for the rest found two, both unread by any of the 162 categories, and both
on every page:

    (c) 2026 Dugong AI Inc.        119 of 120 rendered pages (404.html has
                                   no footer) plus <copyright> in feed.xml
    VOL. 04 . 2026                 index.html, twice (the ticker duplicates
                                   its track for the marquee loop)

The notice is written in two spellings and the first version of this check
read only one of them: a literal (c) on 46 pages and &copy; on 73, both
rendering identically. A plant on a literal page fired and the check looked
finished. It would have gone red on 46 pages on 2027-01-01 and stayed silent
on the other 73, which is worse than not having it, because a category that
fires looks like a category that is reading everything. Both spellings, and
the two numeric entity forms nothing on the site uses yet, are read now.

Neither is wrong today. Both are wrong at 00:00 on 2027-01-01, on every page
at once, and no publishing run goes back over a footer. That is the 11-25
lesson in its purest form: a field that is right everywhere it is checked is
not verified, it is unread -- and here the reading has to be against the
calendar, because the calendar is the only thing that moves.

The footer year is the current-year convention on this site, not the year of
first publication: every page carries 2026 whatever month it shipped in, and
the Blog node's dateModified moves with the newest dispatch. So "behind the
current year" is the right predicate. A range ("(c) 2024-2026") is read by
its last year, so adopting a range later does not fire this.

Both failures name their own repair, because the repair is a single sed over
the tree and the pass that finds it red should not have to work that out.

Idempotent; refuses to write a seo-check.py that will not compile; asserts
the insertion anchor is unique and that both category names are present on
read-back.
"""
import os
import py_compile
import sys
import tempfile

TARGET = "_tools/seo-check.py"
ANCHOR = ("    # --------------------------------------------------------------- "
          "report\n")
SENTINEL = "copyright_year_stale"

BLOCK = r'''
    # ------------------------------------------------- claims that rot on a
    # ------------------------------------------------- calendar boundary
    # Added 2026-12-04. `ticker_month` above was the only member of this
    # class the checker held, and it was the pass's one red invariant on
    # arrival: November held 16 dispatches, the span said 16, and it had been
    # false since 00:00 on 2026-12-01 because the month turned rather than
    # because anything broke. These two are the rest of the class. Both are
    # true today and both are false on 2027-01-01, on every page at once, and
    # no publishing run goes back over a footer or a masthead.
    #
    # The predicate is "behind the current year", not "not equal to", because
    # a page published in June legitimately keeps saying 2026 for the rest of
    # 2026, and because a range adopted later ("(c) 2024-2026") should pass on
    # its last year. Years ahead of the current one are left alone: that is a
    # different defect and this check has never seen one.
    _this_year = datetime.now().year
    # Two spellings on the site, 46 literal and 73 as the entity, both
    # rendering identically; the numeric forms are read too so a later run
    # cannot reintroduce the blind spot in a third spelling.
    _YEAR_CLAIM = re.compile(
        r"(?:©|&copy;|&#169;|&#x0*a9;)\s*"
        r"(?:(\d{4})\s*[-–—]\s*)?(\d{4})", re.I)
    _year_targets = sorted(rendered) + sorted(stubs)
    for _extra in ("feed.xml",):
        if os.path.exists(_extra):
            _year_targets.append(_extra)
    for _name in _year_targets:
        for _m in _YEAR_CLAIM.finditer(read(_name)):
            _stated = int(_m.group(2))
            if _stated < _this_year:
                fail("copyright_year_stale",
                     f"{_name}: the copyright notice says {_m.group(0).strip()!r} "
                     f"and the year is {_this_year}; one sed over the tree "
                     f"moves every notice at once")

    # The masthead's volume label carries the year beside the volume number.
    # Only the year is read here: the volume number is an editorial series
    # label and nothing on the site says what increments it.
    if "index.html" in rendered:
        _home = read("index.html")
        _vol = re.findall(r"VOL\.\s*(\d+)\s*\S{0,4}?\s*(\d{4})", _home)
        if not _vol:
            fail("masthead_year_stale", "index.html: no parseable VOL. label")
        else:
            for _num, _year in _vol:
                if int(_year) < _this_year:
                    fail("masthead_year_stale",
                         f"index.html: the masthead says VOL. {_num} "
                         f"· {_year} and the year is {_this_year}; the "
                         f"label appears twice because the ticker duplicates "
                         f"its track")
'''


def main():
    if not os.path.exists(TARGET):
        sys.exit("run me from the repository root")
    with open(TARGET, encoding="utf-8") as handle:
        before = handle.read()
    if SENTINEL in before:
        print("02-add-stale-year-invariants: already installed, nothing to do")
        return 0
    if before.count(ANCHOR) != 1:
        sys.exit("the report anchor appears %d times in %s, expected once"
                 % (before.count(ANCHOR), TARGET))
    after = before.replace(ANCHOR, BLOCK + ANCHOR)
    assert len(after) - len(before) == len(BLOCK)
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False,
                                     encoding="utf-8") as tmp:
        tmp.write(after)
        probe = tmp.name
    try:
        py_compile.compile(probe, cfile=probe + "c", doraise=True)
    except py_compile.PyCompileError as exc:
        sys.exit("refusing to write a seo-check.py that will not compile:\n%s" % exc)
    finally:
        for path in (probe, probe + "c"):
            if os.path.exists(path):
                os.unlink(path)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(after)
    with open(TARGET, encoding="utf-8") as handle:
        back = handle.read()
    for category in ("copyright_year_stale", "masthead_year_stale"):
        assert 'fail("%s"' % category in back, "%s missing after write" % category
    assert len(back) - len(before) == len(BLOCK), "file grew by the wrong amount"
    print("02-add-stale-year-invariants: 2 categories installed (+%d lines)"
          % BLOCK.count("\n"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
