#!/usr/bin/env python3
"""
04-add-name-and-count-invariants.py - 2026-11-24 SEO/GEO pass, writer 4 of 4.

Installs the four invariants the first three writers' findings earn, so a
later run cannot reintroduce any of them by copying an older page:

  page_node_name_not_headline  a dispatch's page node names the document the
                               way the article does. 8 named it the way the
                               60-character <title> does.
  node_name_with_site_suffix   no page-node name ends in " | Dugong". One
                               ProfilePage carried its browser-tab title
                               verbatim. The 10-25 rule, one layer in.
  itemlist_without_description every ItemList says what it collects. Three of
                               twelve said nothing, and they are the two
                               author archives and the 529-question index.
  question_index_count_claim   every count the question index writes about
                               itself, in its dek and in its body prose as
                               well as its masthead, agrees with its own list.
                               The dek was 13 dispatches short and the body
                               78 questions short, for a month, in five
                               places each including the meta description.

Deliberately narrow: the last check reads the question index and no other
page. index.html's hero stat reads "148 / dispatches published" against 102
dispatches, which is the issue number and not a count of anything the site
lists, and whether the number or the label is the thing to change is an
editorial decision rather than a drift. It is in the 11-24 report instead.

Idempotent: reports "already installed" on a second run.
"""
import re
import sys

sys.dont_write_bytecode = True

TARGET = "_tools/seo-check.py"
ANCHOR = "    # --------------------------------------------------------------- report"
MARKER = "page_node_name_not_headline"

PATCH = '''    # ------------------------ a page node names its document the way it does
    # Added 2026-11-24. The 11-16 pass gave every dispatch a WebPage node and
    # set its `name` from the page's <title>, which is capped at 60 characters
    # for the search result and is written as a short keyword form. On 94 of
    # 102 the two strings are equal and nothing showed; on 8 the page node
    # named the document something the article, the visible <h1>, the
    # og:title, the Markdown rendition and the feed all disagreed with
    # ("Fix Shopify orders stuck in progress" against "How to catch the
    # Shopify orders stuck in progress that never ship"). Two nodes on one
    # page naming one document two ways is the drift of 10-25 and 11-17.
    for name in rendered:
        if name in EXCEPTIONS["page_node_exempt"]:
            continue
        page_nodes = list(nodes(docs[name]))
        page = next((n for n in page_nodes if n.get("@type") in PAGE_TYPES), None)
        if page is None:
            continue
        got = page.get("name")
        if got and got.endswith(" | Dugong"):
            fail("node_name_with_site_suffix",
                 f"{name}: the {page['@type']} name is {got!r}, which is the "
                 f"browser-tab title; the suffix belongs to the tab and not "
                 f"to the document's own name")
        article = next(
            (n for n in page_nodes if n.get("@type") in ("BlogPosting", "Article")),
            None,
        )
        if article is None or not article.get("headline") or not got:
            continue
        want = html_unescape(re.sub(r"\\s+", " ", article["headline"])).strip()
        if got != want:
            fail("page_node_name_not_headline",
                 f"{name}: page node name is {got!r}, article headline is "
                 f"{want!r}")

    # ------------------------------- every ItemList says what it collects
    # Added 2026-11-24. Nine of the twelve ItemList nodes carry a description
    # and on all nine it is the page's own description verbatim, so the
    # convention existed and three lists sat outside it: the two author
    # archives and the question index, which are the site's three largest.
    # An ItemList is what an answer engine reads to decide what a collection
    # is. Raised unchanged on six consecutive reports before this one.
    for name in rendered:
        for node in nodes(docs[name]):
            if node.get("@type") == "ItemList" and not node.get("description"):
                fail("itemlist_without_description",
                     f"{name}: ItemList {node.get('name')!r} carries "
                     f"{len(node.get('itemListElement', []))} items and no "
                     f"description")

    # ------------------- the question index's counts agree with its own list
    # Added 2026-11-24. The 10-24 pass added "every count a page writes next
    # to a list it owns agrees with that list" and read the mastheads and the
    # guide headings. It did not read a dek or a sentence of body prose, so
    # on the question index the masthead said "529 QUESTIONS . 101
    # DISPATCHES" and was right while the dek said 88 dispatches and the body
    # said 451 questions, both for a month. The dek is not only prose: it is
    # also the meta description, the og: and twitter: descriptions and the
    # description of the CollectionPage and of the ItemList, so one stale
    # number was the string a search result shows for the one page whose
    # purpose is to index every question the archive answers.
    _qi = "shopify-automation-questions.html"
    if _qi in rendered:
        _page = read(_qi)
        _dispatches = len(set(re.findall(r'href="/?([a-z0-9\\-]+)\\.html#faq-', _page)))
        _questions = 0
        for node in nodes(docs[_qi]):
            if node.get("@type") == "ItemList":
                _questions = len(node.get("itemListElement", []))
        _body = re.sub(r"<script.*?</script>", " ", _page, flags=re.S)
        _body = re.sub(r"<style.*?</style>", " ", _body, flags=re.S)
        _prose = re.sub(r"\\s+", " ", html_unescape(re.sub(r"<[^>]+>", " ", _body)))
        _targets = [("visible page", _prose)]
        for _prop in ("description", "og:description", "twitter:description"):
            _m = re.search(
                r'(?:name|property)="%s" content="([^"]*)"' % re.escape(_prop), _page
            )
            if _m:
                _targets.append((_prop, html_unescape(_m.group(1))))
        for node in nodes(docs[_qi]):
            if node.get("description"):
                _targets.append((node.get("@type", "node") + ".description",
                                 node["description"]))
        for _label, _text in _targets:
            for _claim in re.findall(r"\\b(\\d[\\d,]*)\\s+(?:Dugong field )?dispatches\\b",
                                     _text):
                if int(_claim.replace(",", "")) != _dispatches:
                    fail("question_index_count_claim",
                         f"{_qi} ({_label}): claims {_claim} dispatches, "
                         f"its own #faq-N links reach {_dispatches}")
            for _claim in re.findall(r"\\ball (\\d[\\d,]*) of them\\b", _text):
                if int(_claim.replace(",", "")) != _questions:
                    fail("question_index_count_claim",
                         f"{_qi} ({_label}): claims all {_claim} of them, "
                         f"its own ItemList holds {_questions}")

'''


def main():
    text = open(TARGET, encoding="utf-8").read()
    if MARKER in text:
        print("already installed: the four 11-24 invariants are in the file")
        return 0
    if text.count(ANCHOR) != 1:
        print(f"FAIL: expected exactly one report anchor, found "
              f"{text.count(ANCHOR)}")
        return 1
    out = text.replace(ANCHOR, PATCH + ANCHOR)
    compile(out, TARGET, "exec")  # refuse to write a file that will not parse
    open(TARGET, "w", encoding="utf-8").write(out)
    added = len(out.splitlines()) - len(text.splitlines())
    print(f"installed 4 invariants into {TARGET} (+{added} lines): "
          "page_node_name_not_headline, node_name_with_site_suffix, "
          "itemlist_without_description, question_index_count_claim")
    return 0


if __name__ == "__main__":
    sys.exit(main())
