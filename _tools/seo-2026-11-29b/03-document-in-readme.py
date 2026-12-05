#!/usr/bin/env python3
"""Six rows in the invariant table and two lessons in _tools/README.md."""
import os
import sys

TARGET = "_tools/README.md"
TABLE_ANCHOR = "\n### A writer that is not idempotent fails on its second run, not its first\n"
LESSON_ANCHOR = "\n### Deliberate exceptions\n"
SENTINEL = "font_css_blocking"

ROWS = """| the Google Fonts stylesheet does not block first paint (`font_css_blocking`, `font_css_pattern`) | Added 2026-11-29 (second pass), with the fix. The site loads **no images and no stylesheet of its own**, all CSS being inline, so this one third-party `<link>` was the whole of its render-blocking cost: every page's first paint waited on a round trip to `fonts.googleapis.com` and nothing else. Measured in the container with the font response delayed 2000ms, first contentful paint was 2172ms on `index.html` against **172ms** for the non-blocking triple, 2104 against 112 on a dispatch, 2036 against 40 on `404.html`, and the sheet applies in both. `render-diff.js` reports pixels and visible text identical at 1280 and 390 on 23 pages, and every body element's geometry and paint identical; its DOM and geom channels differ only by the two head elements the fix adds. Enforced here rather than left in a template because **each publishing run types the whole `<head>` as a literal inside its own throwaway builder** (`_qa_tmp/build-nNNN.py` uses the template page only for the tail after the first JSON-LD block), so a fix to 120 pages reaches tomorrow's dispatch only if the checker makes it |
| `article:published_time` and `article:modified_time` against the graph and the sitemap (`article_time_claim`) | Added 2026-11-29 (second pass). 107 pages each state their two dates a third time in `<meta property="article:*_time">`, beside the `datePublished`/`dateModified` the 10-16 check pins and the sitemap `lastmod` it pins them against. **Nothing had read either meta tag**: `article:published_time` appeared in the file only inside three date-ordering helpers, and `article:modified_time` not at all. All 107 pairs agree today. The failure this forecloses is the 10-16 one in a rendition nobody was watching: a run that updates content and the graph but not the meta tags leaves the field LinkedIn and several answer engines read stating the old day |
| `article:author` and `meta name=author` against the `BlogPosting` author (`article_author_claim`) | Added 2026-11-29 (second pass). The author's name is written three times in the head and the graph and no check compared them. 107 and 119 pages respectively, all agreeing with the author node today. Resolves an author given by `@id` through the graph rather than only reading inline `name`, because that is how the site writes it on some pages |
| `og:locale`, `<html lang>` and every `inLanguage` in the graph (`og_locale_claim`) | Added 2026-11-29 (second pass). 119 `og:locale`, 202 `<html lang>` and 545 `inLanguage` instances, all `en`, none of them ever read. A page that states two languages is a page an answer engine may file under the wrong one, so the check also fails a graph stating more than one `inLanguage` value, which no page does today |
| `og:image:width`/`height` against the PNG, and the two image alt channels against each other (`og_image_meta_dims`, `image_alt_channel_mismatch`) | Added 2026-11-29 (second pass). The 11-29 `image_object_dims` row above reads the **JSON-LD** dimensions; these are the **meta** ones, separate markup that nothing read, on 119 pages. Same argument: a card is laid out from the stated numbers before the bytes arrive. `og:image:alt` and `twitter:image:alt` are identical on all 119 pairs and are now held so, including the case where one is present and the other is not |
| `keywords`, in the two renditions that are one writer's output (`keywords_rendition_divergence`, `keywords_missing`, `keywords_empty_entry`, `keywords_duplicate_within_page`, `keywords_shared_between_pages`) | Added 2026-11-29 (second pass). Keywords exist in **three** renditions and no check had read any of them: the `<meta name="keywords">` tag on 119 pages, the `BlogPosting` `keywords` on 107, and the md twin's `- Keywords:` line on 107. The only mention in this file excluded them from the hyphen-spelling sweep, for a good reason that is not this one. The md and the JSON-LD agree **exactly on all 107**, so they are locked to each other. The meta tag **does not**: it diverges on 86 pages, and on 35 of those it is not even a superset. Which list is authoritative is an editorial question and is in the 11-29-2 report, so what is enforced here is only what holds whatever the answer: a list exists, says something, carries no empty phrase from a stray comma, repeats nothing, and is not another page's list |
"""

