#!/usr/bin/env python3
"""Install invariants over the head fields nothing had ever read.

Eight fields the site states on every page, none of which any of the 148
existing categories opened. All of them hold today, measured before the
checks were written, which is the point: a field that is right everywhere
it is checked is not verified, it is unread (11-25), and a field right in
five renditions checked against each other is unverified in a worse way
(11-29). So each of these is tied to something outside its own rendition
wherever one exists: the file on disk, the <html lang> attribute, the
sitemap, the JSON-LD graph.

  article:published_time / article:modified_time   107 pages, agree with
      BlogPosting datePublished/dateModified, and modified_time with the
      sitemap lastmod the existing date check already pins.
  article:author / meta name=author                107 and 119 pages, agree
      with the BlogPosting author's name.
  og:locale / <html lang> / inLanguage             119, 202 and 545, all en.
  og:image:width / og:image:height                 119 pages, both agree
      with the PNG's IHDR on disk. The 11-29 ImageObject check reads the
      JSON-LD dimensions; these are the meta ones and are separate markup.
  og:image:alt / twitter:image:alt                 119 pairs, identical.
  keywords                                         three renditions: the
      meta tag on 119 pages, the BlogPosting keywords on 107, the md twin's
      "- keywords:" line on 107. md and JSON-LD agree exactly on all 107,
      which is what is locked here. The meta tag does NOT agree with them
      on 86 pages and that is an editorial question, not an invariant: see
      the 11-29-2 report. What is locked is that no list is empty, no list
      repeats a phrase, and no two pages share a list.

Also pins the non-blocking font pattern that 01 installs, so a publishing
run cannot quietly reintroduce a render-blocking stylesheet. The builder
each run writes types the whole <head> as a literal of its own, which is
why the pattern has to be enforced here rather than left in a template.

Idempotent; refuses to write a file that will not compile; asserts the
insertion anchor is unique and that every new category name is present on
read-back.
"""
import os
import py_compile
import sys
import tempfile

TARGET = "_tools/seo-check.py"
ANCHOR = ("    # --------------------------------------------------------------- "
          "report\n")
SENTINEL = "font_css_blocking"

