#!/usr/bin/env python3
"""Count how many times each `continue` in seo-check.py actually fires.

    python3 _tools/skip-probe.py              # every site that fired
    python3 _tools/skip-probe.py --top 20     # the twenty busiest
    python3 _tools/skip-probe.py --cold       # sites that never fired

Added 2026-12-08. The standing rule since 2026-12-05 is **count what a check
read; do not infer it from PASS**, and the 12-07 report closed by saying that
the two checks repaired that day print their coverage and *nothing else in the
file does*. There are now 166 `continue` statements in `seo-check.py`, and the
output of a check that skipped a page is byte-identical to the output of one
that approved it, so a silent skip cannot be found by reading the report. It
has to be measured.

This rewrites the checker's own AST to bump a counter immediately before every
`continue`, then runs it against the tree. It writes nothing and changes
nothing on disk; the instrumented module exists only in memory. A `settrace`
tracer was the obvious instrument and is roughly ten times too slow for the
device shell's limit, where a plain run already takes 30 seconds. An AST
rewrite costs nothing measurable.

**Reading the output.** A high count is not a defect. Most of these sites are
loop filters doing their job: skipping non-dispatch pages, skipping JSON nodes
of the wrong type, skipping hrefs that are external. Two shapes are worth
opening:

- A count that **equals the candidate set** means the loop skipped everything
  it looked at. That is the `readnext_section_unparseable` defect of 12-07,
  where a check read 0 of 111 dispatches for nineteen days and passed.
- A `continue` that fires because **a pattern did not match**, rather than
  because a documented exemption applied. That is where this file's last four
  findings came from, and on 2026-12-08 it is what turned up 1,520 unevaluated
  contrast pairings behind a note that said 4,658 were "considered".

Before concluding anything from a count, check it against the real candidate
total. The first reading of this probe's output mistook three healthy checks
for defects by comparing their skip counts against 124 rendered pages when
there are 125.
"""
import argparse
import ast
import collections
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SRC = os.path.join(HERE, "seo-check.py")

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--top", type=int, default=0,
                    help="show only the N busiest skip sites")
parser.add_argument("--cold", action="store_true",
                    help="list the sites that never fired instead")
args = parser.parse_args()

source = open(SRC, encoding="utf-8").read()
counter = collections.Counter()


class Instrument(ast.NodeTransformer):
    """Insert `__probe_skip__(<lineno>)` before every `continue`.

    The counter is called by a name no identifier in the checker uses. An
    earlier version called it `_skip`, which the checker already binds at the
    `.skip-link` check, so Python read it as a local of `main()` and the probe
    died with `UnboundLocalError` on the first page.
    """

    def generic_visit(self, node):
        node = super().generic_visit(node)
        for field, value in ast.iter_fields(node):
            if not isinstance(value, list):
                continue
            rebuilt = []
            for stmt in value:
                if isinstance(stmt, ast.Continue):
                    call = ast.Expr(ast.Call(
                        func=ast.Name(id="__probe_skip__", ctx=ast.Load()),
                        args=[ast.Constant(value=stmt.lineno)],
                        keywords=[]))
                    ast.copy_location(call, stmt)
                    ast.fix_missing_locations(call)
                    rebuilt.append(call)
                rebuilt.append(stmt)
            setattr(node, field, rebuilt)
        return node


total_sites = sum(1 for n in ast.walk(ast.parse(source))
                  if isinstance(n, ast.Continue))
tree = Instrument().visit(ast.parse(source))
ast.fix_missing_locations(tree)

glb = {"__name__": "seo_check_probed", "__file__": SRC,
       "__probe_skip__": lambda ln: counter.__setitem__(ln, counter[ln] + 1)}

os.chdir(REPO)
exec(compile(tree, SRC, "exec"), glb)

stdout = sys.stdout
try:
    sys.stdout = open(os.devnull, "w")
    rc = glb["main"]()
finally:
    sys.stdout.close()
    sys.stdout = stdout

lines = source.splitlines()


def context(lineno):
    """The nearest enclosing `for`/`while` or guarding `if`, for legibility."""
    for back in range(lineno - 1, max(0, lineno - 14), -1):
        stripped = lines[back - 1].strip()
        if stripped.startswith(("for ", "while ", "if ", "elif ")):
            return stripped[:96]
    return lines[lineno - 1].strip()[:96]


print("checker exit status: %s" % rc)
print("%d of %d continue sites fired; %d never fired"
      % (len(counter), total_sites, total_sites - len(counter)))
print()

if args.cold:
    cold = sorted({n.lineno for n in ast.walk(ast.parse(source))
                   if isinstance(n, ast.Continue)} - set(counter))
    print("%-7s  %s" % ("line", "nearest enclosing clause"))
    for lineno in cold:
        print("%-7d  %s" % (lineno, context(lineno)))
else:
    rows = counter.most_common(args.top or None)
    print("%-9s %-7s  %s" % ("fired", "line", "nearest enclosing clause"))
    for lineno, hits in rows:
        print("%-9d %-7d  %s" % (hits, lineno, context(lineno)))
