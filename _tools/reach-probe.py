#!/usr/bin/env python3
"""Ask of every `fail()` site in seo-check.py whether control can reach it.

    python3 _tools/reach-probe.py            # only the sites that cannot fire
    python3 _tools/reach-probe.py --all      # every site with its loop count
    python3 _tools/reach-probe.py --keys     # one line per check key

Added 2026-12-09, as the other half of `skip-probe.py`.

`skip-probe.py` counts how many times each `continue` fires, which finds a
check that looked at its candidates and walked past them. It cannot find the
opposite and worse case: a check whose loop **never iterated at all**. A
`continue` inside a loop that never runs is cold, and so is a `continue`
guarding a documented exemption that correctly never applies. The 12-08 report
read 92 cold sites and could not tell those two apart without opening each one.

This measures the thing that actually distinguishes them. Every `fail(key, ...)`
call is the only way this checker reports a defect, so a `fail()` site is a
check. For each one, this walks the chain of `for`/`while` loops enclosing it
and prints the iteration count of **every loop in the chain, outermost first**.

The chain is the whole point, and the first version of this probe got it wrong
by reporting only the innermost count. Two shapes produce an innermost count of
0 and they are opposites:

    for name in rendered:                      # 126 - the candidate set
        for bad in re.findall(BAD, read(name)):#   0 - nothing matched
            fail("site_name_in_link_text", ...)

That check read 126 pages and found no defect. It is healthy, and three of them
were briefly written up as dead on 2026-12-09 before the chain was printed. The
dead shape is the other one, where the **outermost** count is 0: no input ever
reached the check, which is the `readnext_section_unparseable` defect of 12-07,
read 0 of 111 dispatches and green for nineteen days. So a check is reported
unreachable on its outermost count and never on its innermost.

**A syntactic walk is not enough, which cost this probe its second false
positive on the same afternoon.** `rendition_heading_gap` lives inside the
nested helper `heading_gap`, and the loop that drives it is the
`for md_path in glob(...)` at its *call site*, outside the `def`. Walking
parent AST nodes finds no loop above it and reported the check unreachable
when it reads all 113 md files. So the chain crosses function boundaries by
counting **function entries** as well as loop iterations: a `fail()` inside a
helper is driven by however many times that helper was entered. Any probe of
this file that stops at a `def` will mis-read every check written as a helper,
and this one has fourteen of them.

Like `skip-probe.py` this rewrites the checker's AST in memory, writes nothing,
and changes nothing on disk.

**Reading the output.** An outermost count of 0 is the finding. Three other
readings are not defects and are reported as themselves:

- `no enclosing loop` - the check runs once at module or function level. It is
  reached whenever `main()` is; there is no coverage question to ask.
- a count far below the candidate set - the loop ran, but on a fraction of what
  it should see. Check it against the real total before concluding anything;
  the 12-08 report mistook three healthy checks for defective ones by
  comparing against the wrong page count.
- a trailing 0 in the chain - the candidate loop read its inputs and none of
  them matched the defect. That is a check doing its job, and `--clean` lists
  these separately because a check that has never once matched is still worth
  an occasional look: it is either guarding a fixed defect or it no longer
  matches the markup the site ships.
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
parser.add_argument("--all", action="store_true",
                    help="every fail() site, not only the unreachable ones")
parser.add_argument("--keys", action="store_true",
                    help="collapse to one line per check key")
parser.add_argument("--clean", action="store_true",
                    help="checks whose candidate loop ran but never matched")
parser.add_argument("--blocks", action="store_true",
                    help="loop and function bodies that were never entered")
args = parser.parse_args()

source = open(SRC, encoding="utf-8").read()
loops = collections.Counter()


BLOCK = (ast.For, ast.AsyncFor, ast.While, ast.FunctionDef,
         ast.AsyncFunctionDef)


class Instrument(ast.NodeTransformer):
    """Bump a counter as the first statement of every loop and function body.

    Functions are counted because a `fail()` written inside a helper is driven
    by the loop at the helper's call site, which is not an AST ancestor of it.
    Counting entries to the helper measures that loop without having to find
    it.

    The callable is named `__probe_loop__` for the reason skip-probe.py
    records: a short name risks colliding with one the checker already binds,
    which Python then reads as a local and the probe dies on the first page.
    """

    def generic_visit(self, node):
        node = super().generic_visit(node)
        if isinstance(node, BLOCK):
            call = ast.Expr(ast.Call(
                func=ast.Name(id="__probe_loop__", ctx=ast.Load()),
                args=[ast.Constant(value=node.lineno)],
                keywords=[]))
            ast.copy_location(call, node)
            ast.fix_missing_locations(call)
            # A docstring must stay first or it stops being one.
            body = node.body
            if (isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
                    and body and isinstance(body[0], ast.Expr)
                    and isinstance(body[0].value, ast.Constant)
                    and isinstance(body[0].value.value, str)):
                node.body = [body[0], call] + body[1:]
            else:
                node.body = [call] + body
        return node


base = ast.parse(source)

# Parent links, so a fail() site can name the loops that enclose it.
parent = {}
for node in ast.walk(base):
    for child in ast.iter_child_nodes(node):
        parent[child] = node


def enclosing_loops(node):
    """Innermost-first list of enclosing loop and function linenos."""
    chain, cur = [], parent.get(node)
    while cur is not None:
        if isinstance(cur, BLOCK):
            chain.append(cur.lineno)
        cur = parent.get(cur)
    return chain


def key_of(call):
    """The check key, when the first argument is a literal."""
    if call.args and isinstance(call.args[0], ast.Constant):
        return str(call.args[0].value)
    return "<computed>"


sites = []
for node in ast.walk(base):
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
            and node.func.id == "fail"):
        sites.append((node.lineno, key_of(node), enclosing_loops(node)))
sites.sort()

tree = Instrument().visit(ast.parse(source))
ast.fix_missing_locations(tree)

glb = {"__name__": "seo_check_probed", "__file__": SRC,
       "__probe_loop__": lambda ln: loops.__setitem__(ln, loops[ln] + 1)}

os.chdir(REPO)
exec(compile(tree, SRC, "exec"), glb)

stdout = sys.stdout
try:
    sys.stdout = open(os.devnull, "w")
    rc = glb["main"]()
finally:
    sys.stdout.close()
    sys.stdout = stdout

all_loops = {n.lineno for n in ast.walk(base) if isinstance(n, BLOCK)}

def counts(chain):
    """Iteration counts for a loop chain, outermost first."""
    return [loops[ln] for ln in reversed(chain)]


dead, clean, live, loopless = [], [], [], []
for lineno, key, chain in sites:
    if not chain:
        loopless.append((lineno, key, chain))
    elif counts(chain)[0] == 0:  # outermost block never entered
        dead.append((lineno, key, chain))
    elif 0 in counts(chain):
        clean.append((lineno, key, chain))
    else:
        live.append((lineno, key, chain))

srclines = source.splitlines()


def chainstr(chain):
    return " -> ".join(str(c) for c in counts(chain)) or "-"


print("checker exit status: %s" % rc)
print("%d loop and function bodies instrumented; %d ran, %d never entered"
      % (len(all_loops), len(loops), len(all_loops) - len(loops)))
print("%d fail() sites: %d reached and matched-capable, %d read their inputs "
      "and never matched, %d at function or module level, %d UNREACHABLE"
      % (len(sites), len(live), len(clean), len(loopless), len(dead)))
print()

if args.keys:
    by_key = collections.defaultdict(list)
    for lineno, key, chain in dead + clean + live + loopless:
        by_key[key].append(chainstr(chain))
    print("%-44s %-6s %s" % ("check key", "sites", "loop chain, outermost first"))
    for key in sorted(by_key):
        print("%-44s %-6d %s" % (key, len(by_key[key]), " | ".join(by_key[key])))
    sys.exit(0)

if args.blocks:
    # A function defined and never entered is the purest form of the 11-16
    # failure: a check written, checked in, and never wired to a caller. A
    # loop never entered is the ordinary case of an empty candidate set.
    kind, label = {}, {}
    for n in ast.walk(base):
        if isinstance(n, BLOCK):
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                kind[n.lineno], label[n.lineno] = "function", n.name
            else:
                kind[n.lineno] = "loop"
                label[n.lineno] = srclines[n.lineno - 1].strip()[:72]
    print("%-7s %-9s %s" % ("line", "kind", "never entered"))
    for ln in sorted(all_loops - set(loops)):
        print("%-7s %-9s %s" % (ln, kind[ln], label[ln]))
    sys.exit(0)

if args.clean:
    print("candidate loop ran, defect never matched:")
    print("%-7s %-44s %s" % ("line", "check key", "loop chain"))
    for lineno, key, chain in clean:
        print("%-7d %-44s %s" % (lineno, key, chainstr(chain)))
    sys.exit(0)

if dead:
    print("UNREACHABLE - the outermost enclosing loop never iterated:")
    print("%-7s %-44s %s" % ("line", "check key", "loop chain"))
    for lineno, key, chain in dead:
        print("%-7d %-44s %s" % (lineno, key, chainstr(chain)))
    print()
else:
    print("no fail() site is unreachable: every check read at least one input.")
    print()

if args.all:
    print("reached, defect-capable:")
    print("%-7s %-44s %s" % ("line", "check key", "loop chain"))
    for lineno, key, chain in live:
        print("%-7d %-44s %s" % (lineno, key, chainstr(chain)))
    print()
    print("no enclosing loop (runs once when main() does):")
    print("%-7s %s" % ("line", "check key"))
    for lineno, key, _ in loopless:
        print("%-7d %s" % (lineno, key))
