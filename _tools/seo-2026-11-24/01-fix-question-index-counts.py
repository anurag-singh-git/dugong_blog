#!/usr/bin/env python3
"""
01-fix-question-index-counts.py - 2026-11-24 SEO/GEO pass, writer 1 of 4.

shopify-automation-questions.html states its own size three times and two of
the three were stale:

    masthead  "529 QUESTIONS . 101 DISPATCHES"   correct
    dek       "across 88 Dugong field dispatches"   13 short
    body      "collects all 451 of them"            78 short

The dek is not only visible prose: it is the page's meta description, its
og:description, its twitter:description and the `description` of its
CollectionPage and of its ItemList, so one stale number is the string a search
result shows and the string an answer engine reads for the one page on this
site whose whole purpose is to index every question the archive answers.

The 10-24 pass added "every count a page writes next to a list it owns agrees
with that list" and read the masthead and the guide headings. It never read a
dek or a sentence of body prose, which is how 88 survived the pass that
corrected the masthead beside it.

Both true values are read off the page's own list rather than chosen:
    dispatches = distinct pages its #faq-N links target
    questions  = length of its own ItemList

Idempotent: reports "nothing to do" when the stale spellings are gone.
"""
import json
import re
import sys

sys.dont_write_bytecode = True

PAGE = "shopify-automation-questions.html"


def jsonld_nodes(text):
    for block in re.findall(
        r'<script type="application/ld\+json">(.*?)</script>', text, re.S
    ):
        doc = json.loads(block)
        for node in doc.get("@graph", [doc]) if isinstance(doc, dict) else doc:
            if isinstance(node, dict):
                yield node


def main():
    text = open(PAGE, encoding="utf-8").read()

    dispatches = len(set(re.findall(r'href="/?([a-z0-9\-]+)\.html#faq-', text)))
    questions = 0
    for node in jsonld_nodes(text):
        if node.get("@type") == "ItemList":
            questions = len(node.get("itemListElement", []))
    if not dispatches or not questions:
        print("FAIL: could not read the page's own list "
              f"(dispatches={dispatches}, questions={questions})")
        return 1
    print(f"the page's own list: {questions} questions over {dispatches} dispatches")

    edits = []
    # The dek, in all five places it is written.
    for found, want in re.findall(
        r"\b(\d[\d,]*)(\s+Dugong field dispatches)\b", text
    ):
        if found != str(dispatches):
            edits.append((found + want, str(dispatches) + want))
    # The body sentence that counts the questions.
    for found in re.findall(r"collects all (\d[\d,]*) of them", text):
        if found != str(questions):
            edits.append((f"collects all {found} of them",
                          f"collects all {questions} of them"))

    edits = sorted(set(edits))
    if not edits:
        print("nothing to do: every count the page writes already agrees "
              "with the list it owns")
        return 0

    out = text
    for old, new in edits:
        count = out.count(old)
        out = out.replace(old, new)
        print(f"  {old!r} -> {new!r}  ({count} occurrence(s))")

    # Read back: no stale spelling left, and the description stays inside the
    # 70-165 band the checker enforces.
    for old, _ in edits:
        if old in out:
            print(f"FAIL: {old!r} survived the substitution")
            return 1
    desc = re.search(r'<meta name="description" content="([^"]*)"', out)
    if desc and not 70 <= len(desc.group(1)) <= 165:
        print(f"FAIL: meta description is now {len(desc.group(1))} chars, "
              "outside the 70-165 band")
        return 1
    for node in jsonld_nodes(out):
        pass  # parses, or this raises

    open(PAGE, "w", encoding="utf-8").write(out)
    print(f"wrote {PAGE}: {len(edits)} distinct substitution(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
