#!/usr/bin/env python3
"""
Installs the three invariants the 2026-11-25 pass earned.

All three were tested by planting the defect in a scratch tree and watching the
checker stay green, which is the only way to know a check is missing rather
than to believe it:

  article_section_not_card_tag      the lead essay really was filed as Research
  archive_date_range_claim          priya-singh.html really did claim OCT 24
  breadcrumb_guide_not_collection   renaming a breadcrumb guide crumb was silent

The first two are the defects this pass fixed. The third is the same shape and
holds on the tree today; it is installed because the planted version of it went
unnoticed, and a fact that nothing reads is one publishing run away from being
wrong.
"""
import py_compile
import re
import sys
import tempfile

TARGET = "_tools/seo-check.py"
ANCHOR = "    # --------------------------------------------------------------- report"

BLOCK = '''
    # --------------------------------------- section, range and guide naming
    # A dispatch states its section in four renditions at once: the
    # <meta property="article:section">, the BlogPosting articleSection, the
    # <category> of its feed item and the "- Section:" line of its Markdown
    # twin. Nothing had ever read any of them. On 2026-11-25 all four were read
    # for the first time and 103 of 104 dispatches were right: "research" is
    # the site's content-type pill and 6,437 cards carry it, so a uniform
    # "Research" is the convention rather than drift. The exception was the one
    # page where it mattered. the-death-of-the-drag-and-drop-builder.html is
    # the site's lead essay, labelled "essay" by both cards that link to it and
    # by the homepage tag filter, and all four of its machine-readable
    # renditions filed it as Research. articleSection is what places a document
    # in a publication's taxonomy, so the only non-research piece on the site
    # was invisible as one to every engine that reads the field.
    #
    # The pill is the authority because it is the rendition a reader sees.
    # The window is 20,000 characters because the longest card body carrying a
    # pill on the site today is 2,780, and a 2,600 bound silently missed the
    # homepage featured card during this pass's own planted-defect run. The
    # match is still non-greedy to the first </a>, so a wider bound cannot
    # reach into the next card.
    _pill = {}
    for _name in rendered:
        _page = read(_name)
        for _m in re.finditer(r'<a[^>]+href="([a-z0-9\\-]+\\.html)"[^>]*>(.{0,20000}?)</a>',
                              _page, re.S):
            _target = _m.group(1)
            if _target not in posts:
                continue
            _tag = re.search(r'class="tag tag-([a-z]+)">([^<]+)<', _m.group(2))
            if _tag:
                _pill.setdefault(_target, {}).setdefault(_tag.group(2).strip(), set()).add(_name)
    for _name in posts:
        _labels = _pill.get(_name)
        if not _labels:
            fail("article_section_no_card_tag",
                 f"{_name}: no card anywhere links to it with a content-type pill, "
                 f"so its section field is grounded in nothing")
            continue
        if len(_labels) > 1:
            _shown = []
            for _k, _v in sorted(_labels.items()):
                _pages = sorted(_v)
                _where = ", ".join(_pages[:3]) + (
                    f" and {len(_pages) - 3} more" if len(_pages) > 3 else "")
                _shown.append(f"{_k!r} on {len(_pages)} card(s) ({_where})")
            fail("card_tag_two_labels",
                 f"{_name}: cards disagree about what it is: " + "; ".join(_shown))
            continue
        _label = next(iter(_labels))
        _page = read(_name)
        _said = {}
        _meta = re.search(r'property="article:section" content="([^"]*)"', _page)
        if _meta:
            _said["meta article:section"] = _meta.group(1)
        for _node in nodes(docs[_name]):
            if _node.get("@type") in ("BlogPosting", "Article") and _node.get("articleSection"):
                _said["articleSection"] = _node["articleSection"]
        _md = "md/" + _name.replace(".html", ".md")
        if os.path.exists(_md):
            _line = re.search(r"^- Section: (.+)$", read(_md), re.M)
            if _line:
                _said["md Section line"] = _line.group(1).strip()
        for _item in items:
            _link = _item.find("link")
            if _link is not None and (_link.text or "").endswith("/" + _name):
                _cat = _item.find("category")
                if _cat is not None:
                    _said["feed category"] = (_cat.text or "").strip()
        for _where, _value in sorted(_said.items()):
            if _value.lower() != _label.lower():
                fail("article_section_not_card_tag",
                     f"{_name} ({_where}): says {_value!r}, every card that links to it "
                     f"says {_label!r}")

    # Nine pages write a date range beside a list of dispatches they own: the
    # eight topic guides and the two author archives. On 2026-11-25 the ranges
    # were read against those lists for the first time. The eight guides agreed
    # exactly. priya-singh.html claimed MAY 28 2026 -> OCT 24 2026 while the
    # first card ten lines below it was dated NOV 25 and 12 of her dispatches
    # had shipped after the date the masthead named as her last. The publishing
    # run had rewritten that page the same morning and updated the count beside
    # the range without touching the range, which is the 2026-11-24 shape: a
    # number written twice on one page disagreeing with itself. The 2026-10-24
    # rule was "every count a page writes next to a list it owns agrees with
    # that list"; a date range is a count of a different kind and was outside
    # it.
    _months = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
    _published = {}
    for _name in posts:
        for _node in nodes(docs[_name]):
            if _node.get("@type") == "BlogPosting" and _node.get("datePublished"):
                _published[_name] = _node["datePublished"][:10]
    for _name in rendered:
        _page = read(_name)
        for _m in re.finditer(r"([A-Z]{3} \\d\\d(?: \\d{4})?) &rarr; ([A-Z]{3} \\d\\d \\d{4})",
                              _page):
            _linked = [_u for _u in set(re.findall(r'href="([a-z0-9\\-]+\\.html)"', _page))
                       if _u in _published]
            if not _linked:
                fail("archive_date_range_claim",
                     f"{_name}: writes the range {_m.group(1)} -> {_m.group(2)} "
                     f"and links no dated dispatch")
                continue
            _dates = sorted(_published[_u] for _u in _linked)
            def _stamp(_iso):
                _y, _mo, _d = _iso.split("-")
                return f"{_months[int(_mo) - 1]} {_d} {_y}"
            _want_start, _want_end = _stamp(_dates[0]), _stamp(_dates[-1])
            _have_start = _m.group(1)
            if len(_have_start) <= 6:
                _have_start = f"{_have_start} {_want_start[-4:]}"
            if _have_start != _want_start:
                fail("archive_date_range_claim",
                     f"{_name}: range starts {_have_start}, its own "
                     f"{len(_dates)} dated dispatches start {_want_start}")
            if _m.group(2) != _want_end:
                fail("archive_date_range_claim",
                     f"{_name}: range ends {_m.group(2)}, its own "
                     f"{len(_dates)} dated dispatches end {_want_end}")

    # A dispatch names its guide twice: the BlogPosting's isPartOf
    # CollectionPage and the middle crumb of its BreadcrumbList. Both carry a
    # name and a url. On 2026-11-25 all 103 filed dispatches agreed, and
    # renaming one crumb in a scratch tree changed nothing the checker noticed.
    # The 2026-11-24 pass found nine page nodes naming their document something
    # the document does not call itself; this is the same hole one level up,
    # where the thing being named is the guide rather than the article.
    for _name in posts:
        _art = None
        _crumbs = []
        for _node in nodes(docs[_name]):
            if _node.get("@type") == "BlogPosting":
                _art = _node
            if _node.get("@type") == "BreadcrumbList":
                _crumbs = _node.get("itemListElement", []) or []
        if _art is None:
            continue
        _part = _art.get("isPartOf") or []
        if isinstance(_part, dict):
            _part = [_part]
        _cols = [_p for _p in _part if isinstance(_p, dict)
                 and _p.get("@type") == "CollectionPage"]
        if not _cols:
            continue
        if len(_cols) > 1:
            fail("breadcrumb_guide_not_collection",
                 f"{_name}: isPartOf names {len(_cols)} CollectionPages")
            continue
        _col = _cols[0]
        _col_url = (_col.get("url") or "").rstrip("/")
        _hit = []
        for _c in _crumbs:
            _it = _c.get("item")
            _url = _it if isinstance(_it, str) else (_it or {}).get("@id") or ""
            if _url.rstrip("/") == _col_url:
                _hit.append(_c)
        if not _hit:
            fail("breadcrumb_guide_not_collection",
                 f"{_name}: isPartOf names the guide {_col.get('name')!r} at "
                 f"{_col_url}, and no breadcrumb crumb points there")
            continue
        if _hit[0].get("name") != _col.get("name"):
            fail("breadcrumb_guide_not_collection",
                 f"{_name}: breadcrumb calls its guide {_hit[0].get('name')!r}, "
                 f"isPartOf calls the same url {_col.get('name')!r}")

'''


