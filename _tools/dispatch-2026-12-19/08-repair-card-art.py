# -*- coding: utf-8 -*-
"""Strip the card art left behind on demoted homepage cards.

Stage 04 promotes the new dispatch to `card card-tall` with a `card-art
card-art-2` block and demotes yesterday's tall card to a plain `card`,
removing its art with a regex that matches `card-art-1`. The template has
written `card-art-2` for at least seven runs, so the regex has matched
nothing and every demoted card has kept its art: on 2026-12-19 eight of the
119 cards in the homepage grid carried an art block, one of them the current
tall card and the other seven the demoted dispatches of 12-08 to 12-18,
against 111 plain cards with none. The reader saw seven emoji tiles in a grid
whose other 111 entries are text.

Same drift shape as the hero masthead and the tag cloud in the checker's
README: written at publication, never revisited, and invisible because
nothing reads it. The regex in 04 is corrected to `card-art-\\d` in the same
pass, so the next run demotes cleanly and this script is a one-off.

Idempotent: a plain card with no art is left alone.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
os.chdir(ROOT)

ART = re.compile(r'(<a class="card" href="[^"]+"[^>]*>)\n'
                 r'      <div class="card-art card-art-\d">\n'
                 r'(?:.*?)\n      </div>', re.S)

s = open("index.html", encoding="utf-8").read()
s, n = ART.subn(r"\g<1>", s)
open("index.html", "w", encoding="utf-8").write(s)
print("card art stripped from %d demoted card(s)" % n)

tall = len(re.findall(r'<div class="card-art card-art-\d">', s))
print("art blocks remaining on index.html: %d (the tall card keeps its own)" % tall)
