#!/usr/bin/env python3
"""Install the four invariants that hold the page node's publisher and description.

2026-12-16. Installed in the same pass as the edit, which is the 11-29 rule:
each publishing run retypes the whole `<head>` as a literal inside its own
throwaway builder, the JSON-LD sits inside that head, and an invariant is the
only thing on this site that makes a head-level change stick.

    pagenode_without_publisher            every page's own page node has one
    pagenode_publisher_unresolved         and it resolves to a defined node
    pagenode_without_description          every page's own page node has one
    pagenode_description_not_page_desc    and it is the page's own meta desc

    python3 02-add-webpage-checks.py [tree-dir]
"""
import os
import re
import sys

ANCHOR = "    # Coverage, counted rather than inferred."

BLOCK = '''    # ------------------------------------------ page node, publisher + about
    # 2026-12-16. Measured by dumping each page's own canonical page node
    # rather than counting node instances, which is the 12-15 rule: the first
    # measurement keyed on @type, read the restatements, and reported 115 of
    # 116, because WebPage is restated on every page that references one.
    #
    # Against each page's own node, the one whose url is the page's own
    # canonical url: all 9 CollectionPage and both ProfilePage nodes have
    # carried publisher and description since they were written, and not one
    # of the 116 dispatch WebPage nodes carried either. The 11-16 pass gave
    # the dispatches this node and set url, name, inLanguage, isPartOf,
    # primaryImageOfPage, mainEntity, breadcrumb and both dates; nothing has
    # read it since against the convention its own siblings keep. A property
    # 11 of 11 siblings carry is a convention, and a convention nothing reads
    # is the drift this file exists to catch, which is the 11-19 headline
    # rule in the node type that has the most siblings.
    #
    # This is the node mainEntityOfPage points at, so it is what a consumer
    # resolving "what page is this" lands on, and on 116 of 127 it declared
    # the page type and its dates and said nothing about who published it or
    # what it is about.
    #
    # Neither value is new. description is the page's own meta description
    # verbatim, which is what the 11 siblings carry and is already this
    # page's og:description and twitter:description; it is deliberately NOT
    # BlogPosting.description, which on a dispatch is the article's opening
    # paragraph and a different string. publisher is a bare @id reference,
    # the 12-14 and 12-15 precedent, because every one of these pages already
    # defines #organization in the same graph through BlogPosting.publisher
    # and a restatement is one more thing that can drift.
    _PAGE_NODE_TYPES = ("WebPage", "CollectionPage", "ProfilePage")
    _orgs_defined = set()
    _own_page_nodes = {}
    for _name in sorted(rendered):
        _want = expected_url(_name)
        for _o in nodes(docs[_name]):
            _t = _o.get("@type")
            # A dict holding nothing but @type and @id is a reference, not a
            # definition; counting one would let a reference vouch for
            # itself, which is the 11-04 ListItem lesson. The writer for this
            # edit learned the same thing the hard way: its first version
            # keyed the node span on the @id alone, matched this page node
            # AND the mainEntityOfPage reference to it, and so found nothing
            # to edit on all 116 pages.
            if _t == "Organization" and _o.get("@id") and len(_o) > 2:
                _orgs_defined.add(_o["@id"])
            if _t in _PAGE_NODE_TYPES and _o.get("url") == _want and len(_o) > 2:
                _own_page_nodes[_name] = _o

    if len(_own_page_nodes) == 0:
        # Unparseable rather than absent is still a failure, the 12-07 rule.
        fail("pagenode_without_publisher",
             "found no page node of any of %s whose url is its own page, "
             "across the %d rendered pages, so the page nodes were NOT "
             "checked" % (", ".join(_PAGE_NODE_TYPES), len(rendered)))
    _pagenode_seen = 0
    for _name in sorted(_own_page_nodes):
        _o = _own_page_nodes[_name]
        _pagenode_seen += 1
        _pub = _o.get("publisher")
        if not _pub:
            fail("pagenode_without_publisher",
                 "%s: %s carries no publisher, while all %d CollectionPage "
                 "and ProfilePage nodes on this site carry one"
                 % (_name, _o.get("@id"), 11))
        else:
            _pid = _pub.get("@id") if isinstance(_pub, dict) else None
            if not _pid:
                fail("pagenode_publisher_unresolved",
                     "%s: %s names a publisher that is not a node with an "
                     "@id: %r" % (_name, _o.get("@id"), _pub))
            elif _pid not in _orgs_defined:
                fail("pagenode_publisher_unresolved",
                     "%s: %s names publisher %s, which no page on this site "
                     "defines as an Organization" % (_name, _o.get("@id"),
                                                     _pid))
        _desc = _o.get("description")
        _meta = re.search(r'<meta name="description" content="([^"]*)"',
                          read(_name))
        if not _desc:
            fail("pagenode_without_description",
                 "%s: %s carries no description, while all %d CollectionPage "
                 "and ProfilePage nodes on this site carry one and it is "
                 "their own meta description" % (_name, _o.get("@id"), 11))
        elif _meta and _desc != _meta.group(1):
            # The house rule is that a structured value is one the page
            # already asserts. This is what stops a later run writing a
            # description into the graph that the page itself does not say,
            # which is the 10-18 defect shape.
            fail("pagenode_description_not_page_desc",
                 "%s: %s says description %r against the page's own meta "
                 "description %r" % (_name, _o.get("@id"), _desc[:60],
                                     _meta.group(1)[:60]))
    if _pagenode_seen:
        notes.append(
            "page nodes: %d of %d rendered pages define their own page node, "
            "every one carrying a publisher and its own meta description"
            % (_pagenode_seen, len(rendered)))

'''


def main(root="."):
    path = os.path.join(root, "_tools", "seo-check.py")
    src = open(path, encoding="utf-8").read()

    if "pagenode_without_publisher" in src:
        print("seo-check.py: page node checks already installed")
        return 0
    if src.count(ANCHOR) != 1:
        print("seo-check.py: expected exactly 1 anchor %r, found %d"
              % (ANCHOR, src.count(ANCHOR)), file=sys.stderr)
        return 1

    src = src.replace(ANCHOR, BLOCK + ANCHOR, 1)
    open(path, "w", encoding="utf-8").write(src)

    # The 12-15 lesson: a regex escape did not survive being written by a
    # generator and reached the file as a literal backspace byte, so the
    # check matched nothing and fired on a clean tree. Grep the installed
    # file for control bytes as the last step of the install. There is no
    # backslash in the block above for exactly this reason.
    body = open(path, "rb").read()
    bad = sorted({b for b in body if b < 9 or 11 <= b <= 12 or 14 <= b <= 31})
    if bad:
        print("seo-check.py: control bytes in the installed file: %s"
              % [hex(b) for b in bad], file=sys.stderr)
        return 1

    print("seo-check.py: 4 page node invariants installed, no control bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
