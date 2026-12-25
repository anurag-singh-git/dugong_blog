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
03 uses so the two cannot drift. 2026-12-17: the two dated one-off fixes this stage carried, the tag-cloud label
collision and the feed timestamp, were applied on their own runs and are gone
from here. What is left is the one thing the stage is for.

Idempotent: rebuilt from source each time.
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

print("derived renditions re-synced")