LESSONS = '''
### A fix to every page is reverted by the next publishing run unless the checker holds it

2026-11-29 (second pass). `_qa_tmp/build-nNNN.py`, the throwaway builder each
publishing run writes, names a `TEMPLATE` page and uses it for **the tail after
the first JSON-LD block only**. The whole `<head>` is a literal inside the
builder, retyped each run. So the shape of a head is not inherited from the
tree by anything: a change applied to all 120 rendered pages is correct on all
120 and absent from tomorrow's dispatch, and the site splits silently in a way
no count notices.

This is the general case of the 11-16 collision, where a checker patch was
reverted while the site writers' output survived. The mechanism that makes a
head-level change stick on this site is **an invariant, not an edit**: the next
run's builder fails `seo-check.py` and has to match. Any later pass changing
something in the head should install the check in the same pass, or expect to
find its own work half-applied within a day.

### A check that requires a pattern will report the pattern as the defect

2026-11-29 (second pass). The non-blocking font triple ends in a `<noscript>`
fallback, which is by construction a stylesheet link with no `media="print"` —
exactly the shape `font_css_blocking` looks for. The first version of the check
scanned the whole page and **fired on all 120 pages it had just been written to
pass**, naming the fallback that makes the pattern correct.

The 11-25 rule is to suspect the check before the plant when a plant does not
fire, and the 11-29 one is that a check firing on something correct is fixed in
what it *reads* rather than how strictly it reads it. This is the narrow case
worth naming on its own: when a check requires a construct, the construct's own
parts are inside its search space, so the search space has to be cut before the
scan and not excused afterwards. The fix removes `<noscript>` regions from the
page before looking for a blocking link, and the blocking scan is therefore
about what a reader with JavaScript gets, which is what the check means.

A second plant in the same run paid for the other half of this. A plant that
emptied the meta keywords list by deleting its first phrase left the list
reading `", scheduled price change, ..."` and **nothing fired**, because the
check dropped empty entries before counting them. The plant was badly built and
the check had a real blind spot behind it: a stray or trailing comma is a
malformed list that every count in the check would have reported as fine. 0 of
the 333 keyword lists on the site carry one today, and `keywords_empty_entry`
now holds that.
'''


def main():
    if not os.path.exists(TARGET):
        sys.exit("run me from the repository root")
    with open(TARGET, encoding="utf-8") as handle:
        before = handle.read()
    if SENTINEL in before:
        print("03-document-in-readme: already installed, nothing to do")
        return 0
    for anchor in (TABLE_ANCHOR, LESSON_ANCHOR):
        if before.count(anchor) != 1:
            sys.exit("anchor %r appears %d times, expected once"
                     % (anchor[:48], before.count(anchor)))
    after = before.replace(TABLE_ANCHOR, ROWS + TABLE_ANCHOR)
    after = after.replace(LESSON_ANCHOR, LESSONS + LESSON_ANCHOR)
    assert len(after) - len(before) == len(ROWS) + len(LESSONS)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(after)
    with open(TARGET, encoding="utf-8") as handle:
        back = handle.read()
    assert back.count(SENTINEL) >= 1
    assert back.count("### Deliberate exceptions") == 1
    assert len(back) - len(before) == len(ROWS) + len(LESSONS)
    print("03-document-in-readme: 6 rows and 2 lessons added (+%d lines)"
          % (ROWS.count("\n") + LESSONS.count("\n")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
