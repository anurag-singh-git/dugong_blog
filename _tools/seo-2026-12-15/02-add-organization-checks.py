#!/usr/bin/env python3
"""Install the four invariants that hold 01-ground-organization.py's work.

2026-12-15. The 11-29 lesson is the reason this ships in the same pass as the
edit: the publishing run's throwaway builder retypes the whole `<head>` as a
literal, so a change to index.html's graph is correct today and absent from
tomorrow's rebuild, and a head that lost the properties looks exactly like a
head that never had them. An invariant is the only mechanism on this site that
makes a head-level change stick.

    organization_without_legalname     the canonical node carries legalName
    organization_legalname_not_visible the footer says the same string
    worksfor_not_reciprocated          every worksFor is named back
    organization_employee_unresolved   every employee ref is a defined Person

The second one is the house rule that a structured value is one the visible
page already asserts, and it is what stops a later run from quietly editing the
graph's legal name to something no footer says. The fourth needs the 11-04
care: a dict holding nothing but an `@id` is a reference, not a definition, so
the employee refs cannot vouch for themselves.

    python3 02-add-organization-checks.py [checker-path]
"""
import sys

ANCHOR = ("    # Coverage, counted rather than inferred. The 12-05 lesson "
          "is that a\n")

BLOCK = '''    # ------------------------------------------- publisher identity
    # 2026-12-15. Two absences on the single canonical #organization
    # definition, which lives on index.html; the other 127 pages carry
    # deliberately partial restatements and that is the 11-19 rule.
    #
    # legalName: the node named the publisher "Dugong" while 127 of this
    # site's own footers read "Dugong AI Inc." and so does dugong.live's. The
    # one node an answer engine attributes a citation to carried a brand name
    # and no legal entity, with the string sitting in the visible page the
    # whole time. The second check ties the graph to the page, which is the
    # house rule that a structured value is one the page already asserts, and
    # is what stops a later run editing this to something no footer says.
    #
    # employee: both Person nodes have named #organization through worksFor
    # since they were written - 116 restatements for #priya-singh and 3 for
    # #aanya-rao - and the Organization named neither back. Adjacency in a
    # @graph asserts no relationship, which this file has enforced for
    # hasPart since 10-18, for the guides since 11-04, for the part nodes
    # since 11-18 and for the Blog since 12-14. A crawler could reach the
    # publisher from any of 119 author references and could not get from the
    # publisher to one author.
    # The canonical definition is the one carrying knowsAbout. Measured on
    # 2026-12-15 across all 128 pages: 463 bare @id references, 126 partial
    # restatements holding exactly (logo, name, url), and one node holding
    # (description, knowsAbout, logo, name, sameAs, url), on index.html. The
    # first version of this check keyed on `logo` and read the LAST of the
    # 127 nodes that carry one, which is a partial restatement, and so
    # reported the defect it had just fixed - the 12-08 lesson that a count
    # taken after the wrong discriminator is a subset, not coverage.
    ORG_LEGAL_NAME = "Dugong AI Inc."
    _org_id = BASE + "#organization"
    _org_canon = []
    _persons_defined, _worksfor = set(), {}
    for _name in sorted(rendered):
        _stack = list(nodes(docs[_name]))
        while _stack:
            _o = _stack.pop()
            if isinstance(_o, dict):
                if _o.get("@id") == _org_id and "knowsAbout" in _o:
                    _org_canon.append((_name, _o))
                if _o.get("@type") == "Person" and "@id" in _o:
                    # A dict holding nothing but an @id is a reference, not a
                    # definition; counting it would let a reference vouch for
                    # itself, which is the 11-04 ListItem lesson.
                    if len(_o) > 2:
                        _persons_defined.add(_o["@id"])
                    _w = _o.get("worksFor")
                    if isinstance(_w, dict) and _w.get("@id") == _org_id:
                        _worksfor.setdefault(_o["@id"], _name)
                _stack.extend(list(_o.values()))
            elif isinstance(_o, list):
                _stack.extend(list(_o))

    if len(_org_canon) != 1:
        # Unparseable rather than absent is still a failure, which is the
        # 12-07 rule: a check that reports nothing because it found nothing
        # to read is the same as no check at all.
        fail("organization_without_legalname",
             "expected exactly 1 canonical %s definition (the one carrying "
             "knowsAbout) across the %d rendered pages and found %d, so the "
             "publisher identity was NOT checked"
             % (_org_id, len(rendered), len(_org_canon)))
    else:
        _org_page, _org = _org_canon[0]
        _legal = _org.get("legalName")
        if not _legal:
            fail("organization_without_legalname",
                 "%s: %s carries no legalName, while the footer says %r on "
                 "the pages that have one" % (_org_page, _org_id,
                                              ORG_LEGAL_NAME))
        elif _legal != ORG_LEGAL_NAME:
            fail("organization_without_legalname",
                 "%s: %s says legalName %r against %r in the footer"
                 % (_org_page, _org_id, _legal, ORG_LEGAL_NAME))
        else:
            # The string has to be one a reader is shown, not only one the
            # graph asserts, so this reads visible_text and not the raw file.
            # The first version read the raw file and could not fail: the
            # JSON-LD block it was checking is itself in those bytes, so the
            # graph vouched for its own visibility. Planted by stripping the
            # footer string from all 127 pages and watching nothing fire,
            # which is the 11-04 self-vouching lesson in a new place.
            #
            # The boundary matters as much as the source. folded() drops the
            # period, so a plain substring test for "dugong ai inc" also
            # matches "Dugong AI Incorporated". The bound is written as a
            # pair of lookarounds over the only characters folded() can emit
            # rather than as a word-boundary escape, because the first
            # version of this writer put a literal backspace byte in the
            # pattern: the escape did not survive being written through a
            # generator, the check then matched nothing, and it fired on a
            # clean tree. A pattern with no backslash in it cannot do that.
            # 404.html carries no footer and is exempt by the count being
            # over pages that say it rather than over all of them.
            _legal_pat = re.compile(
                "(?<![a-z0-9])" + re.escape(folded(ORG_LEGAL_NAME))
                + "(?![a-z0-9])")
            _seen_in_page = sum(
                1 for _n in sorted(rendered)
                if _legal_pat.search(visible_text(read(_n))))
            if _seen_in_page == 0:
                fail("organization_legalname_not_visible",
                     "%s declares legalName %r and not one of the %d "
                     "rendered pages says it anywhere a reader can see"
                     % (_org_id, ORG_LEGAL_NAME, len(rendered)))
            else:
                notes.append(
                    "publisher identity: %s carries legalName %r, visible on "
                    "%d of %d rendered pages"
                    % (_org_id, ORG_LEGAL_NAME, _seen_in_page, len(rendered)))

        _employee = _org.get("employee")
        _employee = _employee if isinstance(_employee, list) else (
            [_employee] if isinstance(_employee, dict) else [])
        _employee_ids = {e.get("@id") for e in _employee
                         if isinstance(e, dict) and e.get("@id")}
        for _pid, _where in sorted(_worksfor.items()):
            if _pid not in _employee_ids:
                fail("worksfor_not_reciprocated",
                     "%s says it worksFor %s (on %s among others) and %s "
                     "does not name it in employee"
                     % (_pid, _org_id, _where, _org_id))
        for _eid in sorted(_employee_ids):
            if _eid not in _persons_defined:
                fail("organization_employee_unresolved",
                     "%s: employee names %s, which no page on this site "
                     "defines as a Person" % (_org_page, _eid))

'''


def main(path="_tools/seo-check.py"):
    src = open(path, encoding="utf-8").read()

    if "worksfor_not_reciprocated" in src:
        print("%s: already installed, nothing to do" % path)
        return 0
    if src.count(ANCHOR) != 1:
        print("%s: expected exactly 1 coverage anchor, found %d"
              % (path, src.count(ANCHOR)), file=sys.stderr)
        return 1

    src = src.replace(ANCHOR, BLOCK + ANCHOR, 1)
    assert src.count("worksfor_not_reciprocated") == 1, "the fail() call"
    assert src.count("organization_without_legalname") == 3, "two branches + guard"
    open(path, "w", encoding="utf-8").write(src)
    print("%s: four publisher-identity invariants installed" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "_tools/seo-check.py"))
