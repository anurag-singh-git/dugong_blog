#!/usr/bin/env python3
"""Three edits to seo-check.py, each anchored and idempotent.

Written as a patch over the live file rather than as a new copy of it, because
the qa-2026-12-08 pass held the lock and was writing this same file while this
was being built. The 2026-11-16 collision is the precedent: a checker patch was
lost to a mid-pass rollback while the site writers' output survived, and this
README described a checker that did not exist for twelve days afterwards.

1. `_flat_rgb` reads a declaration that ends in `!important`.

   An AST probe counted every `continue` in this file against the real tree.
   `pill_label_contrast` looks at 6,178 background+colour pairings and its note
   reported 4,658 "considered". The missing 1,520 were skipped in silence:
   992 because the `color` ended in `!important`, which `_flat_rgb` cannot
   parse, and 528 because the background was a gradient or `none`.

   An `!important` declaration is the one that wins the cascade, so the check
   was blind to exactly the rules most certain to apply. All 992 are clean
   today, 15.85:1 to 18.91:1 on `.btn-primary`, `.nav-cta`, `.btn-ghost` and
   `.cta-band .btn-primary`, so this is a blind spot rather than a live defect.
   It is the `glyph()` lesson of 12-04 and the `tag_open()` lesson of 12-07 in
   a third register: **a declaration's flag is a checker outage.** The fix is
   in `_flat_rgb` rather than in the check, so `text_token_contrast` and
   `control_border_contrast` stop sharing the blind spot in the same edit.

2. `background: none` is a pairing, and a gradient is a pairing nobody read.

   `none` and `transparent` mean the label sits on whatever is behind the rule,
   which is the surface the check already models, so those 248 pairings are
   real and are now evaluated against the base. A gradient cannot be flattened
   to one colour and is counted and named in a note instead of skipped, which
   is the 12-05 lesson: axe reported `color-contrast` incomplete on all 109
   pages for a gradient background, every sweep walked past it, and a
   444-run defect sat behind that silence for weeks. An unevaluated pairing
   has to be visible. An `ink` this parser cannot read now fails outright,
   because there is no such thing as gradient text here.

3. `llms_rendition_unadvertised`, and `markdown_alternate_missing` reads the href.

   See `01-advertise-renditions.py`. The invariant is in the same pass as the
   edit because of the 2026-11-29 rule: each publishing run retypes the whole
   head as a literal inside its own throwaway builder, so a head-level fact
   that the checker does not hold is reverted within a day. The md half is a
   tightening of a check that has only ever asserted that the string
   `type="text/markdown"` appears somewhere on the page; all 112 hrefs are
   correct today and nothing has ever read one.
"""
import re
import sys

PATH = "_tools/seo-check.py"
src = open(PATH, encoding="utf-8").read()
before = src
did = []

# ---------------------------------------------------------------- edit 1
FLAT_ANCHOR = '''    text = (value or "").strip()
    hop = re.fullmatch(r"var\\((--[a-z0-9-]+)\\)", text)'''
FLAT_NEW = '''    text = (value or "").strip()
    # A declaration that ends in `!important` is still a colour. Added
    # 2026-12-08: without this, `color: #11110e !important` fell through to
    # `return None` and the rule was skipped whole, which hid 992 of the 6,178
    # pairings `pill_label_contrast` looks at, on the four rules whose
    # declarations win the cascade outright.
    text = re.sub(r"\\s*!\\s*important\\s*$", "", text, flags=re.I).strip()
    hop = re.fullmatch(r"var\\((--[a-z0-9-]+)\\)", text)'''

if "!important" in src and "hid 992 of the 6,178" in src:
    did.append("edit 1 already applied")
elif FLAT_ANCHOR not in src:
    sys.exit("FAIL: _flat_rgb does not look the way edit 1 expects; re-anchor")
else:
    src = src.replace(FLAT_ANCHOR, FLAT_NEW, 1)
    did.append("edit 1: _flat_rgb strips !important")

