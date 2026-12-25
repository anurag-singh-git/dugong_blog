#!/usr/bin/env python3
"""
Corrects publish_state's last branch, found by the 02 plant.

As first written it claimed "clean and level with origin/main" whenever the
work tree was clean, including when `git rev-list origin/main..HEAD` had
FAILED and `ahead` was None -- a repository with no origin, or an origin that
has never been fetched. That is the one sentence in this check a reader would
rely on, and it was the one that could be asserted without evidence. A check
that cannot read the remote must say so, which is the same coverage rule the
rest of this function already follows.
"""
import sys

TARGET = "_tools/seo-check.py"
MARKER = "origin/main could not be read"

OLD = '''    if not reader_facing and not (ahead or "0").strip().strip("0"):
        notes.append("publish_state: the work tree is clean and level with "
                     "origin/main, so what these invariants certify is what "
                     "is published")
'''

NEW = '''    if not reader_facing:
        if ahead is None or behind is None:
            notes.append("publish_state: the work tree is clean, but "
                         "origin/main could not be read, so whether this "
                         "tree is published was NOT confirmed")
        elif ahead.strip() == "0" and behind.strip() == "0":
            notes.append("publish_state: the work tree is clean and level "
                         "with origin/main, so what these invariants certify "
                         "is what is published")
'''

src = open(TARGET, encoding="utf-8").read()
if MARKER in src:
    print("already applied, nothing to do")
    sys.exit(0)
assert src.count(OLD) == 1, "the tail to correct is not present exactly once"
open(TARGET, "w", encoding="utf-8").write(src.replace(OLD, NEW, 1))
print("applied: the clean-tree branch now proves it read the remote")
