#!/usr/bin/env python3
"""Give the publisher a legal name and reciprocate the worksFor edge.

2026-12-15. Two findings of one shape, both on the single canonical
`#organization` definition, which lives on index.html. The other 127 pages
carry deliberately partial restatements (name, url), which is correct JSON-LD
and is the 11-19 rule; a site-level node's canonical definition is the one a
consumer reaches by merging on `@id`.

1. `legalName` was absent. The node named the publisher "Dugong" while 127 of
   this site's own footers read "(c) 2026 Dugong AI Inc." and dugong.live's
   footer reads the same. So the one node an answer engine attributes a
   citation to carried a brand name and no legal entity, while the string was
   sitting in the visible page on all 127. Nothing new is published here: the
   value is a string the site already asserts 127 times.

2. `employee` was absent, so the `worksFor` edge was never reciprocated. Both
   Person nodes have named `#organization` through `worksFor` since they were
   written and the Organization named neither back. That is exactly the shape
   this file has recorded four times - the article and its HowTo before 10-18,
   the guides and their dispatches before 11-04, the FAQPage and its article
   before 11-18, and the Blog and the WebSite before 12-14 - adjacency in a
   `@graph` asserts no relationship and the edge has to be written. A crawler
   merging on `@id` could reach the organization from any of 116 author
   references and could not get from the organization to a single author.

Both are written as bare `@id` references, which is the 12-14 precedent:
`#priya-singh` is defined in this very graph and `#aanya-rao` on its own page,
so a reference is all that is needed and a restatement carrying `name` and
`url` would only be a new thing that can drift.

Idempotent by an explicit per-edit marker rather than a `new in h` test, which
is the 11-24 lesson: this edit inserts siblings, so the old text survives it
and `new in h and old not in h` can never be true.

    python3 01-ground-organization.py [tree-dir]
"""
import sys
import os

BASE = "https://blog.dugong.live/"
LEGAL_NAME = "Dugong AI Inc."
AUTHORS = (BASE + "#priya-singh", BASE + "#aanya-rao")

ANCHOR = (
    '      "@type": "Organization",\n'
    '      "@id": "' + BASE + '#organization",\n'
    '      "name": "Dugong",\n'
    '      "url": "https://dugong.live",\n'
)

EMPLOYEE = (
    '      "employee": [\n'
    + ',\n'.join(
        '        {\n          "@id": "%s"\n        }' % a for a in AUTHORS)
    + '\n      ],\n'
)

REPLACEMENT = (
    '      "@type": "Organization",\n'
    '      "@id": "' + BASE + '#organization",\n'
    '      "name": "Dugong",\n'
    '      "legalName": "' + LEGAL_NAME + '",\n'
    '      "url": "https://dugong.live",\n'
    + EMPLOYEE
)


def main(root="."):
    path = os.path.join(root, "index.html")
    html = open(path, encoding="utf-8").read()

    # The anchor must be unique: the canonical definition is the only place
    # the four lines appear together. 127 restatements carry name and url
    # without the @type/@id header, so they cannot match.
    hits = html.count(ANCHOR)
    done = html.count(REPLACEMENT)

    if done == 1 and hits == 0:
        print("index.html: already grounded, nothing to do")
        return 0
    if hits != 1:
        print("index.html: expected exactly 1 canonical Organization block, "
              "found %d (and %d already written); refusing to guess"
              % (hits, done), file=sys.stderr)
        return 1

    html = html.replace(ANCHOR, REPLACEMENT, 1)

    # Assert the edit landed before writing, which is the 12-04 rule: a plant
    # or an edit that silently did nothing reads exactly like a success.
    assert html.count('"legalName": "%s"' % LEGAL_NAME) == 1, "legalName"
    for a in AUTHORS:
        assert ('"@id": "%s"' % a) in html, a
    assert html.count(EMPLOYEE) == 1, "employee block"

    open(path, "w", encoding="utf-8").write(html)
    print("index.html: legalName %r and employee edges to %d authors written"
          % (LEGAL_NAME, len(AUTHORS)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
