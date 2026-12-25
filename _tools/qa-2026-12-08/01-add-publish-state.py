#!/usr/bin/env python3
"""
Adds `publish_state`, the 2026-12-08 invariant, to _tools/seo-check.py.

Idempotent by an explicit applied-marker rather than a `new in src` test,
which is the 2026-11-24 lesson: an edit that APPENDS a sibling cannot be
guarded by `new in src and old not in src`, because the old text is a prefix
of the new one and survives the edit.
"""
import re, sys, os

TARGET = "_tools/seo-check.py"
MARKER = "def publish_state("

FUNC = '''
def publish_state():
    """Whether the tree these invariants just certified is the tree a reader gets.

    Added 2026-12-08 (QA pass), and it is the one fact the other hundred-odd
    invariants in this file could not see. That morning this checker was
    green on 125 rendered pages and 112 dispatches while blog.dugong.live
    served 120 sitemap URLs whose newest lastmod was 2026-12-04. Four
    dispatches, one per day from 12-05 to 12-08, had been written, wired into
    every rendition, checked by every check here, and never committed; so had
    the contrast fixes of the 12-07 QA pass. `origin/main` and `HEAD` were
    equal, so nothing was even waiting to be pushed.

    "Agreement is not truth" was the 11-16 lesson about a date agreeing with
    its own sitemap entry while both were stale. This is that lesson about
    the repository: a tree can satisfy every invariant it has and still be a
    tree nobody is reading.

    Deliberately a NOTE and not a fail(). Whether to publish is the owner's
    call, and a checker that goes red in an unattended publishing run is a
    worse failure than a note that is read a day late. Promote it to fail()
    once the pipeline is known to tolerate a non-zero exit.

    Reports its own coverage, per the 12-05 and 12-07 lessons: "not a git
    work tree" and "git unavailable" are stated rather than skipped in
    silence, because a check that reads nothing prints the same line as a
    check that passes. This matters here more than usual, because the sweeps
    in this repository run in a cloud container where the tree is an extract
    and there is no .git at all.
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
        notes.append("publish_state: not a git work tree (or git unavailable), "
                     "so whether this tree is published was NOT checked")
        return

    status = git("status", "--porcelain")
    if status is None:
        notes.append("publish_state: git status failed, so whether this tree "
                     "is published was NOT checked")
        return

    # Only what a reader is served counts. Reports, scratch and the tooling
    # itself are allowed to sit uncommitted; a dispatch is not.
    reader_facing = []
    for line in status.splitlines():
        if len(line) < 4:
            continue
        path = line[3:].split(" -> ")[-1].strip().strip('"')
        if path.startswith(("_qa_tmp/", "_tools/", ".claude/")):
            continue
        if re.match(r"(QA-report|SEO-GEO-report|blog-run)-\\d{4}-\\d{2}-\\d{2}", path):
            continue
        if path.endswith((".pyc", ".DS_Store")) or "__pycache__" in path:
            continue
        if path.endswith((".html", ".md", ".xml", ".txt", ".png", ".svg", ".ico")) \\
                or path in ("CNAME", ".nojekyll"):
            reader_facing.append((line[:2].strip() or "??", path))

    ahead = git("rev-list", "--count", "origin/main..HEAD")
    behind = git("rev-list", "--count", "HEAD..origin/main")

    if reader_facing:
        new = [p for st, p in reader_facing if st == "??"]
        mod = [p for st, p in reader_facing if st != "??"]
        head = git("log", "-1", "--format=%h %ci")
        notes.append(
            "publish_state: %d reader-facing files are NOT COMMITTED "
            "(%d never tracked, %d modified). HEAD is %s. These pages pass "
            "every invariant above and no reader is being served them. "
            "First few never-tracked: %s"
            % (len(reader_facing), len(new), len(mod),
               (head or "unknown").strip(), ", ".join(sorted(new)[:4]) or "none"))
    if ahead and ahead.strip().isdigit() and int(ahead.strip()) > 0:
        notes.append("publish_state: %s commit(s) on HEAD are not on "
                     "origin/main, so they are not published"
                     % ahead.strip())
    if behind and behind.strip().isdigit() and int(behind.strip()) > 0:
        notes.append("publish_state: origin/main is %s commit(s) ahead of "
                     "HEAD; this tree is not what is being served"
                     % behind.strip())
    if not reader_facing and not (ahead or "0").strip().strip("0"):
        notes.append("publish_state: the work tree is clean and level with "
                     "origin/main, so what these invariants certify is what "
                     "is published")


'''

CALL_OLD = """    # --------------------------------------------------------------- report
    print(f"seo-check: {len(rendered)} rendered pages, {len(stubs)} redirect stubs, \""""

CALL_NEW = """    # Added 2026-12-08: the tree these invariants certified may not be the
    # tree a reader is served. See publish_state's docstring.
    publish_state()

    # --------------------------------------------------------------- report
    print(f"seo-check: {len(rendered)} rendered pages, {len(stubs)} redirect stubs, \""""

ANCHOR = "def read(path):"

src = open(TARGET, encoding="utf-8").read()
if MARKER in src:
    print("already applied, nothing to do")
    sys.exit(0)

assert src.count(ANCHOR) == 1, "read() anchor is not unique"
assert src.count(CALL_OLD) == 1, "report anchor is not unique"

src = src.replace(ANCHOR, FUNC.lstrip("\n") + ANCHOR, 1)
src = src.replace(CALL_OLD, CALL_NEW, 1)
open(TARGET, "w", encoding="utf-8").write(src)
print("applied: publish_state added and wired into main()")
