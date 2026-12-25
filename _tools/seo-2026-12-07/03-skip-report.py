#!/usr/bin/env python3
import json, os, re
counts = {int(k): v for k, v in json.load(open(os.path.expanduser("~/skipcounts.json"))).items()}
src = open("_tools/seo-check.py", encoding="utf-8").read().split("\n")

def enclosing_loop(ln):
    """nearest enclosing `for` with less indent"""
    line = src[ln - 1]
    ind = len(line) - len(line.lstrip())
    for j in range(ln - 2, -1, -1):
        s = src[j]
        if not s.strip():
            continue
        si = len(s) - len(s.lstrip())
        if si < ind and s.lstrip().startswith("for "):
            return j + 1, s.strip()
        if si < ind:
            ind = si
    return None, ""

def guard(ln):
    line = src[ln - 1]
    ind = len(line) - len(line.lstrip())
    for j in range(ln - 2, max(0, ln - 14), -1):
        s = src[j]
        if not s.strip():
            continue
        si = len(s) - len(s.lstrip())
        if si < ind and s.lstrip().startswith(("if ", "elif ")):
            return s.strip()
        if si < ind:
            return "(loop head / no guard)"
    return "?"

rows = []
for ln in sorted(set(list(counts) + [i + 1 for i, l in enumerate(src) if l.strip() == "continue"])):
    n = counts.get(ln, 0)
    li, loop = enclosing_loop(ln)
    rows.append((n, ln, guard(ln)[:110], (loop or "")[:90]))

rows.sort(key=lambda r: -r[0])
print(f"{'skips':>6} {'line':>6}  guard / loop")
for n, ln, g, loop in rows:
    print(f"{n:>6} {ln:>6}  {g}")
    print(f"{'':>13}  loop: {loop}")
