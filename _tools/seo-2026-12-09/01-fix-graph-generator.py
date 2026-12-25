#!/usr/bin/env python3
"""Make `_graph` a list, so the two checks that read it after `_post` can see it.

2026-12-09. `_graph = nodes(docs[name])` binds a *generator*. The very next
statement, `_post = [n for n in _graph ...]`, drains it. Every later read in
that loop body therefore iterates an exhausted generator and sees nothing:

  5446  for _cand in _graph:                      author resolution by @id
  5476  _in = {n["inLanguage"] for n in _graph}   og:locale vs graph language

Both were green because both read zero nodes, on all 126 pages, since the day
they were written. 125 of 126 pages carry `inLanguage` on a top-level graph
node and the check that compares it against `og:locale` had never once read
one.

The edit is one word. It is written as an anchored, idempotent patch rather
than a rewritten file for the reason the 11-16 collision taught: a pass that
replaces this file loses whatever another pass wrote to it that morning.
"""
import os
import sys

SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "seo-check.py")

OLD = """        _graph = nodes(docs[name])
        _post = [n for n in _graph
"""
NEW = """        # list(), not the bare generator: `_post` below drains it, and the
        # author-@id loop and the inLanguage set both read it afterwards. As a
        # generator they read an exhausted iterator and silently saw nothing.
        _graph = list(nodes(docs[name]))
        _post = [n for n in _graph
"""

text = open(SRC, encoding="utf-8").read()

if NEW in text:
    print("already applied; nothing to do")
    sys.exit(0)

if text.count(OLD) != 1:
    sys.exit("anchor found %d times, expected 1; not patching" % text.count(OLD))

open(SRC, "w", encoding="utf-8").write(text.replace(OLD, NEW))
print("patched: _graph is now a list")
