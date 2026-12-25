#!/usr/bin/env python3
"""Name llms.txt and llms-full.txt in the site's own HTML.

2026-12-08 (SEO/GEO pass). The site's whole GEO architecture rests on three
renditions it tells an answer engine to read instead of the page: the
per-dispatch Markdown twin, llms.txt and llms-full.txt. The twin is advertised
properly, on all 112 dispatches, with
`<link rel="alternate" type="text/markdown" href="/md/<slug>.md">`.

The two site-level renditions were named in **no page's HTML at all**. The only
route from this site's markup to either file was a sentence on `404.html`, the
one page the site asks crawlers not to index and the one page a reader reaches
by mistake. Everywhere else they appear is a place nothing parses as a
directive: four `#` comment lines in robots.txt, and llms.txt's own header.
So the files were reachable by guessing the convention and by nothing else.

This is the `.short-answer` defect of 2026-10-31 with the halves swapped.
There the markup shipped and no stylesheet rule ever described it. Here the
rendition shipped, three passes extended it with entity lists, source lists and
section anchors, and no page ever told a crawler it exists.

Two edits, both to `index.html` and to nothing else:

1. Two `<link rel="alternate" type="text/markdown">` elements in the head,
   beside the RSS alternate that has been there since the page was written.
   `rel="alternate"` on a dispatch would be a claim that llms.txt is an
   alternate rendition of *that dispatch*, which is false; on index.html,
   whose canonical url is the site root, it is exactly true. That is why this
   is one file and not 125.

2. `encoding` on the canonical `WebSite` node. Both files are media objects
   that encode this site, which is what schema.org `encoding` means, and each
   carries its own `contentUrl`, `encodingFormat` and a `description` saying
   which of the two it is. The 112 dispatches each carry a deliberately
   partial restatement of `#website` holding `@type`, `@id`, `name` and `url`,
   and the 2026-11-19 doctrine is that a partial restatement is correct and a
   site-level node's canonical definition lives on the page its own `url`
   names. So this goes on index.html and the restatements stay partial; a
   consumer that merges on `@id`, which is the whole argument of the 11-17
   pass, reaches it from any dispatch on the site.

Idempotent: each edit tests for its own output first, which is the 2026-11-22
lesson about a writer whose replacement contains its search text.
"""
import re
import sys

PAGE = "index.html"

LINKS = (
    '<link rel="alternate" type="text/markdown" '
    'title="llms.txt site summary for answer engines" href="/llms.txt" />\n'
    '<link rel="alternate" type="text/markdown" '
    'title="Full article text for answer engines" href="/llms-full.txt" />\n'
)

RSS_LINK = ('<link rel="alternate" type="application/rss+xml" '
            'title="Dugong Field Notes RSS" href="/feed.xml" />\n')

ENCODING = '''      "encoding": [
        {
          "@type": "MediaObject",
          "@id": "https://blog.dugong.live/llms.txt",
          "contentUrl": "https://blog.dugong.live/llms.txt",
          "encodingFormat": "text/markdown",
          "name": "llms.txt",
          "description": "Site summary and index for answer engines: every dispatch with its topic guide and Markdown rendition, and the rules for addressing any section, entity or cited source directly."
        },
        {
          "@type": "MediaObject",
          "@id": "https://blog.dugong.live/llms-full.txt",
          "contentUrl": "https://blog.dugong.live/llms-full.txt",
          "encodingFormat": "text/markdown",
          "name": "llms-full.txt",
          "description": "The complete text of every dispatch, newest first, each one carrying its own entity list, source list and section anchors."
        }
      ],
'''

text = open(PAGE, encoding="utf-8").read()
before = text
did = []

# ---- 1. the two head links, after the RSS alternate ----------------------
if 'href="/llms.txt"' in text and 'href="/llms-full.txt"' in text:
    did.append("head links already present")
else:
    if RSS_LINK not in text:
        sys.exit("FAIL: the RSS alternate line is not where this writer expects "
                 "it; the head has been retyped and this edit needs re-anchoring")
    text = text.replace(RSS_LINK, RSS_LINK + LINKS, 1)
    did.append("added 2 rel=alternate links")

# ---- 2. encoding on the canonical WebSite node ---------------------------
# Anchored on the node's own two identifying lines so no other node can match,
# and inserted before `inLanguage`, which is its last property.
# Anchored on the node's own two identifying lines, which occur once on the
# page, then on the first `inLanguage` after them, which is that node's last
# property. A regex spanning the whole node cannot be used: `publisher` is a
# nested object, so its own closing brace ends any lazy match before
# `inLanguage` is reached, which is what the first version of this writer did.
NODE_HEAD = ('"@type": "WebSite",\n'
             '      "@id": "https://blog.dugong.live/#website",')
LAST_PROP = '"inLanguage": "en"'

if '"encoding"' in text and "MediaObject" in text:
    did.append("encoding already present")
else:
    at = text.find(NODE_HEAD)
    if at < 0:
        sys.exit("FAIL: could not find the canonical WebSite node on index.html")
    if text.count(NODE_HEAD) != 1:
        sys.exit("FAIL: the WebSite node head is not unique on index.html")
    prop = text.find(LAST_PROP, at)
    if prop < 0 or prop - at > 900:
        sys.exit("FAIL: no inLanguage inside the WebSite node; re-anchor this edit")
    line_start = text.rfind("\n", at, prop) + 1
    indent = text[line_start:prop]
    if indent.strip():
        sys.exit("FAIL: inLanguage is not at the start of its own line")
    text = text[:line_start] + ENCODING + text[line_start:]
    did.append("added encoding with 2 MediaObject nodes")

if text != before:
    open(PAGE, "w", encoding="utf-8").write(text)

print("01-advertise-renditions: " + "; ".join(did))