BLOCK = r'''
    # ------------------------------------------- head fields nothing read
    # Added 2026-11-29 (second pass). Eight fields stated on every page that
    # none of the then 148 categories opened. Each was measured before its
    # check was written and each held, so none of this is a repair; it is the
    # 11-25 lesson applied, that an unread field is unverified however
    # uniform it looks, and the 11-29 one, that a claim checked only against
    # copies of itself is unverified in a worse way. Every comparison below
    # therefore terminates somewhere outside the field's own renditions: the
    # PNG on disk, the <html lang> attribute, the sitemap, or the graph.
    _FONT_HOST = "fonts.googleapis.com"
    _FONT_MARK = "onload=\"this.media='all'\""
    for name in rendered:
        page = read(name)
        # ---- the font stylesheet must not block first paint
        # Measured 2026-11-29 in the container with the font response delayed
        # 2s: blocking first contentful paint 2172ms on index.html against
        # 172ms for the non-blocking triple, and the sheet applies either way.
        # It is the site's only external resource, so this one link is the
        # whole of its render-blocking cost. The pattern is pinned here rather
        # than in a template because each publishing run types the <head> as a
        # literal inside its own throwaway builder.
        # The noscript fallback is a stylesheet link with no media="print",
        # and that is correct: it is what a reader with JavaScript off gets.
        # It has to come out of the page before the blocking scan, or the
        # pattern this check exists to require is what it reports. The first
        # version of this check did exactly that and fired on all 120 pages.
        _outside_ns = re.sub(r"<noscript>.*?</noscript>", " ", page, flags=re.S)
        _font_links = re.findall(r'<link[^>]*%s[^>]*>' % re.escape(_FONT_HOST),
                                 _outside_ns)
        _sheets = [l for l in _font_links if 'rel="stylesheet"' in l]
        _blocking = [l for l in _sheets if 'media="print"' not in l]
        if not re.search(r'<link[^>]*%s' % re.escape(_FONT_HOST), page):
            pass
        elif _blocking:
            fail("font_css_blocking",
                 f"{name}: the Google Fonts stylesheet blocks first paint: "
                 f"{_blocking[0][:120]}")
        else:
            _preload = [l for l in _font_links
                        if 'rel="preload"' in l and 'as="style"' in l]
            _async = [l for l in _sheets if _FONT_MARK in l]
            _noscript = re.findall(
                r'<noscript><link rel="stylesheet" href="[^"]*%s[^"]*" /></noscript>'
                % re.escape(_FONT_HOST), page)
            if not (len(_preload) == 1 and len(_async) == 1 and len(_noscript) == 1):
                fail("font_css_pattern",
                     f"{name}: expected one preload, one non-blocking "
                     f"stylesheet and one noscript fallback for the font CSS, "
                     f"found {len(_preload)}, {len(_async)} and {len(_noscript)}")
            else:
                _urls = set(re.findall(
                    r'href="(https://%s/css2\?[^"]+)"' % re.escape(_FONT_HOST), page))
                if len(_urls) != 1:
                    fail("font_css_pattern",
                         f"{name}: the font links name {len(_urls)} different "
                         f"URLs; a reader would fetch each of them")
        # ---- the rest need a page node and a graph, which 404.html has not
        if name in EXCEPTIONS["noindex_allowed"]:
            continue
        _graph = nodes(docs[name])
        _post = [n for n in _graph
                 if n.get("@type") in ("BlogPosting", "Article")]

        def _meta_of(_key, _attr="property", _page=page):
            _m = re.search(r'<meta %s="%s" content="([^"]*)"'
                           % (_attr, re.escape(_key)), _page)
            return _m.group(1) if _m else None

        # ---- article:published_time / article:modified_time
        _pairs = (("article:published_time", "datePublished"),
                  ("article:modified_time", "dateModified"))
        for _key, _field in _pairs:
            _said = _meta_of(_key)
            if _said is None:
                continue
            _held = [n[_field][:10] for n in _post if n.get(_field)]
            if _held and _said[:10] != _held[0]:
                fail("article_time_claim",
                     f"{name}: <meta {_key}> says {_said} and its "
                     f"{_field} says {_held[0]}")
            if _key == "article:modified_time":
                _lm = lastmod.get(expected_url(name))
                if _lm and _said[:10] != _lm[:10]:
                    fail("article_time_claim",
                         f"{name}: <meta {_key}> says {_said} and its "
                         f"sitemap lastmod says {_lm}")
        # ---- article:author / meta name=author
        _author_names = []
        for _node in _post:
            _a = _node.get("author")
            for _one in (_a if isinstance(_a, list) else [_a]):
                if isinstance(_one, dict) and _one.get("name"):
                    _author_names.append(_one["name"])
                elif isinstance(_one, dict) and _one.get("@id"):
                    for _cand in _graph:
                        if _cand.get("@id") == _one["@id"] and _cand.get("name"):
                            _author_names.append(_cand["name"])
        _channels = {"meta name=author": _meta_of("author", "name"),
                     "meta article:author": _meta_of("article:author")}
        for _where, _value in sorted(_channels.items()):
            if _value is None:
                continue
            if _author_names and _value != _author_names[0]:
                fail("article_author_claim",
                     f"{name}: {_where} says {_value!r} and the "
                     f"BlogPosting author is {_author_names[0]!r}")
        if (_channels["meta name=author"] and _channels["meta article:author"]
                and _channels["meta name=author"] != _channels["meta article:author"]):
            fail("article_author_claim",
                 f"{name}: the two author meta tags disagree: "
                 f"{_channels['meta name=author']!r} and "
                 f"{_channels['meta article:author']!r}")
        # ---- og:locale against <html lang> and every inLanguage
        _locale = _meta_of("og:locale")
        _lang = re.search(r'<html lang="([^"]+)"', page)
        if _locale is None:
            fail("og_locale_claim",
                 f"{name}: no og:locale, so a share card has no language")
        else:
            _base = _locale.split("_")[0]
            if _lang and _base != _lang.group(1).split("-")[0]:
                fail("og_locale_claim",
                     f"{name}: og:locale says {_locale} and <html lang> says "
                     f"{_lang.group(1)}")
            _in = sorted({n["inLanguage"] for n in _graph
                          if isinstance(n.get("inLanguage"), str)})
            for _value in _in:
                if _value.split("-")[0] != _base:
                    fail("og_locale_claim",
                         f"{name}: og:locale says {_locale} and an inLanguage "
                         f"on the same page says {_value}")
            if len(_in) > 1:
                fail("og_locale_claim",
                     f"{name}: the graph states {len(_in)} different "
                     f"inLanguage values: {', '.join(_in)}")
        # ---- og:image:width / height against the PNG on disk
        _w, _h = _meta_of("og:image:width"), _meta_of("og:image:height")
        if _w or _h:
            _src = _meta_of("og:image") or ""
            _local = _src.rsplit("/", 1)[-1].split("#")[0].split("?")[0]
            if not _local or not os.path.exists(_local):
                fail("og_image_meta_dims",
                     f"{name}: og:image names {_src!r}, which is not a file "
                     f"in this tree, so its stated size is unverifiable")
            else:
                _size = _png_size(_local)
                if _size is None:
                    fail("og_image_meta_dims",
                         f"{name}: og:image:width/height state {_w}x{_h} for "
                         f"{_local}, whose dimensions this check cannot read")
                elif (_w, _h) != (str(_size[0]), str(_size[1])):
                    fail("og_image_meta_dims",
                         f"{name}: og:image:width/height state {_w}x{_h} for "
                         f"{_local}, which is {_size[0]}x{_size[1]}")
        # ---- the two image alt channels
        _oga, _twa = _meta_of("og:image:alt"), _meta_of("twitter:image:alt", "name")
        if (_oga is None) != (_twa is None):
            fail("image_alt_channel_mismatch",
                 f"{name}: one of og:image:alt and twitter:image:alt is "
                 f"present and the other is not")
        elif _oga is not None and _oga != _twa:
            fail("image_alt_channel_mismatch",
                 f"{name}: og:image:alt and twitter:image:alt differ")

    # ---- keywords, in the renditions that are one writer's output
    # The md line and the JSON-LD field agree on all 107 dispatches, so they
    # are locked to each other. The meta tag is a different list on 86 pages
    # and is deliberately NOT locked: see the 11-29-2 report, open item on
    # which list is authoritative. What holds regardless of that answer is
    # that a list exists, says something, and is this page's own.
    _kw_meta, _kw_ld, _kw_md = {}, {}, {}

    def _split_kw(_value):
        if isinstance(_value, list):
            return [str(_x).strip() for _x in _value]
        return [_x.strip() for _x in str(_value).split(",")]

    for name in rendered:
        page = read(name)
        _m = re.search(r'<meta name="keywords" content="([^"]*)"', page)
        if _m:
            _kw_meta[name] = _split_kw(_m.group(1))
        elif name not in EXCEPTIONS["noindex_allowed"]:
            fail("keywords_missing",
                 f"{name}: no <meta name=\"keywords\">, which every other "
                 f"rendered page carries")
        for _node in nodes(docs[name]):
            if _node.get("@type") in ("BlogPosting", "Article") and _node.get("keywords"):
                _kw_ld[name] = _split_kw(_node["keywords"])
    for name in posts:
        _md = "md/" + name.replace(".html", ".md")
        if not os.path.exists(_md):
            continue
        _line = re.search(r"(?mi)^- keywords:\s*(.*)$", read(_md))
        if _line:
            _kw_md[name] = _split_kw(_line.group(1))
        if name not in _kw_ld:
            fail("keywords_missing",
                 f"{name}: a dispatch with no keywords in its BlogPosting")
        if name not in _kw_md:
            fail("keywords_missing",
                 f"{name}: a dispatch whose md twin states no keywords")
    for name in sorted(set(_kw_ld) & set(_kw_md)):
        if _kw_ld[name] != _kw_md[name]:
            _only_ld = [k for k in _kw_ld[name] if k not in _kw_md[name]]
            _only_md = [k for k in _kw_md[name] if k not in _kw_ld[name]]
            fail("keywords_rendition_divergence",
                 f"{name}: the BlogPosting keywords and the md twin's "
                 f"keywords line differ: "
                 f"{len(_only_ld)} only in the JSON-LD ({', '.join(_only_ld[:3])}), "
                 f"{len(_only_md)} only in the md ({', '.join(_only_md[:3])})"
                 if (_only_ld or _only_md) else
                 f"{name}: the BlogPosting keywords and the md twin's "
                 f"keywords line hold the same phrases in a different order")
    _seen = {}
    for _where, _lists in (("meta", _kw_meta), ("JSON-LD", _kw_ld)):
        for name, _list in sorted(_lists.items()):
            _clean = [k for k in _list if k]
            if not _clean:
                fail("keywords_missing",
                     f"{name}: its {_where} keywords list is empty")
                continue
            # A stray or trailing comma leaves an empty phrase in the list.
            # Found by a planted defect that this check's first version let
            # through: it dropped empty entries before counting, so a list
            # reading ", scheduled price change, ..." passed in silence.
            # 0 of the 333 lists on the site carry one today.
            if len(_clean) != len(_list):
                fail("keywords_empty_entry",
                     f"{name}: its {_where} keywords list holds "
                     f"{len(_list) - len(_clean)} empty phrase(s), so a comma "
                     f"is stray or trailing")
            _dupes = sorted({k for k in _clean if _clean.count(k) > 1})
            if _dupes:
                fail("keywords_duplicate_within_page",
                     f"{name}: its {_where} keywords list repeats "
                     f"{', '.join(repr(d) for d in _dupes)}")
            _key = (_where, tuple(sorted(_clean)))
            if _key in _seen:
                fail("keywords_shared_between_pages",
                     f"{name}: its {_where} keywords list is identical to "
                     f"{_seen[_key]}'s, so neither page's topic is its own")
            else:
                _seen[_key] = name

'''


