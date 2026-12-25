#!/usr/bin/env python3
"""Plant each shape the two new checks claim to read, against both checkers.

Five reports in a row have found a green check that was green because it was
blind: a glyph it could not match (12-04), a tag it could not parse (12-07), a
declaration flag it could not read (12-08), an iterator it had already
consumed (12-09). A report saying a check was added is not evidence that it
runs, and a check can be in the file, run, and be unable to fail.

So every plant runs twice: against the checker as it stood before 03- ran
(_qa_tmp/seo-check-pre-website-edge-2026-12-14.py) and against today's. The
new checks must be SILENT on the old one and FIRE on today's. Plant 0 is the
control: an ordinary defect both must catch. Without it, a pre-patch run that
failed to start for any reason reports every plant as silent and looks exactly
like proof.

The restore is verified against an md5 taken BEFORE the plant and compared
after, which is the one thing the 12-09 harness did not do: it asserted the
restore against a string the same process had read a moment earlier, which is
sound but self-referential. An outside checksum is the evidence.

One plant per invocation: two checker runs per plant, and a run killed
mid-plant leaves the plant live. That happened to the 12-09 QA pass on this
very mechanism - its plant 0 was still in 404.html when this pass arrived
five days later, because the lock was never released and nobody came back.

    python3 _tools/seo-2026-12-14/04-plant-website-edge.py <0..3|neg>
"""
import hashlib, pathlib, subprocess, sys

OLD = '_qa_tmp/seo-check-pre-website-edge-2026-12-14.py'
NEW = '_tools/seo-check.py'

NESTED_TAIL = '''          "url": "https://blog.dugong.live/",
          "isPartOf": {
            "@type": "WebSite",
            "@id": "https://blog.dugong.live/#website",
            "name": "Dugong Field Notes",
            "url": "https://blog.dugong.live/"
          }
        },'''
BARE_TAIL = '''          "url": "https://blog.dugong.live/"
        },'''

G_NESTED = '''        "url": "https://blog.dugong.live/",
        "isPartOf": {
          "@type": "WebSite",
          "@id": "https://blog.dugong.live/#website",
          "name": "Dugong Field Notes",
          "url": "https://blog.dugong.live/"
        }
      },'''
G_BARE = '''        "url": "https://blog.dugong.live/"
      },'''

PLANTS = [
    # (file, find, replace, label, key that must fire)
    ('how-to-block-a-customer-on-shopify.html',
     '<title>How to block a customer on Shopify from placing orders</title>',
     '<title>How to block a customer on Shopify from placing orders and checking out</title>',
     '[control] a 70-character <title>', 'title_too_long'),
    ('how-to-block-a-customer-on-shopify.html',
     NESTED_TAIL, BARE_TAIL,
     'a dispatch Blog node with no site edge', 'blog_not_in_website'),
    ('shopify-inventory-automation.html',
     G_NESTED, G_BARE,
     'a topic guide that names no WebSite at all', 'website_node_absent'),
    ('index.html',
     '''      "isPartOf": {
        "@id": "https://blog.dugong.live/#website"
      },''',
     '',
     'the home page Blog with its site edge removed', 'blog_not_in_website'),
]


def run(checker):
    r = subprocess.run([sys.executable, '-I', checker, '--quiet'],
                       capture_output=True, text=True)
    return r.stdout + r.stderr, r.returncode


def fired(out, key):
    return key in out


if __name__ == '__main__':
    arg = sys.argv[1]

    if arg == 'neg':
        out, code = run(NEW)
        hits = [k for k in ('website_node_absent', 'blog_not_in_website')
                if fired(out, k)]
        print(f"{'FIRED' if hits else 'SILENT':7s} exit={code}  negative case, "
              f"clean tree (must be SILENT)  {hits}")
        sys.exit(1 if hits else 0)

    rel, find, repl, label, key = PLANTS[int(arg)]
    p = pathlib.Path(rel)
    orig = p.read_bytes()
    before_md5 = hashlib.md5(orig).hexdigest()
    text = orig.decode('utf-8')
    assert text.count(find) == 1, \
        f'anchor appears {text.count(find)} times in {rel}, want exactly 1'

    try:
        p.write_text(text.replace(find, repl, 1), encoding='utf-8')
        assert p.read_bytes() != orig, 'plant did not change the file'
        old_out, old_code = run(OLD)
        new_out, new_code = run(NEW)
    finally:
        p.write_bytes(orig)
        after_md5 = hashlib.md5(p.read_bytes()).hexdigest()
        assert after_md5 == before_md5, \
            f'RESTORE FAILED on {rel}: {before_md5} -> {after_md5}'

    o, n = fired(old_out, key), fired(new_out, key)
    print(f'plant {arg}: {label}')
    print(f'   file       {rel}')
    print(f'   md5        {before_md5} -> {after_md5}  (restored)')
    print(f'   pre-03     {"FIRED" if o else "SILENT"}   exit={old_code}')
    print(f'   today      {"FIRED" if n else "FIRED-NOT"}   exit={new_code}'
          .replace('FIRED-NOT', 'SILENT'))
    want_old = True if arg == '0' else False
    ok = (n is True) and (o is want_old)
    print(f'   verdict    {"OK" if ok else "UNEXPECTED"}  '
          f'(want pre-03={"FIRED" if want_old else "SILENT"}, today=FIRED)')
    sys.exit(0 if ok else 1)
