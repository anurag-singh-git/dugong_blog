#!/usr/bin/env python3
"""Run the 2026-10-24 short-answer/speakable check with a tolerant heading
pattern, and report what it would have said for the last 44 days.

The live check matches the literal string `<h2>The short answer</h2>`. Every
page writes `<h2 id="h-the-short-answer">The short answer</h2>`, so the check
skipped 124 of 124 pages.
"""
import json, os, re, sys
sys.path.insert(0, "_tools")
import importlib.util
spec = importlib.util.spec_from_file_location("sc", "_tools/seo-check.py")
sc = importlib.util.module_from_spec(spec)
# the module runs main() only under __main__, so importing is safe
spec.loader.exec_module(sc)

rendered, stubs = sc.classify()[0], None
cls = sc.classify()
rendered = cls[0]
docs = {}
for name in rendered:
    docs[name] = sc.jsonld(sc.read(name), name)

H2 = re.compile(r'<h2[^>]*>\s*The short answer\s*</h2>')
fails = {}
def fail(k, d):
    fails.setdefault(k, []).append(d)

considered = parsed = 0
for name in rendered:
    considered += 1
    text = sc.read(name)
    m = H2.search(text)
    if not m:
        continue
    parsed += 1
    i = m.start()
    head = text[max(0, i - 200):i]
    if 'class="short-answer"' not in head:
        fail("short_answer_unwrapped", f"{name}: not inside a .short-answer container")
    if text.count('id="short-answer"') != 1:
        fail("short_answer_unwrapped", f'{name}: expected exactly one id="short-answer", found {text.count(chr(34)+"id="+chr(34))}')
    post = None
    for node in sc.nodes(docs[name]):
        if node.get("@type") in ("BlogPosting", "Article"):
            post = node
            break
    if post is None:
        fail("short_answer_no_post", name)
        continue
    selectors = (post.get("speakable") or {}).get("cssSelector") or []
    if ".short-answer" not in selectors:
        fail("short_answer_not_speakable", f"{name}: speakable does not name .short-answer; has {selectors}")
    abstract = post.get("abstract")
    if not abstract:
        fail("short_answer_no_abstract", f"{name}: BlogPosting carries no abstract")
    else:
        needle = sc.folded(re.sub(r"\s+", " ", abstract).strip())[:120]
        if needle not in sc.visible_text(text):
            fail("short_answer_no_abstract", f"{name}: abstract does not appear in the visible page")

print(f"considered {considered}, parsed {parsed}")
if not fails:
    print("no live defect behind the dead check")
for k, v in fails.items():
    print(f"\n{k}: {len(v)}")
    for d in v[:12]:
        print("   ", d[:200])
