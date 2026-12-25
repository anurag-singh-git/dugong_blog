#!/usr/bin/env python3
"""Make every md twin's lead blockquote a string its own page asserts.

2026-12-16. Each md twin opens with its `# ` title and then a single `> `
blockquote, which is the one-line summary of the dispatch in the rendition the
site tells an answer engine to read instead of the page. Nothing had ever read
it. Measured across all 116:

    86  the page's <meta name="description">, verbatim
    29  the page's visible <p class="article-dek">, verbatim
     1  neither

The 86-to-29 split is two writers writing one block two ways, which is the
10-31 short-answer defect and the 11-22 llms.txt-paragraph defect. Which of the
two strings the lead should carry is an editorial call and is in the report,
not here: both are strings the page really asserts, and the check installed
with this writer accepts either, so it holds whatever that call turns out to
be. That is the 11-29 keywords precedent.

The one that is neither is not an editorial call. On
`how-to-catch-shopify-shipping-labels-you-never-used` the lead is a hybrid:
it opens on the dek's clause and closes on the meta description's, and the
resulting sentence appears nowhere on the page, in any rendition, in feed.xml
or in llms-full.txt. So the one-line summary an answer engine reads first for
that dispatch is a paraphrase of two real summaries and is itself not one of
them, which is the 10-18 defect class - a field stating something the visible
page does not say - in the file the site points a model at.

It is settled to the page's meta description, which is the majority convention
of the two and is already that page's og:description and twitter:description,
so the replacement publishes nothing new. Only this one page is touched: the
29 are left exactly as they are for the owner to settle.

    python3 04-fix-md-lead.py [tree-dir]
"""
import os
import re
import sys

PAGE = "how-to-catch-shopify-shipping-labels-you-never-used"


def lead_span(body):
    """The lead blockquote: the first `> ` line, which must precede the
    metadata list. The READING callout later in the file is also a `> `
    blockquote, so taking the first is not enough on its own - a twin that
    had lost its lead would silently hand this check the callout instead,
    which is the 12-07 unparseable lesson."""
    m = re.search(r"^> (.+)$", body, re.M)
    if not m:
        return None
    canon = body.find("\n- Canonical:")
    if canon != -1 and m.start() > canon:
        return None
    return m


def main(root="."):
    md = os.path.join(root, "md", PAGE + ".md")
    html = os.path.join(root, PAGE + ".html")
    if not os.path.exists(md):
        print("%s: no md twin" % PAGE, file=sys.stderr)
        return 1

    desc = re.search(r'<meta name="description" content="([^"]*)"',
                     open(html, encoding="utf-8").read())
    if not desc:
        print("%s: no meta description to copy" % PAGE, file=sys.stderr)
        return 1
    want = desc.group(1).strip()

    body = open(md, encoding="utf-8").read()
    m = lead_span(body)
    if m is None:
        print("%s: no lead blockquote before the metadata list" % PAGE,
              file=sys.stderr)
        return 1
    if m.group(1).strip() == want:
        print("md/%s.md: lead already the page's meta description" % PAGE)
        return 0

    new = body[:m.start()] + "> " + want + body[m.end():]

    # Assert the edit landed and nothing else moved, which is the 12-04 rule.
    m2 = lead_span(new)
    assert m2 is not None and m2.group(1).strip() == want, "lead not replaced"
    assert new.count("\n") == body.count("\n"), "line count moved"
    assert new.replace("> " + want, "", 1) == body.replace(
        "> " + m.group(1).strip(), "", 1), "something other than the lead moved"

    open(md, "w", encoding="utf-8").write(new)
    print("md/%s.md: lead set to the page's own meta description" % PAGE)
    print("   was: %s" % m.group(1).strip()[:90])
    print("   now: %s" % want[:90])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
