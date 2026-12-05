#!/usr/bin/env python3
"""
02-align-node-name-to-document.py - 2026-11-24 SEO/GEO pass, writer 2 of 4.

The 11-16 pass gave every dispatch a `WebPage` node, and set its `name` from
the page's `<title>` rather than from the article's `headline`. On 94 of 102
dispatches the two strings happen to be equal, so nothing showed. On 8 they
are not, because `<title>` is capped at 60 characters for the search result
and is written as a short keyword form:

    headline  "How to catch the Shopify orders stuck in progress that never ship"
    name      "Fix Shopify orders stuck in progress"

Both nodes are on the same page, naming the same document, and the one a
consumer reads first names it something the article, the visible <h1>, the
og:title, the Markdown rendition and the feed all disagree with. This is the
one-fact-in-two-places drift the 10-25 length-claim finding and the 11-17
node_definition_conflict finding are both about.

`aanya-rao.html` has the same cause in its other shape: its `ProfilePage`
`name` is its `<title>` verbatim, "Aanya Rao, workflow automation research |
Dugong", so a node name carries the browser-tab suffix. `priya-singh.html`
carries the same name without it, and 10-25 settled that the suffix "belongs
to the browser tab, never to a headline rendered inside the page".

Nothing here is invented: every replacement is a string the same page already
asserts in its own `headline` or `og:title`.

Idempotent: reports "nothing to do" on a second run.
"""
import glob
import html
import json
import re
import sys

sys.dont_write_bytecode = True

SUFFIX = " | Dugong"
PAGE_TYPES = ("WebPage", "CollectionPage", "ProfilePage", "ItemPage", "AboutPage")


def unesc(value):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", value))).strip()


def jsonld_nodes(text):
    for block in re.findall(
        r'<script type="application/ld\+json">(.*?)</script>', text, re.S
    ):
        doc = json.loads(block)
        for node in doc.get("@graph", [doc]) if isinstance(doc, dict) else doc:
            if isinstance(node, dict):
                yield node


def set_name_after(text, anchor, want):
    """Replace the first "name" value that follows `anchor` in the raw file,
    so the surrounding formatting is untouched."""
    at = text.find(anchor)
    if at < 0:
        return None
    match = re.compile(r'"name":\s*"((?:[^"\\]|\\.)*)"').search(text, at)
    if not match:
        return None
    escaped = json.dumps(want)[1:-1]
    return text[:match.start()] + f'"name": "{escaped}"' + text[match.end():]


def main():
    changed = 0
    for name in sorted(glob.glob("*.html")):
        text = open(name, encoding="utf-8").read()
        if 'rel="canonical"' not in text:
            continue
        node_list = list(jsonld_nodes(text))
        page = next((n for n in node_list if n.get("@type") in PAGE_TYPES), None)
        if page is None or not page.get("name"):
            continue
        article = next(
            (n for n in node_list if n.get("@type") in ("BlogPosting", "Article")),
            None,
        )

        if article is not None and article.get("headline"):
            want = unesc(article["headline"])
            why = "the article's headline"
        elif page.get("name", "").endswith(SUFFIX):
            want = page["name"][: -len(SUFFIX)]
            why = "its own name without the browser-tab suffix"
        else:
            continue

        have = page["name"]
        if have == want:
            continue

        anchor = '"@type": "%s"' % page["@type"]
        out = set_name_after(text, anchor, want)
        if out is None:
            print(f"FAIL: {name}: could not locate the {page['@type']} name")
            return 1

        # Read back from the rewritten file rather than trusting the edit.
        back = next(
            (n for n in jsonld_nodes(out) if n.get("@type") in PAGE_TYPES), None
        )
        if back is None or back.get("name") != want:
            print(f"FAIL: {name}: read-back got {back and back.get('name')!r}")
            return 1
        if back.get("url") != page.get("url") or back.get("@id") != page.get("@id"):
            print(f"FAIL: {name}: the edit moved more than the name")
            return 1

        open(name, "w", encoding="utf-8").write(out)
        changed += 1
        print(f"  {name}")
        print(f"      was : {have!r}")
        print(f"      now : {want!r}   ({why})")

    # No page node name may keep the browser-tab suffix.
    left = []
    for name in sorted(glob.glob("*.html")):
        text = open(name, encoding="utf-8").read()
        if 'rel="canonical"' not in text:
            continue
        for node in jsonld_nodes(text):
            if node.get("@type") in PAGE_TYPES and str(
                node.get("name", "")
            ).endswith(SUFFIX):
                left.append(f"{name}: {node['name']!r}")
    if left:
        print("FAIL: a page node name still carries the tab suffix:")
        for row in left:
            print("   ", row)
        return 1

    if not changed:
        print("nothing to do: every page node already names its document the "
              "way the document does")
    else:
        print(f"{changed} page node name(s) aligned")
    return 0


if __name__ == "__main__":
    sys.exit(main())
