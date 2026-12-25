"""Install the 2026-12-25 invariants into seo-check.py.

Part A, served_junk(): the finding. 90 files that are not content this site
means to publish are in the served commit and no user-agent group blocks
them - 89 .fuse_hidden* snapshots (4.02 MB of stale full-page copies, each
carrying a real page's title, description and JSON-LD @id values at a
non-canonical URL) and one .DS_Store. Verified live-reachable this pass.

Part B, the claim checks. The 12-19 report's named task was to sweep every
sentence that states a number about the corpus. Five such sentences were found
outside the four already held, all five true today and none of them read.

Usage: python3 11-install-checks.py [path-to-seo-check.py]
"""
import sys, re, hashlib

path = sys.argv[1] if len(sys.argv) > 1 else "_tools/seo-check.py"
src = open(path, encoding="utf-8").read()
before = hashlib.sha256(src.encode()).hexdigest()

if "def served_junk(" in src:
    print("0 written: already installed")
    sys.exit(0)

# ---------------------------------------------------------------- Part A
FUNC = '''
def served_junk(robots_text):
    """Files in the served commit that are not content, and that nothing blocks.

    Added 2026-12-25, and this is the pass's finding. It exists because
    publish_state() answered its question on 2026-12-19 - the tree is now
    clean and level with origin/main - and answering it exposed a second
    question nobody had asked: not whether what this file certifies is
    published, but whether anything ELSE is.

    90 files were. 89 `.fuse_hidden*` snapshots, 4.02 MB, each one a byte
    copy of an older version of a real page, left behind by the FUSE mount
    when a file was replaced while open; and one `.DS_Store`, which publishes
    the directory listing of the machine that built the site. They were
    committed with everything else and no Disallow rule in any of the 40
    user-agent groups covers them.

    Why it matters is the GEO half rather than the SEO half. Each snapshot
    carries the real page's `<link rel="canonical">`, so a search engine that
    fetched one should consolidate it, and none is in the sitemap or linked
    from anywhere. But each also carries that page's JSON-LD verbatim,
    including `#article`, `#webpage` and `#organization` @id values, served
    from a different URL and holding an older version of every count and date
    on the page. The 11-17 pass spent itself making one entity one @id so a
    consumer could merge on it; a stale duplicate of the document that
    asserts those ids is the same defect arriving from the other direction.

    The check is deliberately not "no junk in the repo". A repository is
    allowed working files: reports, scratch, the tooling itself. What a
    reader-facing site may not have is a tracked file that is neither content
    it publishes nor blocked from crawlers in every group. So this reads the
    same longest-match arithmetic as robots_blocks_own_content (RFC 9309,
    ties to Allow) and asks it of what git says is in the commit.

    A note and not a fail(), for publish_state's reason: whether a file
    belongs in the commit is the owner's call, and a checker that goes red in
    an unattended publishing run is worse than a note read a day late. The
    count is what makes it unmissable, and the fail() is reserved for the
    case where the junk is reachable AND the site is clean, which is the
    state that means a reader can fetch it today.

    Reports its own coverage (12-05, 12-07): a check that read nothing prints
    the same line as a check that passed.
    """
    import subprocess

    def git(*args):
        try:
            out = subprocess.run(("git",) + args, capture_output=True,
                                 text=True, timeout=30)
        except (OSError, subprocess.SubprocessError):
            return None
        return out.stdout if out.returncode == 0 else None

    if git("rev-parse", "--is-inside-work-tree") is None:
        notes.append("served_junk: not a git work tree (or git unavailable), "
                     "so what else the commit publishes was NOT checked")
        return

    listing = git("ls-files")
    if listing is None:
        notes.append("served_junk: git ls-files failed, so what else the "
                     "commit publishes was NOT checked")
        return

    # Infrastructure a static host is expected to serve. Each is here for a
    # stated reason, per the deliberate-exceptions convention in the README.
    #   CNAME, .nojekyll  - GitHub Pages reads both; neither carries content
    #   robots.txt        - is the file doing the blocking
    #   .gitignore        - fetchable on any Pages site and says nothing a
    #                       reader could be misled by
    infra = {"CNAME", ".nojekyll", "robots.txt", ".gitignore"}

    def is_content(p):
        if p in infra:
            return True
        if p.startswith("md/") and p.endswith(".md"):
            return True
        if "/" in p:
            return False          # everything else in a subdirectory
        return p.endswith((".html", ".png", ".svg", ".xml")) or p in (
            "llms.txt", "llms-full.txt")

    rules_by_group = []
    for chunk in re.split(r"(?im)^user-agent:", robots_text or "")[1:]:
        agent = chunk.splitlines()[0].strip()
        rules = []
        for line in chunk.splitlines()[1:]:
            line = line.split("#", 1)[0].strip()
            hit = re.match(r"(?i)^(allow|disallow)\\s*:\\s*(\\S*)$", line)
            if hit:
                rules.append((hit.group(1).lower(), hit.group(2)))
            elif re.match(r"(?i)^(user-agent|sitemap)\\s*:", line):
                break
        rules_by_group.append((agent, rules))

    def blocked_everywhere(url_path):
        for agent, rules in rules_by_group:
            best = None
            for kind, value in rules:
                if not value:
                    continue
                if url_path.startswith(value.rstrip("*")):
                    ln = len(value.rstrip("*"))
                    if (best is None or ln > best[1]
                            or (ln == best[1] and kind == "allow")):
                        best = (kind, ln, value)
            if not best or best[0] != "disallow":
                return False, agent
        return True, None

    tracked = [p for p in listing.splitlines() if p.strip()]
    noncontent = [p for p in tracked if not is_content(p)]
    exposed = []
    for p in noncontent:
        ok, agent = blocked_everywhere("/" + p)
        if not ok:
            exposed.append((p, agent))

    notes.append(
        "served_junk: %d tracked files, %d of them not content this site "
        "publishes, read against %d user-agent groups by longest match; "
        "%d reachable" % (len(tracked), len(noncontent),
                          len(rules_by_group), len(exposed))
    )
    if not exposed:
        return

    shapes = {}
    for p, agent in exposed:
        key = re.sub(r"[0-9a-f]{6,}", "*", p.rsplit("/", 1)[-1])
        shapes.setdefault(key, []).append(p)
    summary = ", ".join("%s (%d)" % (k, len(v))
                        for k, v in sorted(shapes.items(),
                                           key=lambda kv: -len(kv[1]))[:6])
    notes.append(
        "served_junk: %d tracked files are fetchable and blocked by no "
        "user-agent group: %s. They are not in the sitemap and nothing links "
        "them, but they are served. Either remove them from the commit or "
        "Disallow them in every group." % (len(exposed), summary)
    )

    # Red only when a reader can fetch them today: the commit is what is
    # served, so a clean tree means these are live.
    status = git("status", "--porcelain")
    if status is not None and not status.strip():
        fail("served_junk_live",
             "%d tracked non-content files are reachable on the live site "
             "(the work tree is clean, so the commit is what is served): %s"
             % (len(exposed), summary))


'''

anchor = "# ------------------------------------------------------------------- checks\ndef main():"
if src.count(anchor) != 1:
    print("REFUSED: main() anchor not unique")
    sys.exit(1)
src = src.replace(anchor, FUNC.lstrip("\n") + anchor, 1)

call_anchor = """    # Added 2026-12-08: the tree these invariants certified may not be the
    # tree a reader is served. See publish_state's docstring.
    publish_state()"""
if src.count(call_anchor) != 1:
    print("REFUSED: publish_state call anchor not unique")
    sys.exit(1)
src = src.replace(
    call_anchor,
    call_anchor + """

    # Added 2026-12-25: and whether anything else is served alongside it.
    served_junk(robots)""", 1)

open(path, "w", encoding="utf-8").write(src)
print("1 written: served_junk installed")
print("  sha256 before", before[:16])
print("  sha256 after ", hashlib.sha256(src.encode()).hexdigest()[:16])