# ---------------------------------------------------------------- edit 2
PILL_ANCHOR = '''            for label, base in bases:
                if base is None:
                    continue
                pill = _flat_rgb(fill.group(1), tokens, over=base)
                if pill is None:
                    continue
                ink = _flat_rgb(ink_decl.group(1), tokens, over=pill)
                if ink is None:
                    continue
                _pill_seen[0] += 1'''
PILL_NEW = '''            for label, base in bases:
                if base is None:
                    _pill_seen[2] += 1
                    continue
                # `none` and `transparent` are not unreadable: they mean the
                # label sits on whatever is behind this rule, which is the
                # surface already being iterated. Added 2026-12-08, worth 248
                # pairings that were being skipped as unparseable.
                _fill_value = fill.group(1).strip()
                if re.fullmatch(r"(?:none|transparent)\\s*(?:!\\s*important)?",
                                _fill_value, re.I):
                    pill = base
                else:
                    pill = _flat_rgb(_fill_value, tokens, over=base)
                if pill is None:
                    # A gradient cannot be flattened to one colour, so it is
                    # named rather than skipped: this is the surface axe files
                    # as `incomplete`, and the 444-run --text-faint defect of
                    # 12-05 sat behind exactly this silence.
                    _pill_unread.setdefault(_fill_value[:70], set()).add(name)
                    _pill_seen[3] += 1
                    continue
                _ink_value = ink_decl.group(1).strip()
                # `inherit`, `currentColor` and the other cascade keywords
                # declare no new ink: the rule takes its parent's colour, and
                # the rule that sets that colour is the one with a pairing to
                # check. This parser resolves one `var()` hop and no cascade,
                # by design, so these are counted as declaring no pairing
                # rather than failed. Added 2026-12-08 after the first version
                # of this edit failed `.article-body pre code`, which is
                # `background: none; color: inherit` on 113 pages and correct.
                if re.fullmatch(r"(?:inherit|currentcolor|unset|initial|revert"
                                r"|revert-layer)\s*(?:!\s*important)?",
                                _ink_value, re.I):
                    _pill_unread.setdefault("color: " + _ink_value[:60],
                                            set()).add(name)
                    _pill_seen[4] += 1
                    continue
                ink = _flat_rgb(_ink_value, tokens, over=pill)
                if ink is None:
                    # Not a cascade keyword and not parseable, so it is a
                    # declaration form this parser has never seen. It must not
                    # pass in silence: that is how 992 !important pairings went
                    # unread until an AST probe counted the skips.
                    fail("pill_label_colour_unreadable",
                         "%s: %s declares color: %s, which the contrast "
                         "parser cannot read, so its label was never checked"
                         % (name, selector.strip()[:60], _ink_value[:40]))
                    continue
                _pill_seen[0] += 1'''

if "_pill_unread.setdefault" in src:
    did.append("edit 2 already applied")
elif PILL_ANCHOR not in src:
    sys.exit("FAIL: the pill_label_contrast loop does not look the way edit 2 "
             "expects; re-anchor")
else:
    src = src.replace(PILL_ANCHOR, PILL_NEW, 1)
    did.append("edit 2: gradients named, none/transparent evaluated, bad ink fails")

# widen the counter and report the unevaluated remainder
SEEN_ANCHOR = "    _pill_seen = [0, 0]"
SEEN_NEW = ("    # [0] pairings evaluated, [1] under the floor, [2] skipped for an\n"
            "    # unreadable surface, [3] skipped for a gradient fill, [4] skipped\n"
            "    # because the rule declares a cascade keyword and so no new ink.\n"
            "    # Added 2026-12-08: the note used to print [0] alone and call it\n"
            "    # \"considered\", which reads as coverage and was not.\n"
            "    _pill_seen = [0, 0, 0, 0, 0]\n"
            "    _pill_unread = {}")
if "_pill_unread = {}" in src:
    did.append("counter already widened")
elif SEEN_ANCHOR not in src:
    sys.exit("FAIL: could not find _pill_seen; re-anchor")
else:
    src = src.replace(SEEN_ANCHOR, SEEN_NEW, 1)
    did.append("widened _pill_seen")

