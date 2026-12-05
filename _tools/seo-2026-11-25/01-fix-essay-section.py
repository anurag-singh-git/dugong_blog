#!/usr/bin/env python3
"""
The lead essay declared articleSection "Research". Every card that links to it
says "essay".

On 2026-11-25 the section field was read for the first time since it was
written. All 104 dispatches declared "Research", which is correct and
deliberate: "research" is the site's content-type pill and 6,437 cards carry it.
The one dispatch where it is not correct is the one piece the site calls an
essay everywhere else. `the-death-of-the-drag-and-drop-builder.html` is linked
from two cards, on index.html and aanya-rao.html, and both render
`class="tag tag-essay">essay<`; the homepage tag filter lists "essays" as one of
its five kinds; the page's own `<h1>`, its dek and llms.txt all call it the lead
essay. Its section field said Research in four renditions at once: the
`<meta property="article:section">`, the BlogPosting `articleSection`, the
`<category>` of its feed item and the `- Section:` line of its Markdown twin.

articleSection and article:section are what a search engine and an answer
engine read to place a document in a publication's taxonomy, so the site's only
non-research piece was filed as research in every machine-readable rendition it
has, while every human-readable one called it an essay.

The replacement is not chosen. It is read off the cards that point at the page,
and it is refused unless those cards agree with each other.
"""
import glob
import re
import sys

ESSAY = "the-death-of-the-drag-and-drop-builder.html"
MD = "md/the-death-of-the-drag-and-drop-builder.md"
FEED = "feed.xml"


def die(msg):
    print(f"01-fix-essay-section: REFUSED - {msg}")
    sys.exit(1)


def read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def write(path, text):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def card_label(target):
    """The content-type pill every card that links to `target` renders."""
    seen = {}
    for name in sorted(glob.glob("*.html")):
        page = read(name)
        pattern = r'<a[^>]+href="%s"[^>]*>(.{0,2600}?)</a>' % re.escape(target)
        for match in re.finditer(pattern, page, re.S):
            pill = re.search(r'class="tag tag-([a-z]+)">([^<]+)<', match.group(1))
            if pill:
                seen.setdefault((pill.group(1), pill.group(2).strip()), []).append(name)
    if not seen:
        die(f"no card anywhere links to {target} with a content-type pill")
    if len(seen) > 1:
        die(f"cards disagree about what {target} is: {sorted(seen)}")
    (css_class, label), where = next(iter(seen.items()))
    if css_class != "tag-%s" % label and css_class != label:
        # the pill's class and its text must name the same kind
        if css_class != label:
            die(f"pill class tag-{css_class} does not match its label {label!r}")
    return label, where


def essay_feed_item(feed_text):
    items = re.findall(r"<item>.*?</item>", feed_text, re.S)
    hits = [i for i in items if ESSAY in i]
    if len(items) != 104:
        die(f"feed holds {len(items)} items, expected 104")
    if len(hits) != 1:
        die(f"{len(hits)} feed items name the essay, expected exactly 1")
    return hits[0]


def main():
    label, where = card_label(ESSAY)
    canonical = label[:1].upper() + label[1:]
    print(f"01-fix-essay-section: cards call it {label!r} (on {', '.join(sorted(set(where)))})")
    print(f"01-fix-essay-section: structured renditions should read {canonical!r}")

    page = read(ESSAY)
    md_text = read(MD)
    feed_text = read(FEED)
    item = essay_feed_item(feed_text)

    meta_now = re.search(r'property="article:section" content="([^"]*)"', page)
    ld_now = re.search(r'"articleSection":\s*"([^"]*)"', page)
    md_now = re.search(r"^- Section: (.+)$", md_text, re.M)
    cat_now = re.search(r"<category>([^<]*)</category>", item)
    for what, found in (("meta article:section", meta_now), ("articleSection", ld_now),
                        ("md Section line", md_now), ("feed category", cat_now)):
        if not found:
            die(f"cannot find the {what} rendition")

    current = {
        "meta article:section": meta_now.group(1),
        "articleSection": ld_now.group(1),
        "md Section line": md_now.group(1).strip(),
        "feed category": cat_now.group(1),
    }
    for what, value in current.items():
        print(f"  {what:24s} = {value!r}")

    if all(value == canonical for value in current.values()):
        print("01-fix-essay-section: nothing to do, all four renditions already agree")
        return 0

    stale = sorted({value for value in current.values() if value != canonical})
    if len(stale) != 1:
        die(f"the four renditions disagree among themselves ({stale}); not a single substitution")
    stale = stale[0]

    # the whole-site count of the stale value, so the read-back can prove that
    # exactly one dispatch moved and 103 did not
    before_research = sum(
        read(n).count('"articleSection": "%s"' % stale) for n in sorted(glob.glob("*.html"))
    )
    before_feed_cats = feed_text.count("<category>%s</category>" % stale)
    before_link = re.search(r"<link>(.*?)</link>", item).group(1)
    before_guid = re.search(r"<guid[^>]*>(.*?)</guid>", item)
    before_guid = before_guid.group(1) if before_guid else None

    new_page = page.replace(
        'property="article:section" content="%s"' % stale,
        'property="article:section" content="%s"' % canonical,
    ).replace(
        '"articleSection": "%s"' % stale, '"articleSection": "%s"' % canonical
    )
    if new_page.count('"%s"' % canonical) - page.count('"%s"' % canonical) != 2:
        die("expected exactly two substitutions in the essay page")

    new_md = re.sub(r"^- Section: .+$", "- Section: %s" % canonical, md_text, count=1, flags=re.M)
    new_item = item.replace(
        "<category>%s</category>" % stale, "<category>%s</category>" % canonical, 1
    )
    new_feed = feed_text.replace(item, new_item, 1)

    write(ESSAY, new_page)
    write(MD, new_md)
    write(FEED, new_feed)

    # ---------------------------------------------------------- read back
    page = read(ESSAY)
    md_text = read(MD)
    feed_text = read(FEED)
    item = essay_feed_item(feed_text)
    after = {
        "meta article:section": re.search(r'property="article:section" content="([^"]*)"', page).group(1),
        "articleSection": re.search(r'"articleSection":\s*"([^"]*)"', page).group(1),
        "md Section line": re.search(r"^- Section: (.+)$", md_text, re.M).group(1).strip(),
        "feed category": re.search(r"<category>([^<]*)</category>", item).group(1),
    }
    for what, value in after.items():
        if value != canonical:
            die(f"read-back: {what} is {value!r}, expected {canonical!r}")

    after_research = sum(
        read(n).count('"articleSection": "%s"' % stale) for n in sorted(glob.glob("*.html"))
    )
    if after_research != before_research - 1:
        die(f"read-back: {stale!r} articleSection count went {before_research} -> "
            f"{after_research}, expected exactly one page to move")
    if feed_text.count("<category>%s</category>" % stale) != before_feed_cats - 1:
        die("read-back: more than one feed category moved")
    if re.search(r"<link>(.*?)</link>", item).group(1) != before_link:
        die("read-back: the essay's feed <link> moved")
    guid_now = re.search(r"<guid[^>]*>(.*?)</guid>", item)
    if (guid_now.group(1) if guid_now else None) != before_guid:
        die("read-back: the essay's feed <guid> moved")

    print(f"01-fix-essay-section: {stale!r} -> {canonical!r} in 4 renditions "
          f"(meta, JSON-LD, feed category, md)")
    print(f"01-fix-essay-section: {after_research} dispatches still read {stale!r}, unchanged")
    return 0


if __name__ == "__main__":
    sys.exit(main())
