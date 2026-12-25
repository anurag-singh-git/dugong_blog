import glob, re, collections, html as htmlmod

pages = sorted(glob.glob("*.html"))
# every literal non-ascii char used anywhere in the html
lit = collections.Counter()
litpages = collections.defaultdict(set)
for p in pages:
    t = open(p, encoding="utf-8").read()
    for ch in t:
        if ord(ch) > 127:
            lit[ch] += 1
            litpages[ch].add(p)

# every named/numeric entity used anywhere
ent = collections.Counter()
entpages = collections.defaultdict(set)
for p in pages:
    t = open(p, encoding="utf-8").read()
    for m in re.finditer(r"&(?:[a-zA-Z][a-zA-Z0-9]*|#x?[0-9A-Fa-f]+);", t):
        ent[m.group(0)] += 1
        entpages[m.group(0)].add(p)

# fold each entity to the char it means
def unfold(e):
    try:
        v = htmlmod.unescape(e)
        return v if len(v) == 1 else None
    except Exception:
        return None

print("=== glyphs written BOTH as a literal and as an entity ===")
print(f"{'char':<6}{'codepoint':<12}{'lit pages':<11}{'ent pages':<11}{'entities'}")
rows = []
by_char_ent = collections.defaultdict(list)
for e in ent:
    c = unfold(e)
    if c and ord(c) > 127:
        by_char_ent[c].append(e)
for c in sorted(set(litpages) | set(by_char_ent), key=lambda x: -(len(litpages.get(x,()))+sum(len(entpages[e]) for e in by_char_ent.get(x,[])))):
    lp = litpages.get(c, set())
    eps = set()
    for e in by_char_ent.get(c, []):
        eps |= entpages[e]
    if lp and eps:
        rows.append((c, lp, eps, by_char_ent.get(c, [])))
        print(f"{c!r:<6}U+{ord(c):04X}      {len(lp):<11}{len(eps):<11}{','.join(by_char_ent.get(c,[]))}")

print()
print("=== glyphs written ONLY as a literal (no entity form on site) ===")
for c in sorted(litpages, key=lambda x: -len(litpages[x])):
    if c not in [r[0] for r in rows]:
        print(f"{c!r:<6}U+{ord(c):04X}      {len(litpages[c]):<11}0")

print()
print("=== entities with NO literal twin ===")
for c in sorted(by_char_ent, key=lambda x: -sum(len(entpages[e]) for e in by_char_ent[x])):
    if c not in [r[0] for r in rows]:
        eps = set()
        for e in by_char_ent[c]:
            eps |= entpages[e]
        print(f"{c!r:<6}U+{ord(c):04X}      0          {len(eps):<11}{','.join(by_char_ent[c])}")
