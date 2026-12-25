import glob, re
pages = sorted(glob.glob("*.html"))
def rd(p): return open(p, encoding="utf-8").read()

print("### 1. READING callout mark (checker line 1146 matches only &#9670;)")
ent = re.compile(r'<span class="callout-mark">&#9670; READING</span>')
lit = re.compile(r'<span class="callout-mark">◆ READING</span>')
anym = re.compile(r'<span class="callout-mark">(?:&#9670;|◆|&#x25c6;|&#X25C6;) READING</span>', re.I)
e=l=0; litnames=[]
for p in pages:
    t=rd(p)
    if ent.search(t): e+=1
    if lit.search(t): l+=1; litnames.append(p)
print(f"  entity spelling: {e} pages   literal spelling: {l} pages")
print(f"  literal-spelling pages the check walks past: {litnames[:12]}")

print()
print("### 2. guide dispatch-count heading (line 1301 matches only &#9670;)")
ent = re.compile(r"&#9670; (\d+) DISPATCHES IN THIS GUIDE")
lit = re.compile(r"◆ (\d+) DISPATCHES IN THIS GUIDE")
for p in pages:
    t=rd(p)
    if "DISPATCHES IN THIS GUIDE" in t:
        print(f"  {p:<58} entity={bool(ent.search(t))} literal={bool(lit.search(t))}")

print()
print("### 3. date-range arrow (line 4057 matches only &rarr;)")
ent = re.compile(r"([A-Z]{3} \d\d(?: \d{4})?) &rarr; ([A-Z]{3} \d\d \d{4})")
lit = re.compile(r"([A-Z]{3} \d\d(?: \d{4})?) → ([A-Z]{3} \d\d \d{4})")
e=l=0; litn=[]
for p in pages:
    t=rd(p)
    if ent.search(t): e+=1
    if lit.search(t): l+=1; litn.append(p)
print(f"  entity: {e} pages   literal: {l} pages   literal pages: {litn[:12]}")

print()
print("### 4. where literal glyphs actually sit (sample contexts)")
for g,name in [('◆','DIAMOND'),('→','RARR'),('←','LARR'),('✦','SPARKLE'),('·','MIDDOT')]:
    hits=[]
    for p in pages:
        t=rd(p)
        for m in re.finditer(re.escape(g), t):
            hits.append((p, t[max(0,m.start()-55):m.start()+25].replace("\n"," ")))
            break
    print(f"  --- {name} ({g}) on {sum(1 for p in pages if g in rd(p))} pages")
    for p,c in hits[:3]:
        print(f"      {p}: ...{c}...")