def main():
    if not os.path.exists(TARGET):
        sys.exit("run me from the repository root")
    with open(TARGET, encoding="utf-8") as handle:
        before = handle.read()
    if SENTINEL in before:
        print("02-add-head-parity-invariants: already installed, nothing to do")
        return 0
    if before.count(ANCHOR) != 1:
        sys.exit("the report anchor appears %d times in %s, expected once"
                 % (before.count(ANCHOR), TARGET))
    after = before.replace(ANCHOR, BLOCK + ANCHOR)
    assert len(after) - len(before) == len(BLOCK)
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False,
                                     encoding="utf-8") as tmp:
        tmp.write(after)
        probe = tmp.name
    try:
        py_compile.compile(probe, cfile=probe + "c", doraise=True)
    except py_compile.PyCompileError as exc:
        sys.exit("refusing to write a seo-check.py that will not compile:\n%s" % exc)
    finally:
        for path in (probe, probe + "c"):
            if os.path.exists(path):
                os.unlink(path)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(after)
    with open(TARGET, encoding="utf-8") as handle:
        back = handle.read()
    for category in ("font_css_blocking", "font_css_pattern",
                     "article_time_claim", "article_author_claim",
                     "og_locale_claim", "og_image_meta_dims",
                     "image_alt_channel_mismatch", "keywords_missing",
                     "keywords_rendition_divergence",
                     "keywords_duplicate_within_page",
                     "keywords_empty_entry",
                     "keywords_shared_between_pages"):
        assert 'fail("%s"' % category in back, "%s missing after write" % category
    assert len(back) - len(before) == len(BLOCK), "file grew by the wrong amount"
    print("02-add-head-parity-invariants: 12 categories installed (+%d lines)"
          % BLOCK.count("\n"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
