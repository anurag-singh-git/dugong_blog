# -*- coding: utf-8 -*-
"""Write /md/<slug>.md from the rendered page, so the two cannot drift.

The md rendition is what answer engines are pointed at, so it is generated from
the same section list and the same prose the page was built from rather than
transcribed by hand.
"""
import importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.argv = ["build-md"]
import importlib
build = importlib.import_module("01-build-page") if False else None

spec = importlib.util.spec_from_file_location("pagebuild",
        os.path.join(HERE, "01-build-page.py"))
pb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pb)

C = pb.C
BASE = pb.BASE
URL = pb.URL
md_inline = pb.md_inline

lines = []
lines.append("# " + C.NAME)
lines.append("")
lines.append("> " + md_inline(C.DEK))
lines.append("")
ents = "; ".join("%s (https://www.wikidata.org/wiki/%s)" % (n, q) for n, q, _w in C.ENTITIES)

anchors = [("%s (%s#%s)" % (h, URL, slug)) for h, slug, _b in pb.sections]
anchors.append("Common questions (%s#faq-heading)" % URL)
anchors.append("Read next (%s#related-heading)" % URL)

srcs = "; ".join("%s (%s)" % (n, u) for n, u in C.CITATIONS)

lines += [
    "- Canonical: " + URL,
    "- Author: Priya Singh (%spriya-singh.html)" % BASE,
    "- Published: " + C.DATE,
    "- Section: Research",
    "- Word count: %d" % pb.WORDS,
    "- Dispatch: Nº %d · Research · %d min read" % (C.ISSUE, C.MINUTES),
    "- Full headline on page: " + md_inline(C.H1_HTML),
    "- Keywords: " + C.KEYWORDS,
    "- Entities: " + ents,
    "- Section anchors: " + "; ".join(anchors),
    "- Sources: " + srcs,
    "- Publisher: Dugong Field Notes, %s (Dugong, https://dugong.live)" % BASE,
    "",
    "---",
    "",
]

for text in C.OPENERS:
    lines.append(md_inline(text))
    lines.append("")

for heading, slug, blocks in pb.sections:
    lines.append("## " + heading)
    lines.append("")
    for kind, body in blocks:
        if kind == "p":
            lines.append(md_inline(body))
            lines.append("")
        elif kind == "pre":
            lines.append("```")
            lines.append(re.sub(r"<[^>]+>", "", body))
            lines.append("```")
            lines.append("")
        elif kind == "callout":
            lines.append("> **◆ READING** " + md_inline(body))
            lines.append("")

lines.append("---")
lines.append("")
lines.append("## Common questions")
lines.append("")
for i, (q, a) in enumerate(C.FAQ, 1):
    lines.append("### " + q)
    lines.append("")
    lines.append(md_inline(a))
    lines.append("")
    lines.append("Permalink: %s#faq-%d" % (URL, i))
    lines.append("")

lines.append("---")
lines.append("")
lines.append("## Read next")
lines.append("")
for href, _tag, _mins, title, dek, _date in C.RELATED:
    lines.append("- [%s](%s%s): %s" % (title, BASE, href, dek))
lines.append("")

out = "\n".join(lines)
out = re.sub(r"\n{3,}", "\n\n", out)
path = os.path.join(ROOT, "md", C.SLUG + ".md")
open(path, "w", encoding="utf-8").write(out)
print("wrote md/%s.md (%d bytes)" % (C.SLUG, len(out)))
