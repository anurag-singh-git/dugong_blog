"""Install `robots_blocks_own_content`: no group blocks what the site publishes."""
import sys

PATH = "_tools/seo-check.py"
ANCHOR = '        fail("robots_no_sitemap", "robots.txt declares no Sitemap:")\n'

BLOCK = '''
    # ---- added 2026-12-19, the robots.txt half of the 12-17 channel
    # inventory. That sweep found `Allow` named nowhere in this file and
    # `User-agent` named once, as the thing the report-prefix check splits
    # on. So of the four directives this site publishes, one was read for
    # one purpose and one was not read at all.
    #
    # There is no live defect: all 40 groups carry a byte-identical rule set
    # and every one of them ends in `Allow: /`. What there is instead is the
    # 11-19 `headline` argument - a convention worth holding rather than a
    # defect worth reporting - and it is the most consequential one on the
    # site. This whole architecture rests on an answer engine being able to
    # fetch llms.txt, llms-full.txt and the 119 md twins: the 12-08 pass
    # spent itself giving those renditions `rel="alternate"` links and graph
    # nodes so a crawler could find them, and three passes before it filled
    # them with entities, section anchors and sources. One `Disallow: /md/`
    # typed into one group takes all of that away from one engine, every
    # other invariant in this file stays green, and the only symptom is
    # citations that stop appearing in somebody else's product.
    #
    # Read by longest-match, which is RFC 9309 and the rule Google and Bing
    # both implement: the most specific matching rule wins and a tie goes to
    # Allow. That is why the existing report-prefix check is correct even
    # though `Allow: /` is written after the disallows - `/_tools/` is eight
    # characters against one. The same arithmetic is what proves the
    # renditions are reachable, so it is worth doing once rather than
    # assuming either way.
    #
    # Checked against what the site actually publishes rather than a list
    # typed here: every sitemap url, every md twin on disk, and the three
    # site-level renditions the graph names. A group that blocks any of them
    # fails and the message names the group, the path and the rule.
    if robots:
        _paths = ["/llms.txt", "/llms-full.txt", "/feed.xml", "/sitemap.xml"]
        _paths += ["/" + _p for _p in sorted(glob.glob("md/*.md"))]
        _paths += sorted(
            {"/" + _u.rsplit("/", 1)[-1]
             for _u in re.findall(r"<loc>\\s*([^<]+?)\\s*</loc>",
                                  read("sitemap.xml"))}
        ) if os.path.exists("sitemap.xml") else []
        _blocked = 0
        for _chunk in re.split(r"(?im)^user-agent:", robots)[1:]:
            _agent = _chunk.splitlines()[0].strip()
            _rules = []
            for _line in _chunk.splitlines()[1:]:
                _line = _line.split("#", 1)[0].strip()
                _hit = re.match(r"(?i)^(allow|disallow)\\s*:\\s*(\\S*)$", _line)
                if _hit:
                    _rules.append((_hit.group(1).lower(), _hit.group(2)))
                elif re.match(r"(?i)^(user-agent|sitemap)\\s*:", _line):
                    break
            for _path in _paths:
                _best = None
                for _kind, _value in _rules:
                    if not _value:
                        continue
                    if _path.startswith(_value.rstrip("*")):
                        _len = len(_value.rstrip("*"))
                        if (_best is None or _len > _best[1]
                                or (_len == _best[1] and _kind == "allow")):
                            _best = (_kind, _len, _value)
                if _best and _best[0] == "disallow":
                    _blocked += 1
                    fail(
                        "robots_blocks_own_content",
                        f"robots.txt: the {_agent!r} group blocks {_path} "
                        f"through 'Disallow: {_best[2]}', and this site "
                        "publishes it",
                    )
        notes.append(
            "robots.txt: %d paths this site publishes read against %d "
            "user-agent groups by longest match, %d blocked"
            % (len(_paths),
               len(re.split(r"(?im)^user-agent:", robots)) - 1, _blocked)
        )
'''

text = open(PATH, encoding="utf-8").read()
if "robots_blocks_own_content" in text:
    print("already installed: 0 written")
    sys.exit(0)
if text.count(ANCHOR) != 1:
    sys.exit("REFUSED: anchor appears %d times" % text.count(ANCHOR))
open(PATH, "w", encoding="utf-8").write(text.replace(ANCHOR, ANCHOR + BLOCK, 1))
print("seo-check.py written: 1 invariant and 1 coverage note")
