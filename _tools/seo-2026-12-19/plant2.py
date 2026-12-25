import re, subprocess, sys, hashlib

PLANTS = {
 # one named AI group loses the md twins
 "md_blocked_one_group": lambda s: s.replace(
     "User-agent: ClaudeBot\nDisallow: /QA-report-",
     "User-agent: ClaudeBot\nDisallow: /md/\nDisallow: /QA-report-", 1),
 # the wildcard group loses both llms renditions
 "llms_blocked_star": lambda s: s.replace(
     "User-agent: *\nDisallow: /QA-report-",
     "User-agent: *\nDisallow: /llms\nDisallow: /QA-report-", 1),
 # a group blocks the whole site
 # a group with Disallow: / beside its Allow: / is a TIE, and RFC 9309 gives
 # a tie to Allow, so this is deliberately not a block and must stay silent
 "whole_site_tie": lambda s: s.replace(
     "User-agent: PerplexityBot\nDisallow: /QA-report-",
     "User-agent: PerplexityBot\nDisallow: /\nDisallow: /QA-report-", 1),
 # the shape that really blocks: Disallow: / and no Allow: / in that group
 "whole_site_blocked": lambda s: s.replace(
     """User-agent: PerplexityBot
Disallow: /QA-report-
Disallow: /blog-run-
Disallow: /SEO-GEO-report-
Disallow: /_qa_tmp/
Disallow: /_to_delete/
Disallow: /_tools/
Allow: /""",
     """User-agent: PerplexityBot
Disallow: /""", 1),
 # a longer Allow must beat a shorter Disallow: only the twins outside the
 # how-to- prefix may be reported
 "longer_allow_wins": lambda s: s.replace(
     "User-agent: CCBot\nDisallow: /QA-report-",
     "User-agent: CCBot\nDisallow: /md/\nAllow: /md/how-to-\n"
     "Disallow: /QA-report-", 1),
}

for key in sys.argv[1:]:
    original = open("robots.txt", encoding="utf-8").read()
    before = hashlib.sha256(original.encode()).hexdigest()
    planted = PLANTS[key](original)
    if planted == original:
        print(f"{key:22} PLANT MATCHED 0 TIMES"); continue
    try:
        open("robots.txt", "w", encoding="utf-8").write(planted)
        out = subprocess.run([sys.executable, "_tools/seo-check.py"],
                             capture_output=True, text=True).stdout
        hit = re.search(r"(?m)^  robots_blocks_own_content \((\d+)\):", out)
        note = re.search(r"groups by longest match, (\d+) blocked", out)
        first = re.search(r"(?m)^    - (robots\.txt:.*)$", out)
        print(f"{key:22} {'FIRES' if hit else 'DID NOT FIRE':12} "
              f"n={hit.group(1) if hit else 0:>4} note_blocked="
              f"{note.group(1) if note else '?'}")
        if first: print(f"{'':22}   {first.group(1)[:150]}")
    finally:
        open("robots.txt", "w", encoding="utf-8").write(original)
        assert hashlib.sha256(
            open("robots.txt", encoding="utf-8").read().encode()
        ).hexdigest() == before, f"{key}: RESTORE FAILED"
