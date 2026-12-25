"""The claim half of the 12-19 named task.

That report asked for a sweep of "every sentence containing a digit" in
llms.txt, llms-full.txt, robots.txt's comment block and 404.html, asking of
each whether the tree can contradict it. 01-digit-claim-sweep.py did it and
turned up a refinement worth recording: **the two claims the 12-19 report
itself named contain no digit at all.** "not linked from any page" and "the
full list is in llms.txt" are both contradictable by the tree and neither
would ever appear in a digit sweep. The axis is not the digit; it is whether
the tree can disagree.

Five such sentences were found outside the four already held. All five are
true today, verified against the tree this pass, and none was read. Four are
installed here; the fifth (llms-full.txt's "its full text is the last entry in
this file") is left to a later pass because it needs the segment splitter and
`---` appears inside the md renditions (the 11-?? llms-full chunking note).

Usage: python3 12-install-claim-checks.py [path-to-seo-check.py]
"""
import sys, hashlib

path = sys.argv[1] if len(sys.argv) > 1 else "_tools/seo-check.py"
src = open(path, encoding="utf-8").read()

if "robots_reports_unlinked" in src:
    print("0 written: already installed")
    sys.exit(0)

BLOCK = '''
    # ---- added 2026-12-25. Four sentences that state a fact about the tree
    # and that nothing read. The 12-19 report named two of them; the sweep
    # that went looking found that neither contains a digit, so the axis is
    # whether the tree can disagree, not whether a number is present.
    #
    # Each is read WHERE IT APPEARS and its presence is counted, which is the
    # 12-05 counting rule: a later writer must not be able to pass by deleting
    # the sentence. An absent sentence is an absence, not a contradiction
    # (the 11-17 precedent), so it lowers the coverage count and fails
    # nothing.
    _claims_read = 0

    # 1. robots.txt: "They are working notes, not articles, and they are not
    #    linked from any page." True on 2026-12-25 and load-bearing: the
    #    Disallow rules keep crawlers off the reports, and this sentence is
    #    the reason the site is content for them to be fetchable at all. One
    #    editorial link to a report from a dispatch makes it false.
    if "not linked from any page" in robots:
        _claims_read += 1
        _report_link = re.compile(
            r"(QA-report|blog-run|SEO-GEO-report)-\\d{4}-\\d{2}-\\d{2}(-\\d)?\\.md")
        for _name in sorted(rendered) + sorted(glob.glob("md/*.md")):
            _hit = _report_link.search(read(_name))
            if _hit:
                fail("robots_reports_unlinked",
                     f"{_name} links {_hit.group(0)}, and robots.txt says the "
                     "build logs are 'not linked from any page'")

    # 2. robots.txt: "The full list is in llms.txt under \\"Markdown
    #    versions\\"." The sentence points an answer engine at that section as
    #    the index of the md twins, which is the rendition the whole GEO
    #    architecture is built on. A twin missing from it is a twin nothing
    #    tells a crawler about.
    if "under \\"Markdown versions\\"" in robots or "under 'Markdown versions'" in robots:
        _claims_read += 1
        _md_section = ""
        _parts = re.split(r"(?m)^## ", read("llms.txt"))
        for _part in _parts:
            if _part.startswith("Markdown versions"):
                _md_section = _part
                break
        if not _md_section:
            fail("robots_md_list_claim",
                 "robots.txt points at llms.txt's 'Markdown versions' section "
                 "and llms.txt has no such section")
        else:
            _listed = set(re.findall(r"/md/([a-z0-9-]+)\\.md", _md_section))
            for _twin in sorted(glob.glob("md/*.md")):
                _slug = os.path.basename(_twin)[:-3]
                if _slug not in _listed:
                    fail("robots_md_list_claim",
                         f"{_twin} is not in llms.txt's 'Markdown versions' "
                         "section, which robots.txt calls the full list")

    # 3. robots.txt's header comment states how many files under the scratch
    #    prefixes are in the served commit. This pass wrote that number
    #    (2026-12-25, correcting a 10-21 note that said they were untracked
    #    after a later run committed them). A number this file writes about
    #    the tree is the same drift shape as every other, so it is read.
    _m = re.search(r"#\\s*2026-12-25:.*?ARE in the served commit, (\\d+)",
                   robots, re.S)
    if _m:
        _claims_read += 1
        import subprocess
        try:
            _ls = subprocess.run(("git", "ls-files"), capture_output=True,
                                 text=True, timeout=30)
            _tracked = _ls.stdout.splitlines() if _ls.returncode == 0 else None
        except (OSError, subprocess.SubprocessError):
            _tracked = None
        if _tracked is None:
            notes.append("robots.txt served-commit claim: git unavailable, so "
                         "the count was NOT checked")
        else:
            _real = len([_p for _p in _tracked if _p.startswith(
                ("_qa_tmp/", "_to_delete/", "_tools/"))])
            if _real != int(_m.group(1)):
                fail("robots_comment_served_claim",
                     f"robots.txt says {_m.group(1)} files under the scratch "
                     f"prefixes are in the served commit; git says {_real}")

    # 4. llms.txt: "All 631 questions these 118 dispatches answer". A third
    #    corpus claim in this file, one line below the two the 12-19 pass
    #    held, and the same shape. 631 is the question index's own
    #    numberOfItems; 118 is the dispatches that carry an FAQ, which is one
    #    short of the 119 dispatches because the lead essay has none - so the
    #    number is informative and a bare dispatch count would be wrong here.
    _m = re.search(r"All (\\d+) questions these (\\d+) dispatches answer",
                   read("llms.txt"))
    if _m:
        _claims_read += 1
        _qpage = "shopify-automation-questions.html"
        if os.path.exists(_qpage):
            _qsrc = read(_qpage)
            _counts = [int(_n) for _n in
                       re.findall(r'"numberOfItems"\\s*:\\s*(\\d+)', _qsrc)]
            if len(_counts) != 1:
                fail("llms_question_index_claim",
                     f"{_qpage} carries {len(_counts)} numberOfItems values, "
                     "so the question claim cannot be read against one")
            elif _counts[0] != int(_m.group(1)):
                fail("llms_question_index_claim",
                     f"llms.txt claims {_m.group(1)} questions; {_qpage}'s "
                     f"ItemList holds {_counts[0]}")
            _with_faq = len([_n for _n in rendered
                             if 'id="faq-1"' in read(_n)])
            if _with_faq != int(_m.group(2)):
                fail("llms_question_index_claim",
                     f"llms.txt claims {_m.group(2)} dispatches answer them; "
                     f"{_with_faq} pages carry an FAQ")

    notes.append("corpus claims outside llms.txt's own labels: %d of 4 read "
                 "(reports-unlinked, md-list, served-commit count, question "
                 "index)" % _claims_read)

'''

anchor = """            if f"Disallow: {prefix}" not in group:
                fail("robots_report_exposed", f"{agent} may crawl {prefix}*")
"""
if src.count(anchor) != 1:
    print("REFUSED: robots_report_exposed anchor not unique")
    sys.exit(1)
src = src.replace(anchor, anchor + BLOCK, 1)
open(path, "w", encoding="utf-8").write(src)
print("1 written: 4 claim checks installed")
