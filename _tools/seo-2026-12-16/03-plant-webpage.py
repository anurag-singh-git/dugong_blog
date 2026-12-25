#!/usr/bin/env python3
"""Plant each branch of the page node checks and assert it fires.

The 11-16 rule: a report saying a check was added is not evidence that it
runs. Each branch is asserted against the FAIL CATEGORY HEADER rather than a
bare substring, which is the 12-08 lesson: a key name also appears in this
checker's own notes and comments, so `key in output` can pass while the check
under test is blind.

Each plant is applied, the checker is run, the output is asserted, and the
victim file is restored from a backup taken first. Run from a scratch copy,
never the tree, which is the 12-14 rule: a finally cannot survive the device
shell's SIGKILL.

    python3 03-plant-webpage.py <branch> [branch ...]
"""
import json
import os
import re
import subprocess
import sys

DISPATCH = "how-to-block-a-customer-on-shopify.html"
GUIDE = "shopify-inventory-automation.html"
ORG = '"publisher": {\n        "@id": "https://blog.dugong.live/#organization"\n      },\n'


def node_span(html, page):
    key = '"@id": "%s%s#webpage"' % ("https://blog.dugong.live/", page)
    hits = [m.start() for m in re.finditer(re.escape(key), html)]
    for i in hits:
        start = html.rindex("{", 0, i)
        if '"@type": "WebPage"' not in html[start:i]:
            continue
        depth = 0
        j = start
        while j < len(html):
            if html[j] == "{":
                depth += 1
            elif html[j] == "}":
                depth -= 1
                if depth == 0:
                    return start, j + 1
            j += 1
    raise SystemExit("no node span in " + page)


def edit(page, fn):
    h = open(page, encoding="utf-8").read()
    out = fn(h)
    open(page, "w", encoding="utf-8").write(out)


def drop_publisher(h):
    return h.replace("      " + ORG, "", 1)


def drop_publisher_guide(h):
    # The guides carry the five-line partial restatement instead of a ref.
    m = re.search(r'\n      "publisher": \{.*?\n      \},', h, re.S)
    return h[:m.start()] + h[m.end():]


def unresolved_publisher(h):
    return h.replace(
        "https://blog.dugong.live/#organization",
        "https://blog.dugong.live/#not-an-organization", 1)


def publisher_not_a_node(h):
    return h.replace("      " + ORG, '      "publisher": "Dugong",\n', 1)


def drop_description(h):
    s, e = node_span(h, DISPATCH)
    node = h[s:e]
    new = re.sub(r'\n      "description": "[^"]*",', "", node, count=1)
    assert new != node, "description plant did not land"
    return h[:s] + new + h[e:]


def wrong_description(h):
    s, e = node_span(h, DISPATCH)
    node = h[s:e]
    new = re.sub(r'(\n      "description": )"[^"]*"',
                 r'\1"A description this page does not say anywhere."',
                 node, count=1)
    assert new != node, "wrong-description plant did not land"
    return h[:s] + new + h[e:]


def break_all_urls(h):
    # The zero-coverage branch: no page node's url is its own page any more.
    return h.replace('"url": "https://blog.dugong.live/',
                     '"url": "https://example.invalid/')


BRANCHES = {
    "publisher_absent_dispatch":
        (DISPATCH, drop_publisher, "pagenode_without_publisher"),
    "publisher_absent_guide":
        (GUIDE, drop_publisher_guide, "pagenode_without_publisher"),
    "publisher_unresolved":
        (DISPATCH, unresolved_publisher, "pagenode_publisher_unresolved"),
    "publisher_not_a_node":
        (DISPATCH, publisher_not_a_node, "pagenode_publisher_unresolved"),
    "description_absent":
        (DISPATCH, drop_description, "pagenode_without_description"),
    "description_not_page_desc":
        (DISPATCH, wrong_description, "pagenode_description_not_page_desc"),
    "no_page_node_found":
        ("ALL", break_all_urls, "pagenode_without_publisher"),
}


def run_checker():
    p = subprocess.run([sys.executable, "_tools/seo-check.py", "--quiet"],
                       capture_output=True, text=True, timeout=600)
    return p.stdout + p.stderr


def victims(page):
    if page != "ALL":
        return [page]
    return sorted(f for f in os.listdir(".") if f.endswith(".html"))


def main(names):
    rc = 0
    for name in names:
        page, fn, expect = BRANCHES[name]
        files = victims(page)
        backups = {f: open(f, encoding="utf-8").read() for f in files}
        try:
            for f in files:
                edit(f, fn)
            # The 12-04 rule: assert the plant landed before concluding
            # anything from a silent check. A malformed plant that breaks the
            # document fires jsonld_invalid first and the check under test is
            # never reached, which looks identical to a check that does not
            # work.
            for f in files:
                for m in re.finditer(
                        r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',
                        open(f, encoding="utf-8").read(), re.S):
                    json.loads(m.group(1))
            out = run_checker()
            header = "\n  %s (" % expect
            fired = header in out
            print("%-28s %-8s %s" % (name, "FIRES" if fired else "SILENT",
                                     expect))
            if not fired:
                rc = 1
                for line in out.splitlines():
                    if line.startswith("seo-check:"):
                        print("      " + line)
        finally:
            for f, body in backups.items():
                open(f, "w", encoding="utf-8").write(body)
        # Negative case: the restore really restored.
        for f, body in backups.items():
            assert open(f, encoding="utf-8").read() == body, f
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or sorted(BRANCHES)))