NOTE_ANCHOR = "                 % (_pill_seen[0], _pill_seen[1]))"
NOTE_NEW = '''                 % (_pill_seen[0], _pill_seen[1]))
    # Count what the check read; do not infer it from PASS. The standing rule
    # since 2026-12-05, applied here to the pairings this check cannot
    # evaluate rather than to the pages it cannot parse. Each cause is counted
    # on its own: one number covering two causes is the defect this file calls
    # "the number in the prose is the one nobody recounts".
    if any(_pill_seen[2:]):
        notes.append(
            "%d pairings were not evaluated for pill_label_contrast: %d with a "
            "gradient fill that cannot be flattened to one colour, %d whose "
            "rule declares a cascade keyword and so no new ink of its own, %d "
            "with an unreadable surface%s"
            % (sum(_pill_seen[2:]), _pill_seen[3], _pill_seen[4],
               _pill_seen[2],
               ("; " + ", ".join(
                   "%s on %d pages" % (decl, len(pages))
                   for decl, pages in sorted(_pill_unread.items())))
               if _pill_unread else ""))'''
if "further pairings were not evaluated" in src:
    did.append("note already added")
elif NOTE_ANCHOR not in src:
    sys.exit("FAIL: could not find the pill note; re-anchor")
else:
    src = src.replace(NOTE_ANCHOR, NOTE_NEW, 1)
    did.append("added the unevaluated-pairings note")

# ---------------------------------------------------------------- edit 3
MD_ANCHOR = '''        if 'type="text/markdown"' not in read(name):
            fail("markdown_alternate_missing", name)'''
MD_NEW = '''        _page = read(name)
        _alt = re.search(r'<link[^>]*type="text/markdown"[^>]*>', _page)
        if _alt is None:
            fail("markdown_alternate_missing", name)
        else:
            # Tightened 2026-12-08. This check has only ever asserted that the
            # string appeared somewhere on the page, so a dispatch carrying
            # another dispatch's Markdown url would have passed it. All 112
            # hrefs are correct and nothing had ever read one.
            _href = re.search(r'href="([^"]+)"', _alt.group(0))
            _want = "/md/" + name[:-5] + ".md"
            if not _href or _href.group(1) != _want:
                fail("markdown_alternate_wrong_href",
                     "%s: its Markdown alternate points at %r and its own "
                     "rendition is %r"
                     % (name, _href.group(1) if _href else None, _want))
        _md_seen[0] += 1'''

if "markdown_alternate_wrong_href" in src:
    did.append("edit 3a already applied")
elif MD_ANCHOR not in src:
    sys.exit("FAIL: could not find the markdown alternate check; re-anchor")
else:
    src = src.replace(MD_ANCHOR, MD_NEW, 1)
    did.append("edit 3a: md alternate href is read")

LLMS_ANCHOR = '''    llms = read("llms.txt") if os.path.exists("llms.txt") else ""
    llms_full = read("llms-full.txt") if os.path.exists("llms-full.txt") else ""'''
