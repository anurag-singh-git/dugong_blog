#!/usr/bin/env python3
"""Install the 2026-12-06 invariants into seo-check.py.

Four classes, each one a surface nothing in the file had ever read. The
rationale for each is in the block itself, which is where a later run will be
standing when it needs it.

Idempotent by explicit marker, per the 2026-11-24 lesson that an edit which
appends next to an existing construct cannot be guarded by a `new in text`
test, because the old text survives the edit and the second run appends again.
"""
import os, re, sys

MARKER = "# ---- added 2026-12-06: restatements, mainEntityOfPage, feed titles, stubs"
ANCHOR = "    # --------------------------------------------------------------- report"

BLOCK = '''
    # ---- added 2026-12-06: restatements, mainEntityOfPage, feed titles, stubs
    #
    # 1. A restatement of a page-scoped node must not contradict it.
    #
    # `node_definition_conflict`, added 2026-11-17, compares the scalar
    # properties of a shared node across its definitions, and its own comment
    # says it reads only site-level `#...` ids because "a page-scoped @id is
    # covered by page_node_date_drift and the date checks above". It is not.
    # Those checks compare a page against its OWN nodes and never against
    # another page's copy of them, and index.html restates all the dispatches
    # as `blogPost` entries carrying the same `@id` as each dispatch's own
    # `#article` node. 440 restated scalars, read by nothing.
    #
    # Measured 2026-12-06, before the fix: description disagreed on 89 of 110,
    # wordCount on 86, dateModified on 75 and headline on 1, so 251 of 440
    # values on the most-crawled page on the site contradicted the definition
    # on the page the entry's own `url` names. `@id` is the only property a
    # consumer merges on, which is this project's own finding of 2026-11-17,
    # so a restatement that disagrees is not a second opinion, it is a
    # contradiction inside one graph. Same shape as `#priya-singh` carrying
    # five topics on index.html and seven on her own page (2026-11-20).
    #
    # The canonical definition is the one on the page the entry names.
    _defined = {}

    def _collect_ids(_obj, _page):
        if isinstance(_obj, dict):
            _ident = _obj.get("@id")
            if isinstance(_ident, str) and len(_obj) > 1:
                _defined.setdefault(_ident, _page)
            for _v in _obj.values():
                _collect_ids(_v, _page)
        elif isinstance(_obj, list):
            for _v in _obj:
                _collect_ids(_v, _page)

    for _rn in rendered:
        _collect_ids(docs[_rn], _rn)

    _RESTATED = ("headline", "description", "datePublished", "dateModified",
                 "wordCount", "inLanguage")
    _restate_read = 0
    for _rn in rendered:
        for _bnode in nodes(docs[_rn]):
            if _bnode.get("@type") != "Blog":
                continue
            for _entry in _bnode.get("blogPost") or []:
                if not isinstance(_entry, dict):
                    fail("blogpost_entry_not_a_node",
                         f"{_rn}: blogPost holds {_entry!r}, which names no node")
                    continue
                _eurl = _entry.get("url") or _entry.get("@id") or ""
                _eslug = _eurl.split("#")[0].rsplit("/", 1)[-1]
                if _eslug not in docs:
                    fail("blogpost_entry_unresolved",
                         f"{_rn}: blogPost entry names {_eurl!r}, "
                         f"which is not a rendered page")
                    continue
                _eart = next((_x for _x in nodes(docs[_eslug])
                              if _x.get("@id") == BASE + _eslug + "#article"),
                             None)
                if _eart is None:
                    fail("blogpost_entry_unresolved",
                         f"{_rn}: blogPost names {_eslug}, "
                         f"which defines no #article node")
                    continue
                _restate_read += 1
                for _f in _RESTATED:
                    if _f not in _entry:
                        continue
                    if _entry[_f] != _eart.get(_f):
                        fail("blogpost_restatement_drift",
                             f"{_rn}: {_eslug} {_f} is {_entry[_f]!r} in the "
                             f"restatement and {_eart.get(_f)!r} on the page "
                             f"it names")
    if "index.html" in rendered and not _restate_read:
        fail("blogpost_restatement_drift",
             "index.html: no blogPost entry resolved to an article node, so "
             "this check read nothing, which is the same as no check at all")

    # 2. mainEntityOfPage names a node, everywhere, not only on a dispatch.
    #
    # The 2026-11-16 pass found 94 dispatches whose `mainEntityOfPage` held
    # "a bare URL string, which names a document rather than a node", gave
    # each dispatch a `WebPage` at `#webpage`, and installed
    # `mainentityofpage_not_node` - which compares a dispatch's `#article`
    # against its own `#webpage` and reads nothing else.
    #
    # 113 bare strings survived in the two places it never looked: all 110 of
    # index.html's `blogPost` restatements, and the `Person` nodes
    # (`#priya-singh` on index.html and on her own page, `#aanya-rao` on
    # hers). So the homepage named 110 documents and not one node while the
    # 110 pages themselves named the node. A reference that resolves to
    # nothing is the 2026-11-04 `listitem_item_unresolved` defect, so the
    # resolution half is checked too, and a dict holding nothing but an `@id`
    # is a reference rather than a definition and cannot vouch for itself.
    _meop_seen = []

    def _check_meop(_obj, _page):
        if isinstance(_obj, dict):
            if "mainEntityOfPage" in _obj:
                _v = _obj["mainEntityOfPage"]
                _owner = _obj.get("@id", "(anonymous %s)" % _obj.get("@type"))
                _meop_seen.append(_owner)
                if isinstance(_v, str):
                    fail("mainentityofpage_bare_string",
                         f"{_page}: {_owner} names the document {_v!r} "
                         f"rather than the node that page defines for itself")
                elif isinstance(_v, dict):
                    _ref = _v.get("@id")
                    if not _ref:
                        fail("mainentityofpage_bare_string",
                             f"{_page}: {_owner} mainEntityOfPage carries "
                             f"no @id")
                    elif _ref not in _defined:
                        fail("mainentityofpage_unresolved",
                             f"{_page}: {_owner} mainEntityOfPage is {_ref}, "
                             f"which no page on the site defines")
                else:
                    fail("mainentityofpage_bare_string",
                         f"{_page}: {_owner} mainEntityOfPage is a "
                         f"{type(_v).__name__}")
            for _v in _obj.values():
                _check_meop(_v, _page)
        elif isinstance(_obj, list):
            for _v in _obj:
                _check_meop(_v, _page)

    for _rn in rendered:
        _check_meop(docs[_rn], _rn)
    if not _meop_seen:
        fail("mainentityofpage_bare_string",
             "no mainEntityOfPage anywhere on the site, so this check read "
             "nothing")

    # 3. A feed item titles its document the way the document does.
    #
    # `feed_count`, `feed_ghost`, `feed_date_in_future` and
    # `feed_date_unparseable` read the feed's membership and its dates and
    # nothing had ever read an item's `<title>`. The 2026-11-20 pass recorded
    # why that matters: the feed writes its own editorial summary rather than
    # a copy of the page, so it is the one rendition that can disagree with
    # the other four and nothing had read it.
    #
    # 109 of 110 carried the article node's `headline`, which is also the
    # `og:title`, the visible `<h1>` and the md rendition's `# ` line. One
    # carried the page's 60-character `<title>` instead, and a feed reader
    # shows the title and nothing else. The `<description>` is deliberately
    # the feed's own copy and is not read here.
    _feed_titles_read = 0
    for _fitem in items:
        _flink = (_fitem.findtext("link") or "").strip()
        _ftitle = (_fitem.findtext("title") or "").strip()
        _fslug = _flink.split("#")[0].rsplit("/", 1)[-1]
        if _fslug not in docs:
            continue
        _fart = next((_x for _x in nodes(docs[_fslug])
                      if _x.get("@id") == BASE + _fslug + "#article"), None)
        if _fart is None or not _fart.get("headline"):
            continue
        _feed_titles_read += 1
        if _ftitle != _fart["headline"]:
            fail("feed_title_not_headline",
                 f"{_fslug}: the feed titles it {_ftitle!r} and the article "
                 f"node headlines it {_fart['headline']!r}")
    if items and not _feed_titles_read:
        fail("feed_title_not_headline",
             "no feed item resolved to an article node, so this check read "
             "nothing")

    # 4. A redirect stub forwards somewhere real and names it canonically.
    #
    # The 82 tagline stubs are 40% of the HTML files here and the checker read
    # them for one thing: that the sitemap does not list them. Nothing read a
    # stub's target, its canonical, its robots directive or either of the two
    # names it writes. They are not throwaway - the 2026-11-23 pass settled
    # `card_title_two_targets` by appealing to them as "the one published
    # record of which name belongs to which document", and that record was
    # unread.
    #
    # On arrival the `<title>` was the target's og:title on 76 of 82, the
    # target's 60-character `<title>` on 5, and on one it was neither: a
    # published URL naming a document a name the document uses nowhere, which
    # is the 2026-11-24 `page_node_name_not_headline` finding in a file
    # nothing reads. Names are compared with entities resolved, so a stub
    # spelling an apostrophe `&#x27;` where the target writes it literally is
    # the same name: the `glyph()` rule of 2026-12-05.
    #
    # `noindex` is checked because a stub that can be indexed is a thin
    # duplicate of the page it forwards to, and there are 82 of them.
    _stub_read = 0
    for _sname in sorted(stubs):
        _sraw = read(_sname)
        _stgt = stub_target.get(_sname)
        if not _stgt:
            fail("stub_without_target",
                 f"{_sname}: no parseable meta refresh target")
            continue
        if _stgt in stubs:
            fail("stub_target_is_stub",
                 f"{_sname}: forwards to another stub, {_stgt}")
            continue
        if _stgt not in docs:
            fail("stub_target_missing",
                 f"{_sname}: forwards to {_stgt}, which is not a rendered "
                 f"page")
            continue
        _swant_url = BASE + _stgt
        _scan = re.search(r'<link rel="canonical" href="([^"]*)"', _sraw)
        if not _scan or _scan.group(1) != _swant_url:
            fail("stub_canonical_not_target",
                 f"{_sname}: canonical is "
                 f"{(_scan.group(1) if _scan else None)!r}, "
                 f"and it forwards to {_swant_url}")
        _sjs = re.search(r'window\\.location\\.replace\\("([^"]*)"\\)', _sraw)
        if not _sjs or _sjs.group(1) != _swant_url:
            fail("stub_script_not_target",
                 f"{_sname}: the script sends the reader to "
                 f"{(_sjs.group(1) if _sjs else None)!r} and the meta refresh "
                 f"to {_swant_url}")
        _srob = re.search(r'<meta name="robots" content="([^"]*)"', _sraw)
        if not _srob or "noindex" not in _srob.group(1):
            fail("stub_not_noindex",
                 f"{_sname}: robots is "
                 f"{(_srob.group(1) if _srob else None)!r}; an indexable stub "
                 f"is a thin duplicate of the page it forwards to")
        _sog = re.search(r'<meta property="og:title" content="([^"]*)"',
                         read(_stgt))
        if not _sog:
            fail("stub_target_without_name",
                 f"{_sname}: target {_stgt} carries no og:title")
            continue
        _swant = html_unescape(_sog.group(1)).strip()
        _stub_read += 1
        _stm = re.search(r"<title>(.*?)</title>", _sraw, re.S)
        if not _stm:
            fail("stub_without_title", f"{_sname}: no <title>")
        elif html_unescape(_stm.group(1)).strip() != _swant:
            fail("stub_title_not_target_headline",
                 f"{_sname}: titles its target "
                 f"{html_unescape(_stm.group(1)).strip()!r}, which the target "
                 f"calls {_swant!r}")
        _sam = re.search(r'<a href="[^"]*">(.*?)</a>', _sraw, re.S)
        if not _sam:
            fail("stub_without_link", f"{_sname}: no link to its target")
        elif html_unescape(_sam.group(1)).strip() != _swant:
            fail("stub_link_text_not_target_headline",
                 f"{_sname}: the one sentence a reader sees calls the target "
                 f"{html_unescape(_sam.group(1)).strip()!r}, which the target "
                 f"calls {_swant!r}")
    if stubs and not _stub_read:
        fail("stub_title_not_target_headline",
             "no stub resolved to a named target, so this check read nothing")

    # Count what these checks read. A widened check that now reads every page
    # and a check that still reads nothing print the same line (2026-12-05).
    notes.append(
        f"2026-12-06 checks read {_restate_read} blogPost restatements, "
        f"{len(_meop_seen)} mainEntityOfPage values, {_feed_titles_read} feed "
        f"titles and {_stub_read} redirect stubs")

'''


def main(root='.'):
    path = os.path.join(root, '_tools', 'seo-check.py')
    src = open(path, encoding='utf-8').read()
    if MARKER in src:
        print('already installed, nothing to do')
        return 0
    if src.count(ANCHOR) != 1:
        print('FAIL anchor appears %d times, refusing' % src.count(ANCHOR))
        return 1
    out = src.replace(ANCHOR, BLOCK.rstrip('\n') + '\n\n' + ANCHOR, 1)
    open(path, 'w', encoding='utf-8').write(out)
    import ast
    try:
        ast.parse(out)
    except SyntaxError as exc:
        print('FAIL the patched file does not parse: %s' % exc)
        open(path, 'w', encoding='utf-8').write(src)
        print('reverted')
        return 1
    print('installed: %d lines added' % (out.count('\n') - src.count('\n')))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else '.'))
