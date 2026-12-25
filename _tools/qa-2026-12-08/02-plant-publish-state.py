#!/usr/bin/env python3
"""
Plants every branch of publish_state and asserts each one fires.

The 2026-11-16 lesson: "a report that says a check was added is not evidence
that it runs." The 12-07 lesson adds that a plant which does NOT fire has two
explanations and the boring one is likelier. So each branch below is built as
a real git work tree in _qa_tmp and the note it produces is asserted by
substring, not eyeballed.
"""
import importlib.util, os, subprocess, sys, tempfile, shutil

ROOT = os.path.abspath(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
CHECKER = os.path.join(ROOT, "_tools", "seo-check.py")

spec = importlib.util.spec_from_file_location("seocheck", CHECKER)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)          # module level only; main() is guarded

def run(cmd, cwd):
    subprocess.run(cmd, cwd=cwd, check=True, capture_output=True)

def probe(setup):
    """Build a fixture, call publish_state inside it, return the notes."""
    base = os.environ.get("PLANT_DIR") or os.path.expanduser("~/plant-fixtures")
    os.makedirs(base, exist_ok=True)
    d = tempfile.mkdtemp(prefix="plant-", dir=os.environ.get("PLANT_DIR") or os.path.expanduser("~/plant-fixtures"))
    try:
        setup(d)
        cwd = os.getcwd()
        os.chdir(d)
        mod.notes.clear()
        try:
            mod.publish_state()
        finally:
            os.chdir(cwd)
        return list(mod.notes)
    finally:
        shutil.rmtree(d, ignore_errors=True)

def bare_origin(d):
    """A real origin/main to measure against, so the fixtures are honest."""
    up = os.path.join(d, "upstream.git")
    run(["git", "init", "--bare", "-b", "main", up], d)
    return up

def init(d, with_origin=True):
    run(["git", "init", "-b", "main", "."], d)
    run(["git", "config", "user.email", "qa@example.invalid"], d)
    run(["git", "config", "user.name", "qa"], d)
    open(os.path.join(d, "index.html"), "w").write("<html></html>")
    run(["git", "add", "index.html"], d)
    run(["git", "commit", "-m", "base"], d)
    if with_origin:
        up = bare_origin(d)
        run(["git", "remote", "add", "origin", up], d)
        run(["git", "push", "-u", "origin", "main"], d)

CASES = []

def case(name, want):
    def deco(fn):
        CASES.append((name, fn, want)); return fn
    return deco

@case("not a git work tree", "was NOT checked")
def _(d):
    pass                                   # plain directory, no git init

@case("an origin that cannot be read", "was NOT confirmed")
def _(d):
    init(d, with_origin=False)

@case("clean and level with origin", "what is published")
def _(d):
    init(d)

@case("an untracked dispatch", "never tracked")
def _(d):
    init(d)
    open(os.path.join(d, "how-to-plant.html"), "w").write("<html></html>")

@case("a modified page", "modified")
def _(d):
    init(d)
    open(os.path.join(d, "index.html"), "a").write("<!-- edited -->")

@case("a commit that was never pushed", "not on origin/main")
def _(d):
    init(d)
    open(os.path.join(d, "index.html"), "a").write("<!-- edited -->")
    run(["git", "commit", "-am", "unpushed"], d)

@case("scratch and reports only, which must NOT fire", "what is published")
def _(d):
    init(d)
    os.makedirs(os.path.join(d, "_qa_tmp"), exist_ok=True)
    open(os.path.join(d, "_qa_tmp", "junk.html"), "w").write("x")
    open(os.path.join(d, "QA-report-2026-12-08.md"), "w").write("x")
    os.makedirs(os.path.join(d, "_tools"), exist_ok=True)
    open(os.path.join(d, "_tools", "x.py"), "w").write("x")

bad = 0
for name, setup, want in CASES:
    got = probe(setup)
    joined = " || ".join(got)
    ok = want in joined
    if not ok:
        bad += 1
    print("%-52s %s" % (name, "FIRED as expected" if ok else "*** DID NOT FIRE ***"))
    for n in got:
        print("      note:", n[:150])
    if not ok:
        print("      expected substring: %r" % want)

print("\n%d of %d branches behaved as planted" % (len(CASES) - bad, len(CASES)))
sys.exit(1 if bad else 0)