LLMS_NEW = '''    llms = read("llms.txt") if os.path.exists("llms.txt") else ""
    llms_full = read("llms-full.txt") if os.path.exists("llms-full.txt") else ""
    _md_seen = [0]

    # ---- added 2026-12-08: the site-level renditions are named in the HTML
    # Every dispatch advertises its own Markdown twin and has since the twins
    # were written. The two renditions the whole GEO architecture rests on,
    # llms.txt and llms-full.txt, were named in no page's markup at all: the
    # only route from this site's HTML to either file was one sentence on
    # 404.html, which is the page the site asks crawlers not to index. They
    # were otherwise reachable by guessing the convention, because robots.txt
    # names them in `#` comments, which nothing parses as a directive.
    #
    # Checked on index.html alone and deliberately so. `rel="alternate"` on a
    # dispatch would claim llms.txt is an alternate rendition of that
    # dispatch, which is false; on index.html, whose canonical url is the site
    # root, it is exactly true. The `encoding` half sits on the canonical
    # WebSite node for the 2026-11-19 reason: the 112 dispatches carry a
    # deliberately partial restatement of `#website`, and a site-level node's
    # canonical definition lives on the page its own `url` names.
    _RENDITIONS = ("/llms.txt", "/llms-full.txt")
    if "index.html" in rendered:
        _home = read("index.html")
        for _rendition in _RENDITIONS:
            if not os.path.exists(_rendition.lstrip("/")):
                fail("llms_rendition_missing",
                     "index.html advertises %s and no such file is in the tree"
                     % _rendition)
                continue
            _link = re.search(
                r'<link[^>]*rel="alternate"[^>]*href="%s"[^>]*>'
                % re.escape(_rendition), _home)
            if _link is None:
                _link = re.search(
                    r'<link[^>]*href="%s"[^>]*rel="alternate"[^>]*>'
                    % re.escape(_rendition), _home)
            if _link is None:
                fail("llms_rendition_unadvertised",
                     "index.html carries no rel=alternate link for %s, so "
                     "nothing in this site's HTML names it" % _rendition)
            elif 'type="text/markdown"' not in _link.group(0):
                fail("llms_rendition_untyped",
                     "index.html links %s without type=\\"text/markdown\\"; "
                     "both renditions are Markdown and the Markdown twins "
                     "declare it" % _rendition)
        _site_node = next(
            (n for n in nodes(docs["index.html"])
             if isinstance(n, dict) and n.get("@type") == "WebSite"
             and n.get("@id") == BASE + "#website"),
            None)
        if _site_node is None:
            fail("llms_rendition_unadvertised",
                 "index.html carries no canonical WebSite node, so there is "
                 "nowhere for the renditions to be declared")
        else:
            _enc = _site_node.get("encoding")
            _enc = _enc if isinstance(_enc, list) else ([_enc] if _enc else [])
            _declared = {e.get("contentUrl") for e in _enc
                         if isinstance(e, dict)}
            for _rendition in _RENDITIONS:
                _url = BASE[:-1] + _rendition
                if _url not in _declared:
                    fail("llms_rendition_not_in_graph",
                         "the WebSite node does not name %s in `encoding`, so "
                         "a consumer reading the graph has no route to it"
                         % _url)
            for _e in _enc:
                if not isinstance(_e, dict):
                    fail("llms_rendition_not_a_node",
                         "a WebSite `encoding` entry is %r, not a node"
                         % (_e,))
                    continue
                if _e.get("@id") != _e.get("contentUrl"):
                    fail("llms_rendition_id_drift",
                         "a WebSite `encoding` entry has @id %r and contentUrl "
                         "%r; the url is the identity here, as it is for every "
                         "citation since 2026-11-21"
                         % (_e.get("@id"), _e.get("contentUrl")))
                if _e.get("encodingFormat") != "text/markdown":
                    fail("llms_rendition_format",
                         "%s declares encodingFormat %r and both renditions "
                         "are Markdown"
                         % (_e.get("contentUrl"), _e.get("encodingFormat")))
                if not _e.get("description"):
                    fail("llms_rendition_undescribed",
                         "%s carries no description, so nothing says which of "
                         "the two renditions it is" % _e.get("contentUrl"))'''

if "_RENDITIONS = " in src:
    did.append("edit 3b already applied")
elif LLMS_ANCHOR not in src:
    sys.exit("FAIL: could not find the llms.txt block; re-anchor")
else:
    src = src.replace(LLMS_ANCHOR, LLMS_NEW, 1)
    did.append("edit 3b: llms_rendition_* invariants")

COV_ANCHOR = '''    if _shortans_seen[1] == 0:'''
COV_NEW = '''    if _md_seen[0] != len(posts):
        fail("markdown_alternate_coverage",
             "the Markdown alternate check read %d of %d dispatches"
             % (_md_seen[0], len(posts)))
    if _shortans_seen[1] == 0:'''
if "markdown_alternate_coverage" in src:
    did.append("coverage assertion already applied")
elif COV_ANCHOR not in src:
    sys.exit("FAIL: could not find the coverage block; re-anchor")
else:
    src = src.replace(COV_ANCHOR, COV_NEW, 1)
    did.append("added md coverage assertion")

if src != before:
    open(PATH, "w", encoding="utf-8").write(src)
print("02-patch-checker: " + "; ".join(did))
