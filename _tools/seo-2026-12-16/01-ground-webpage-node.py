#!/usr/bin/env python3
"""Give every dispatch's page node a publisher and a description.

2026-12-16. Measured across all 129 rendered pages by dumping each page's own
canonical page node rather than counting instances, which is the 12-15 rule and
is what found this: the first measurement keyed on `@type` and read the
restatements, reporting 115 of 116, because `WebPage` is restated on every page
that references one.

Against each page's own node, identified by `url` equal to the page's own
canonical url:

    CollectionPage   9 of 9    carry publisher and description
    ProfilePage      2 of 2    carry publisher and description
    WebPage        116        carry NEITHER

So all 11 non-dispatch page nodes have carried both since they were written and
not one of the 116 dispatches does. The 11-16 pass gave the dispatches a
`WebPage` node and set `url`, `name`, `inLanguage`, `isPartOf`,
`primaryImageOfPage`, `mainEntity`, `breadcrumb` and both dates; nothing has
read the node since against the convention its own siblings keep.

This is the node `mainEntityOfPage` points at, so it is the one a consumer
resolving "what page is this" lands on, and on 116 of 127 it said what kind of
page it is and when it changed and nothing about who published it or what it is
about. A property 11 of 11 siblings carry is a convention, and a convention
nothing reads is the drift this file exists to catch - the 11-19 `headline`
rule, in the node type that has the most of them.

Nothing new is published by either value:

- `description` is the page's own `<meta name="description">`, verbatim, which
  is the string the 11 siblings carry and is already this page's
  `og:description` and `twitter:description`. It is deliberately NOT the
  `BlogPosting.description`, which on a dispatch is the article's opening
  paragraph and a different string; the page node describes the page.

- `publisher` is a bare `@id` reference to `#organization`, which every one of
  these pages already defines in the same graph through `BlogPosting.publisher`.
  The 11 siblings carry the five-line partial restatement instead. A bare
  reference is the 12-14 and 12-15 precedent and is deliberate here: a
  restatement is one more thing that can drift, which is what
  `node_definition_conflict` (11-17) and `node_list_conflict` (11-20) exist to
  catch, and the node is defined in this very graph so a reference resolves.

Both values are pinned by invariants installed in the same pass, which is the
11-29 rule: each publishing run retypes the whole `<head>` as a literal inside
its own throwaway builder and the JSON-LD sits at line 42, inside the head, so
an edit to 116 heads reaches tomorrow's dispatch only if the checker makes it.

Idempotent by an explicit per-page marker rather than a `new in h` test, which
is the 11-24 lesson for an edit that inserts siblings: the old text survives
the edit, so `new in h and old not in h` can never be true.

    python3 01-ground-webpage-node.py [tree-dir]
"""
import glob
import json
import os
import re
import sys

BASE = "https://blog.dugong.live/"
ORG = BASE + "#organization"

PUBLISHER = (
    '      "publisher": {\n'
    '        "@id": "' + ORG + '"\n'
    '      },\n'
)


def node_span(html, page):
    """The text span of this page's own #webpage node, by brace matching.

    Keyed on the @type/@id PAIR, not on the @id alone. The first version of
    this function keyed on the @id and found two matches on every page, so it
    returned None for all 116 and reported "0 written" on a tree that needed
    116 edits. The second occurrence is `mainEntityOfPage` on the BlogPosting,
    which references this node: a dict holding nothing but an `@id` is a
    reference and not a definition, which is the 11-04 `ListItem` lesson and
    the 12-15 one, arriving here as a writer that could not find its own
    target. Returns (start, end) or None.
    """
    key = '"@type": "WebPage",\n      "@id": "%s%s#webpage"' % (BASE, page)
    if html.count(key) != 1:
        return None
    i = html.index(key)
    start = html.rindex("{", 0, i)
    depth = 0
    j = start
    while j < len(html):
        if html[j] == "{":
            depth += 1
        elif html[j] == "}":
            depth -= 1
            if depth == 0:
                return start, j + 1
        j += 1
    return None


def main(root="."):
    written = 0
    skipped = 0
    failed = 0
    for path in sorted(glob.glob(os.path.join(root, "*.html"))):
        page = os.path.basename(path)
        html = open(path, encoding="utf-8").read()
        low = html.lower()
        if 'meta http-equiv="refresh"' in low or "location.replace" in html:
            continue
        span = node_span(html, page)
        if span is None:
            continue
        start, end = span
        node = html[start:end]

        # Idempotence marker: this page's node already carries the reference.
        if '"publisher"' in node and '"description"' in node:
            skipped += 1
            continue
        if '"publisher"' in node or '"description"' in node:
            print("%s: node carries one of the two already; refusing to guess"
                  % page, file=sys.stderr)
            failed += 1
            continue

        m = re.search(r'<meta name="description" content="([^"]*)"', html)
        if not m or not m.group(1).strip():
            print("%s: no meta description to copy" % page, file=sys.stderr)
            failed += 1
            continue
        desc = m.group(1)

        # Exactly one property-level "name" line, asserted by the probe across
        # all 116 and re-asserted here: the nested isPartOf name is indented
        # eight spaces and cannot match.
        names = re.findall(r'\n      "name": [^\n]*\n', node)
        if len(names) != 1:
            print("%s: expected 1 property-level name line, found %d"
                  % (page, len(names)), file=sys.stderr)
            failed += 1
            continue

        insert = (
            names[0]
            + '      "description": ' + json.dumps(desc) + ',\n'
            + PUBLISHER
        )
        new_node = node.replace(names[0], insert, 1)

        # Assert the edit landed, and that the node still parses on its own,
        # before anything is written. The 12-08 lesson: a malformed edit that
        # breaks the document fires jsonld_invalid and looks like a different
        # defect entirely.
        parsed = json.loads(new_node)
        assert parsed.get("description") == desc, page
        assert parsed.get("publisher") == {"@id": ORG}, page

        html = html[:start] + new_node + html[end:]
        open(path, "w", encoding="utf-8").write(html)
        written += 1

    print("webpage nodes: %d written, %d already carried both, %d refused"
          % (written, skipped, failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
