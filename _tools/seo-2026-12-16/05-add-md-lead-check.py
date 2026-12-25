#!/usr/bin/env python3
"""Install the invariant holding each md twin's lead summary to its own page.

2026-12-16.

    md_lead_unparseable    the twin has a lead blockquote before its metadata
    md_lead_not_on_page    and it is a string the page itself asserts

Each md twin carries exactly ONE one-line summary, its lead blockquote, and
nothing had ever read it. Measured across all 116 twins and all 116
llms-full.txt segments:

    md twin lead        86 the page's meta description
                        29 the page's visible article dek
                         1 neither

    llms-full lead     113 the page's visible article dek
                         2 the page's meta description
                         1 neither

So llms-full has a convention and the md twins do not, and on 86 of 116
dispatches the two renditions the site tells an answer engine to read instead
of the page carry DIFFERENT one-line summaries of the same article. On those
86 the page's own visible subtitle, the sentence a human reader sees under the
headline, appears nowhere in the md twin at all: the dek is not elsewhere in
the file, it is absent. Two writers writing one block two ways, which is the
10-31 short-answer defect and the 11-22 llms.txt-paragraph defect, except that
here each writer is self-consistent and they disagree with each other.

Which string the lead should carry is an editorial call and is in the report,
not here. What is enforced is only what holds whatever that call is: the lead
is a string the page really asserts, in one of the two channels the page
asserts a summary in. That is the 11-29 keywords precedent, where the meta and
JSON-LD keyword lists diverged on 86 pages and the check held only what was
true either way.

The split itself is printed as a note every run, by cause, so the editorial
drift is visible in the checker's own output rather than only in a report
nobody rereads. That is the 12-05 and 12-08 counting rule: a check that reads
something and says nothing about what it read is indistinguishable from a
check that read nothing.

    python3 05-add-md-lead-check.py [tree-dir]
"""
import os
import sys

ANCHOR = "    # Coverage, counted rather than inferred."

BLOCK = '''    # ----------------------------------------------- md twin lead summary
    # 2026-12-16. See 05-add-md-lead-check.py's docstring for the measurement.
    # The md twin's lead blockquote is its only one-line summary and the dek
    # is nowhere else in the file, so on the 86 twins whose lead is the meta
    # description the page's visible subtitle is absent from the rendition
    # entirely, while llms-full.txt opens 113 of 116 segments with it.
    # Which of the two the lead should be is editorial and is in the report;
    # what is held here is that it is one of them, which is true whatever
    # that call turns out to be - the 11-29 keywords precedent.
    _lead_kinds = {"meta": 0, "dek": 0}
    _lead_read = 0
    for _name in sorted(posts):
        _md = os.path.join("md", _name[:-5] + ".md")
        if not os.path.exists(_md):
            continue
        _body = read(_md)
        _text = read(_name)
        # The lead is the first blockquote AND it has to come before the
        # metadata list: the READING callout later in the file is also a
        # blockquote, so taking the first is not enough on its own. A twin
        # that had lost its lead would otherwise hand this check the callout
        # and pass, which is the 12-07 unparseable lesson.
        _m = re.search("^> (.+)$", _body, re.M)
        _canon = _body.find("\\n- Canonical:")
        if _m is None or (_canon != -1 and _m.start() > _canon):
            fail("md_lead_unparseable",
                 "%s: no lead blockquote before the metadata list, so its "
                 "one-line summary was NOT checked" % _md)
            continue
        _lead_read += 1
        _lead = _m.group(1).strip()
        _meta = re.search('<meta name="description" content="([^"]*)"', _text)
        _meta = _meta.group(1).strip() if _meta else None
        _dk = re.search('class="article-dek"[^>]*>(.*?)</p>', _text, re.S)
        _dek = re.sub(r"\\s+", " ", re.sub("<[^>]+>", "", _dk.group(1))).strip() \\
            if _dk else None
        if _meta is not None and _lead == _meta:
            _lead_kinds["meta"] += 1
        elif _dek is not None and _lead == _dek:
            _lead_kinds["dek"] += 1
        else:
            fail("md_lead_not_on_page",
                 "%s: the lead summary is neither this page's meta "
                 "description nor its visible dek, so it is a sentence the "
                 "page never says: %r" % (_md, _lead[:90]))
    if _lead_read:
        notes.append(
            "md twin lead summaries: %d read, %d carry the page's meta "
            "description and %d its visible dek; llms-full.txt opens its "
            "segments with the dek, so the two renditions disagree on the "
            "%d where the twin carries the meta description (editorial, see "
            "the 12-16 report)"
            % (_lead_read, _lead_kinds["meta"], _lead_kinds["dek"],
               _lead_kinds["meta"]))

'''


def main(root="."):
    path = os.path.join(root, "_tools", "seo-check.py")
    src = open(path, encoding="utf-8").read()
    if "md_lead_not_on_page" in src:
        print("seo-check.py: md lead checks already installed")
        return 0
    if src.count(ANCHOR) != 1:
        print("seo-check.py: expected exactly 1 anchor, found %d"
              % src.count(ANCHOR), file=sys.stderr)
        return 1
    src = src.replace(ANCHOR, BLOCK + ANCHOR, 1)
    open(path, "w", encoding="utf-8").write(src)

    # The 12-15 rule: grep the installed file for control bytes as the last
    # step of any generated patch. This block does contain backslashes, in the
    # \\s and \\n of two patterns, so the grep matters more here than it did
    # for the page node block.
    body = open(path, "rb").read()
    bad = sorted({b for b in body if b < 9 or 11 <= b <= 12 or 14 <= b <= 31})
    if bad:
        print("seo-check.py: control bytes installed: %s"
              % [hex(b) for b in bad], file=sys.stderr)
        return 1
    print("seo-check.py: 2 md lead invariants installed, no control bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
