#!/usr/bin/env python3
"""Plant one shape that curly_apostrophe claims to read, in the tree, and watch
it fire. The 2026-11-16 lesson: a report that says a check was added is not
evidence that it runs. The 2026-11-20 lesson: the first version of a check can
be in the file, run, and be unable to fail.

One plant per invocation, because six checker runs in one call exceed the
device shell's limit and a run killed mid-plant leaves the plant live: that
happened on the first attempt of this pass and cost a revert of llms-full.txt.
The plant is reverted byte-for-byte before this script returns, and the revert
is asserted.

    python3 _tools/qa-2026-12-09/03-plant-curly-apostrophe.py <0..4|neg>
"""
import subprocess, pathlib, sys

PLANTS = [
    ('404.html',      "Latest dispatches", "Latest’ dispatches",  'literal U+2019 in a page'),
    ('404.html',      "Latest dispatches", "Latest&rsquo; dispatches", 'entity in a page'),
    ('md/how-to-block-a-customer-on-shopify.md', "- Author:", "- Auth’or:", 'literal U+2019 in an md twin'),
    ('llms-full.txt', "# Dugong",          "# Dug&#8217;ong",          'numeric entity in llms-full.txt'),
    ('llms.txt',      "# Dugong",          "# Dug&#x2019;ong",         'hex entity in llms.txt'),
]

arg = sys.argv[1]
if arg == 'neg':
    r = subprocess.run([sys.executable, '_tools/seo-check.py', '--quiet'],
                       capture_output=True, text=True)
    fired = 'curly_apostrophe' in r.stdout + r.stderr
    print(f"{'FIRED' if fired else 'SILENT':7s} exit={r.returncode}  "
          f"negative case, clean tree (must be SILENT)")
    sys.exit(1 if fired else 0)

rel, find, repl, label = PLANTS[int(arg)]
p = pathlib.Path(rel)
orig = p.read_bytes()
text = orig.decode('utf-8')
assert text.count(find) >= 1, f'anchor {find!r} not in {rel}'
try:
    p.write_text(text.replace(find, repl, 1), encoding='utf-8')
    r = subprocess.run([sys.executable, '_tools/seo-check.py', '--quiet'],
                       capture_output=True, text=True)
    out = r.stdout + r.stderr
    fired = 'curly_apostrophe' in out
finally:
    p.write_bytes(orig)
    assert p.read_bytes() == orig, f'REVERT FAILED on {rel}'
line = [l for l in out.split('\n') if 'curly_apostrophe' in l or rel in l]
print(f"{'FIRED' if fired else 'SILENT':7s} exit={r.returncode}  {label}  ({rel})")
for l in line[:2]:
    print('   ', l.strip()[:160])
sys.exit(0 if fired else 1)
