#!/usr/bin/env python3
"""The class behind today's two dead checks.

A check that matches a tag's exact opening form - `<section class="related">`,
`<h2>The short answer</h2>` - reads nothing the moment any run adds an
attribute to that tag. The failure is silent: the `continue` after the failed
match is indistinguishable from a pass.

This sweeps every literal tag-shaped pattern in seo-check.py, counts how many
pages each one matches today, and flags any that matches none.
"""
import importlib.util, os, re, collections
spec = importlib.util.spec_from_file_location("sc", "_tools/seo-check.py")
sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)
rendered = sc.classify()[0]
pages = {n: sc.read(n) for n in rendered}
mds = {}
for n in rendered:
    p = os.path.join("md", n[:-5] + ".md")
    if os.path.exists(p): mds[n] = sc.read(p)
extra = {f: sc.read(f) for f in ("llms.txt", "llms-full.txt", "feed.xml", "sitemap.xml") if os.path.exists(f)}

src = open("_tools/seo-check.py", encoding="utf-8").read()
lines = src.split("\n")

# literal html-ish fragments inside string literals: must contain '<' and '>'
cand = collections.OrderedDict()
for i, line in enumerate(lines):
    if line.lstrip().startswith("#"):
        continue
    for m in re.finditer(r'''(?:r?)(['"])(<[^'"]{3,120}?>)\1''', line):
        frag = m.group(2)
        cand.setdefault(frag, []).append(i + 1)
    # also fragments embedded in longer strings
    for m in re.finditer(r'''(<(?:section|h1|h2|h3|div|span|pre|article|aside|nav|p|ul|ol|li|a|footer|header|main|table)\b[^<>'"]{0,80}>)''', line):
        frag = m.group(1)
        if "[^" in frag or "\\" in frag or "(" in frag:
            continue
        cand.setdefault(frag, []).append(i + 1)

print(f"{'pages':>6} {'md':>4} {'other':>6}  pattern  (seo-check.py lines)")
dead = []
for frag, where in cand.items():
    if "<" not in frag or ">" not in frag:
        continue
    np = sum(1 for t in pages.values() if frag in t)
    nm = sum(1 for t in mds.values() if frag in t)
    no = sum(1 for t in extra.values() if frag in t)
    if np == 0 and nm == 0 and no == 0:
        dead.append((frag, where))
    print(f"{np:>6} {nm:>4} {no:>6}  {frag[:70]!r}  {sorted(set(where))[:4]}")

print(f"\n==== matches nothing anywhere: {len(dead)} ====")
for frag, where in dead:
    print(f"   {frag[:80]!r}  lines {sorted(set(where))[:6]}")
