"""Count how many times each `continue` in seo-check.py actually fires.

The house rule since 2026-12-05 is: count what a check read, do not infer it
from PASS. The 12-07 pass applied that to two checks by hand and recorded that
"nothing else in the file does". There are 169 `continue` statements in the
checker and the output of a check that skipped a page is byte-identical to one
that passed it, so a silent skip is invisible by construction.

This rewrites the checker's AST to bump a counter immediately before every
`continue` and runs it against the real tree. It writes nothing. A tracer was
the obvious instrument and is 10x too slow for the device shell's limit; an
AST rewrite costs nothing measurable.
"""
import ast, os, sys, collections

REPO = os.path.expanduser("~/mnt/dugong_blog")
SRC = os.path.join(REPO, "_tools/seo-check.py")

source = open(SRC, encoding="utf-8").read()
tree = ast.parse(source)

COUNTER = collections.Counter()


class Instrument(ast.NodeTransformer):
    """Replace `continue` with `__probe_skip__(lineno); continue`."""

    def generic_visit(self, node):
        node = super().generic_visit(node)
        for field, value in ast.iter_fields(node):
            if isinstance(value, list):
                new = []
                for stmt in value:
                    if isinstance(stmt, ast.Continue):
                        call = ast.Expr(ast.Call(
                            func=ast.Name(id="__probe_skip__", ctx=ast.Load()),
                            args=[ast.Constant(value=stmt.lineno)],
                            keywords=[]))
                        new.append(ast.copy_location(call, stmt))
                        ast.fix_missing_locations(new[-1])
                    new.append(stmt)
                setattr(node, field, new)
        return node


tree = Instrument().visit(tree)
ast.fix_missing_locations(tree)
code = compile(tree, SRC, "exec")

glb = {"__name__": "seo_check_probed", "__file__": SRC,
       "__probe_skip__": lambda ln: COUNTER.__setitem__(ln, COUNTER[ln] + 1)}

os.chdir(REPO)
rc = 0
try:
    exec(code, glb)
    rc = glb["main"](quiet=True) if "quiet" in glb["main"].__code__.co_varnames \
        else glb["main"]()
except SystemExit as exc:
    rc = exc.code
except TypeError:
    rc = glb["main"]()

lines = source.splitlines()
print("\n==== continue sites, by times fired ====", file=sys.stderr)
total_sites = sum(1 for n in ast.walk(ast.parse(source)) if isinstance(n, ast.Continue))
fired = len(COUNTER)
print("%d of %d continue sites fired; %d never fired"
      % (fired, total_sites, total_sites - fired), file=sys.stderr)
for ln, hits in COUNTER.most_common():
    print("%8d  line %5d  %s" % (hits, ln, lines[ln - 1].strip()), file=sys.stderr)
print("checker rc=%s" % rc, file=sys.stderr)
