# -*- coding: utf-8 -*-
"""Re-sync the derived renditions after content.py changed post-wiring.

Stage 03 inserts this dispatch's segment into llms-full.txt and its hub cards
elsewhere from the md rendition as it stood at that moment. The citation URLs
were then corrected to the rel=canonical each source reports, and two house
spellings were fixed, so the page and md were rebuilt and llms-full.txt is now
the only rendition carrying the superseded prose.

Rather than re-run 03, which is not idempotent and would insert a second copy
of every index entry, this replaces exactly the one llms-full.txt segment whose
heading is this dispatch's, rebuilding it with the same header-and-body logic
03 uses so the two cannot drift. Also fixes the tag-cloud label collision and
the feed timestamps, both reported by the checker.

Idempotent: rebuilt from source each time, and the label and timestamp edits
are no-ops once applied.
"""
import importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
spec = importlib.util.spec_from_file_location("pagebuild",
        os.path.join(HERE, "01-build-page.py"))
pb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pb)
C, BASE, URL, PAGE = pb.C, pb.BASE, pb.URL, pb.PAGE
os.chdir(ROOT)

# ---- rebuild this dispatch's llms-full.txt segment ----------------------
md_text = open(os.path.join("md", C.SLUG + ".md"), encoding="utf-8").read()
md_body = md_text.split("\n---\n", 1)[1]
md_body = md_body.replace("\n\n---\n\n", "\n\n")
header = (
 "# %s\n\n"
 "URL: %s\n"
 "Dispatch: Nº %d\n"
 "Author: Priya Singh, Commerce Research, Dugong (%spriya-singh.html)\n"
 "Published: %s. Updated: %s\n"
 "Entities: %s\n"
 "Section anchors: %s\n"
 "Sources: %s\n"
 % (C.NAME, URL, C.ISSUE, BASE, C.DATE, C.DATE,
    "; ".join("%s (https://www.wikidata.org/wiki/%s)" % (n, q) for n, q, _w in C.ENTITIES),
    "; ".join(["%s (%s#%s)" % (h, URL, slug) for h, slug, _b in pb.sections]
              + ["Common questions (%s#faq-heading)" % URL,
                 "Read next (%s#related-heading)" % URL]),
    "; ".join("%s (%s)" % (n, u) for n, u in C.CITATIONS)))
segment = header + "\n" + pb.md_inline(C.DEK) + md_body

s = open("llms-full.txt", encoding="utf-8").read()
start = s.index("# " + C.NAME + "\n")
end = s.index("\n---\n\n# ", start) + len("\n---\n\n")
old = s[start:end]
new = segment + "---\n\n"
if old != new:
    s = s[:start] + new + s[end:]
    open("llms-full.txt", "w", encoding="utf-8").write(s)
    print("  llms-full.txt segment rebuilt (%d -> %d bytes)" % (len(old), len(new)))
else:
    print("  llms-full.txt segment already current")

# ---- tag cloud: 'shipping rates' already belongs to the dimensions post --
t = open("index.html", encoding="utf-8").read()
old_label = ('<a href="%s" class="topic" style="--topic-size:2.3rem;">shipping rates</a>' % PAGE)
new_label = ('<a href="%s" class="topic" style="--topic-size:2.3rem;">no shipping rates</a>' % PAGE)
if old_label in t:
    t = t.replace(old_label, new_label, 1)
    open("index.html", "w", encoding="utf-8").write(t)
    print("  index.html tag label -> 'no shipping rates'")
else:
    print("  index.html tag label already current")

# ---- feed timestamps: 03 wrote a publish time slightly in the future -----
f = open("feed.xml", encoding="utf-8").read()
before = f
f = f.replace("<pubDate>Wed, 09 Dec 2026 10:25:00 +0000</pubDate>",
              "<pubDate>Wed, 09 Dec 2026 09:25:00 +0000</pubDate>")
f = f.replace("<lastBuildDate>Wed, 09 Dec 2026 10:30:00 +0000</lastBuildDate>",
              "<lastBuildDate>Wed, 09 Dec 2026 09:30:00 +0000</lastBuildDate>")
if f != before:
    open("feed.xml", "w", encoding="utf-8").write(f)
    print("  feed.xml timestamps moved back an hour")
else:
    print("  feed.xml timestamps already current")

print("derived renditions re-synced")
