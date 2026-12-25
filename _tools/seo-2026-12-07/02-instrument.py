#!/usr/bin/env python3
"""Instrument every `continue` in seo-check.py and count how often each fires.

Writes the instrumented copy outside the repo so the live tree stays clean.
The 12-05 pass counted 3 of 38 skip sites. A PASS from a check that read
nothing is byte-identical to a PASS from a check that read everything, so the
count has to be taken rather than inferred.
"""
import os, re, sys

HOME = os.path.expanduser("~")
out = os.path.join(HOME, "sc-instr.py")
src = open("_tools/seo-check.py", encoding="utf-8").read().split("\n")

sites = []
for i, line in enumerate(src):
    if line.strip() == "continue":
        ind = line[: len(line) - len(line.lstrip())]
        src[i] = f"{ind}_SKIPCOUNT[{i+1}] = _SKIPCOUNT.get({i+1}, 0) + 1"
        src.insert(i + 1, line)
        sites.append(i + 1)
        # keep indices aligned: we inserted, so shift remaining scan
        # (rebuild loop instead)
        break

# the single-shot approach above is wrong for many sites; do it in one pass
src = open("_tools/seo-check.py", encoding="utf-8").read().split("\n")
new = []
sites = []
for i, line in enumerate(src):
    if line.strip() == "continue":
        ind = line[: len(line) - len(line.lstrip())]
        new.append(f"{ind}_SKIPCOUNT[{i+1}] = _SKIPCOUNT.get({i+1}, 0) + 1")
        sites.append(i + 1)
    new.append(line)

text = "\n".join(new)
text = text.replace("def fail(key, detail):", "_SKIPCOUNT = {}\n\n\ndef fail(key, detail):", 1)
# dump the counts at exit
text = text.replace(
    'if __name__ == "__main__":',
    'def _dump_skips():\n'
    '    import json, os\n'
    '    with open(os.path.expanduser("~/skipcounts.json"), "w") as fh:\n'
    '        json.dump(_SKIPCOUNT, fh)\n'
    '\n\nif __name__ == "__main__":',
    1,
)
open(out, "w", encoding="utf-8").write(text)
print(f"instrumented {len(sites)} continue sites -> {out}")
