#!/usr/bin/env python3
"""Add the 11-29 rows and lessons to _tools/README.md. Idempotent."""
import io, os, sys

TARGET = os.path.join("_tools", "README.md")
MARK = "### A field with five renditions and no reader"

ROWS = """| `itemListOrder` against the dates of the pages a list names (`itemlist_order_claim`) | Added 2026-11-29. Twelve `ItemList` nodes have declared a sort order since they were written and no check had read one. All ten that list whole pages are correct, the eight guides and the two author archives, newest first. The check holds a list of pages and deliberately does not read the two that index anchors inside pages: the question index carries 547 items at `<page>.html#faq-N` over 104 distinct pages, and a host page's `datePublished` is not the sort key of a list of sections within it. A list that mixes the two shapes is refused rather than passed in silence |
| every `speakable` `cssSelector` names an element on its own page (`speakable_selector_unresolved`, `speakable_selector_unsupported`) | Added 2026-11-29. `speakable` is the field that tells a voice assistant and an answer engine which parts of the page to read out, and it is the one GEO field on this site with no visible rendition: a selector that matches nothing is not a degraded answer, it is no answer, and nothing on the page would show it. All 105 resolve today. `short_answer_not_speakable`, added earlier, reads only the `.short-answer` entry of the three; this reads all of them, and fails loudly on a selector that is not a single class rather than skipping what it cannot evaluate |
| a declared `ImageObject` `width`/`height` is the file's own (`image_object_dims`) | Added 2026-11-29. 223 width/height pairs across the site, all correct: `og-image.png` is 1200x630 and `apple-touch-icon.png` is 180x180. A social card is laid out from the stated numbers before the bytes arrive, so a stated pair the file contradicts is a broken card everywhere the page is shared. The nodes are nested rather than top-level, at `image`, `publisher/logo` and one per `blogPost` on the homepage, so the check walks the graph instead of reading `@graph[]` |
"""

LESSON = '''### A field with five renditions and no reader

2026-11-29. `length_claim_divergence` has held since 10-24 that a dispatch's
length agrees across all five places it is written: the two ticker spans, the
JSON-LD `wordCount` and `timeRequired`, the byline `MIN READ` span, and the md
twin's `- Word count:` and `N min read` lines. It is the strongest
rendition-parity check in the file and **nothing in it counts the words in the
article.** Five renditions of one number, mutually enforced, with no path from
any of them to the prose they describe. That is the 11-26 lesson in its purest
form: a check that compares summaries has verified summaries.

This pass went looking for the counting convention and found it. The claim is
the text of the page's `<article>` with `<pre>` and `<blockquote>` removed:
on `how-to-automatically-add-a-free-gift-with-purchase-on-shopify` that is
2,913 words against a stated 2,913, and it was found by removing every subset
of the article's removable blocks and seeing which subset landed. Applied to
all 105 dispatches that convention puts the median page **2 words** from its
claim, which is what says the convention is the right one.

**It is not, however, exact, and so no check shipped.** Two of 105 reproduce
to the word; 18 land within 5; the tail runs to 179 words on
`how-to-bulk-edit-product-prices-on-shopify` and -129 on
`how-to-automatically-clear-dead-stock-on-shopify`. The residue is tokenizer
difference, not drift: an inline `<em>` inside a word, an entity, a
non-breaking space. Whichever tool wrote these numbers counted slightly
differently from `str.split()`, and until that tool is identified **the tail
cannot be separated from the noise**, so a page 179 words out cannot be called
wrong and a band wide enough to pass all 105 would catch nothing. Per the rule
above, a check relaxed to pass is worth nothing, and this one would have been.

Two things for the next run. The convention is written down here so nobody
re-derives it. And the honest statement of the gap is the one worth carrying:
**five renditions agreeing is not one verified number, it is one number
written five times.** The next step is not a wider band, it is finding the
counter.

### A lock with no heartbeat now costs a pass, not just luck

2026-11-29. The 11-25 report asked for two things: the holder refreshes the
lock's mtime on a timer, and a lock is released by the pass that wrote it.
Neither is implemented. This pass opened the tree at 09:19 and found
`_qa_tmp/.seo-pass.lock` reading `pass=qa-2026-11-29 status=running` with a
start of 09:19:42 and an mtime of 09:20:04 that never moved again. The QA pass
wrote nothing to the tree for the whole of this pass.

Four reports have now recorded this collision and the first three were saved
by luck. This one was not saved by luck, it was paid for: with no heartbeat
there is nothing to measure, the standing rule is that a lock under an hour
old means a pass is running, and so this pass **built and tested its work on a
scratch copy and waited** rather than guess. That is the rule working as
written, and it is also the rule's bill arriving. The heartbeat is no longer a
tidiness item.
'''


def main():
    if not os.path.exists(TARGET):
        sys.exit("run me from the repository root")
    text = io.open(TARGET, encoding="utf-8").read()
    if MARK in text:
        print("02: already installed, nothing to do")
        return 0

    # the invariant table ends at the first "### " after the last "| `" row
    anchor = "### A writer that is not idempotent fails on its second run"
    if text.count(anchor) != 1:
        sys.exit("02: refusing to write: table anchor appears %d times"
                 % text.count(anchor))
    out = text.replace(anchor, ROWS + "\n" + anchor, 1)

    tail_anchor = "### Deliberate exceptions"
    if out.count(tail_anchor) != 1:
        sys.exit("02: refusing to write: exceptions anchor appears %d times"
                 % out.count(tail_anchor))
    out = out.replace(tail_anchor, LESSON + "\n" + tail_anchor, 1)

    io.open(TARGET, "w", encoding="utf-8").write(out)
    back = io.open(TARGET, encoding="utf-8").read()
    assert MARK in back
    assert "itemlist_order_claim" in back
    assert "A lock with no heartbeat" in back
    print("02: added 3 table rows and 2 lessons, +%d bytes"
          % (len(back) - len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