def main():
    with open(TARGET, encoding="utf-8") as handle:
        source = handle.read()

    installed = [k for k in ("article_section_not_card_tag", "archive_date_range_claim",
                             "breadcrumb_guide_not_collection") if k in source]
    if len(installed) == 3:
        print("03-add-section-and-range-invariants: already installed, nothing to do")
        return 0
    if installed:
        print(f"03-add-section-and-range-invariants: REFUSED - partially installed "
              f"({installed}); fix by hand")
        return 1
    if source.count(ANCHOR) != 1:
        print(f"03-add-section-and-range-invariants: REFUSED - the report anchor appears "
              f"{source.count(ANCHOR)} times")
        return 1
    if "import os" not in source:
        print("03-add-section-and-range-invariants: REFUSED - checker does not import os")
        return 1

    patched = source.replace(ANCHOR, BLOCK + ANCHOR, 1)

    # refuse to leave a checker on disk that will not compile
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False,
                                     encoding="utf-8") as tmp:
        tmp.write(patched)
        probe = tmp.name
    try:
        py_compile.compile(probe, cfile=probe + "c", doraise=True)
    except py_compile.PyCompileError as exc:
        print(f"03-add-section-and-range-invariants: REFUSED - patched checker "
              f"does not compile: {exc}")
        return 1

    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(patched)

    with open(TARGET, encoding="utf-8") as handle:
        back = handle.read()
    for key in ("article_section_not_card_tag", "archive_date_range_claim",
                "breadcrumb_guide_not_collection"):
        if key not in back:
            print(f"03-add-section-and-range-invariants: REFUSED - read-back lost {key}")
            return 1
    if len(back) <= len(source):
        print("03-add-section-and-range-invariants: REFUSED - read-back did not grow")
        return 1
    print(f"03-add-section-and-range-invariants: installed 3 invariants "
          f"({len(source)} -> {len(back)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
