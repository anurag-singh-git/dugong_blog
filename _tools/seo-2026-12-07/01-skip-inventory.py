#!/usr/bin/env python3
"""Inventory every silent-skip site in seo-check.py.

A silent skip is a `continue` reached because a match failed or a field was
absent, with no `fail()` on that path. The 12-05 pass counted 38 of them and
audited 3. This builds the full list with enough context to judge each
skipped population.
"""
import re, sys, io

src = open("_tools/seo-check.py", encoding="utf-8").read().split("\n")

sites = []
for i, line in enumerate(src):
    if line.strip() != "continue":
        continue
    # walk back to the controlling `if`
    indent = len(line) - len(line.lstrip())
    guard = None
    gi = None
    for j in range(i - 1, max(0, i - 12), -1):
        s = src[j]
        if not s.strip():
            continue
        si = len(s) - len(s.lstrip())
        if si < indent and s.lstrip().startswith(("if ", "elif ")):
            guard, gi = s.strip(), j
            break
        if si < indent:
            break
    sites.append((i + 1, gi + 1 if gi else None, guard, line))

print(f"total continue statements: {len(sites)}")
neg = []
for ln, gl, guard, _ in sites:
    if guard is None:
        continue
    g = guard
    silent = bool(re.search(r"\bif not \b|\bis None\b|\bnot in\b| == \[\]|!= |\bnot \(", g))
    if silent:
        neg.append((ln, gl, g))
print(f"guarded by a negative test: {len(neg)}")
for ln, gl, g in neg:
    print(f"{ln:>5}  guard@{gl:<5} {g[:150]}")
