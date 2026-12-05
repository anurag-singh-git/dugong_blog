#!/usr/bin/env python3
"""
03-add-itemlist-descriptions.py - 2026-11-24 SEO/GEO pass, writer 3 of 4.

Three of the twelve `ItemList` nodes carry no `description`, raised unchanged
on the 11-16, 11-17, 11-20, 11-21, 11-22 and 11-23 reports:

    aanya-rao.html                   Dispatches by Aanya Rao
    priya-singh.html                 Dispatches by Priya Singh
    shopify-automation-questions.html  the 529-question index

The other nine carry one, and on all nine it is the page's own `description`
verbatim: the topic guides' ItemList description, their CollectionPage
description and their meta description are one string. So the convention
already exists and three lists are outside it. An ItemList is what an answer
engine reads to decide what a collection is, and these three are the author
archives and the question index, which are the site's three largest lists.

Nothing new is published: each description is the string its own page already
carries in its meta description and in its page node.

Run after 01, so the question index's description is the corrected one.
Idempotent: reports "nothing to do" on a second run.
"""
import json
import re
import sys

sys.dont_write_bytecode = True

PAGES = (
    "aanya-rao.html",
    "priya-singh.html",
    "shopify-automation-questions.html",
)


def jsonld_nodes(text):
    for block in re.findall(
        r'<script type="application/ld\+json">(.*?)</script>', text, re.S
    ):
        doc = json.loads(block)
        for node in doc.get("@graph", [doc]) if isinstance(doc, dict) else doc:
            if isinstance(node, dict):
                yield node


def main():
    changed = 0
    for name in PAGES:
        text = open(name, encoding="utf-8").read()
        node_list = list(jsonld_nodes(text))
        item_list = next((n for n in node_list if n.get("@type") == "ItemList"), None)
        if item_list is None:
            print(f"FAIL: {name}: no ItemList node")
            return 1
        if item_list.get("description"):
            continue

        meta = re.search(r'<meta name="description" content="([^"]*)"', text)
        if not meta:
            print(f"FAIL: {name}: no meta description to copy")
            return 1
        want = __import__("html").unescape(meta.group(1))

        page = next(
            (n for n in node_list
             if n.get("@type") in ("CollectionPage", "ProfilePage", "WebPage")),
            None,
        )
        if page is None or page.get("description") != want:
            print(f"FAIL: {name}: the page node's description is not the meta "
                  "description, so there is no single string to copy")
            return 1

        # Insert after the ItemList's own "name" line, matching how the nine
        # guides order the two properties.
        at = text.find('"@type": "ItemList"')
        if at < 0:
            print(f"FAIL: {name}: could not locate the ItemList in the raw file")
            return 1
        match = re.compile(
            r'(\n(\s*)"name":\s*"(?:[^"\\]|\\.)*",)'
        ).search(text, at)
        if not match:
            print(f"FAIL: {name}: the ItemList has no name line to follow")
            return 1
        escaped = json.dumps(want)[1:-1]
        out = (
            text[: match.end(1)]
            + f'\n{match.group(2)}"description": "{escaped}",'
            + text[match.end(1):]
        )

        back = next((n for n in jsonld_nodes(out) if n.get("@type") == "ItemList"), None)
        if back is None or back.get("description") != want:
            print(f"FAIL: {name}: read-back got {back and back.get('description')!r}")
            return 1
        if len(back.get("itemListElement", [])) != len(
            item_list.get("itemListElement", [])
        ):
            print(f"FAIL: {name}: the edit moved more than the description")
            return 1

        open(name, "w", encoding="utf-8").write(out)
        changed += 1
        print(f"  {name}: ItemList {back.get('name')!r}")
        print(f"      description <- {want[:96]!r}")

    if not changed:
        print("nothing to do: every ItemList already carries a description")
    else:
        print(f"{changed} ItemList description(s) added")
    return 0


if __name__ == "__main__":
    sys.exit(main())
