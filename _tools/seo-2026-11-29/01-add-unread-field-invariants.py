#!/usr/bin/env python3
"""Install three invariants for fields the site writes and nothing has read.

2026-11-29 SEO/GEO pass. Each of the three holds on the tree as it stands, so
none of them fixes anything today. They are here because the field each one
reads is a machine-readable claim the site has made on every page since it was
written, and nothing has ever compared it against the thing it describes.

  itemlist_order_claim          12 ItemList nodes declare a sort order.
  speakable_selector_unresolved 105 pages hand an answer engine a selector list.
  image_object_dims             223 width/height pairs describe a real file.

Idempotent: reports "already installed" and writes nothing on a second run.
Refuses to write a seo-check.py that does not compile.
"""
import io
import os
import py_compile
import re
import sys
import tempfile

TARGET = os.path.join("_tools", "seo-check.py")
ANCHOR = "    # --------------------------------------------------------------- report"
MARK = "itemlist_order_claim"

BLOCK = '''
    # ------------------------------ claims about a field nobody has read
    # Added 2026-11-29. Three fields the site writes on every page and no
    # check had ever opened. All three hold on the tree they were written
    # against, which is the point: a field that is never read is not thereby
    # correct, it is unverified, and the 11-25 pass found the version of that
    # where uniformity was itself the defect. These read the field against the
    # thing it describes rather than against another rendition of itself.

    def _png_size(path):
        """(width, height) from a PNG IHDR, or None for anything else."""
        try:
            with open(path, "rb") as handle:
                head = handle.read(24)
        except OSError:
            return None
        if len(head) < 24 or head[:8] != b"\\x89PNG\\r\\n\\x1a\\n":
            return None
        return (int.from_bytes(head[16:20], "big"),
                int.from_bytes(head[20:24], "big"))

    def _image_objects(node, path=""):
        """Every ImageObject anywhere under a node. They are nested on this
        site: a page's is at @graph[]/image, the publisher's at
        @graph[]/publisher/logo, and the homepage carries one per blogPost."""
        if isinstance(node, dict):
            if node.get("@type") == "ImageObject":
                yield path, node
            for key, value in node.items():
                yield from _image_objects(value, path + "/" + key)
        elif isinstance(node, list):
            for index, value in enumerate(node):
                yield from _image_objects(value, path + "[%d]" % index)

    # datePublished for every rendered page, keyed by filename, so an
    # ItemList's order claim can be held against the dates of the pages it
    # actually lists rather than against its own position integers.
    _published = {}
    for _name in rendered:
        _hit = re.search(r'"datePublished":\\s*"([^"]+)"', read(_name))
        if _hit:
            _published[_name] = _hit.group(1)

    for name in rendered:
        text = read(name)

        # -- itemListOrder against the dates of the pages it lists.
        # The two author archives and the eight topic guides declare
        # ItemListOrderDescending and are newest-first; the question index and
        # the automation round-up declare Ascending and list in-page anchors,
        # which resolve to no page and are skipped rather than guessed at. A
        # node where fewer than two items resolve is skipped: there is nothing
        # for an order to be wrong about.
        for node in nodes(docs[name]):
            if node.get("@type") != "ItemList":
                continue
            declared = str(node.get("itemListOrder") or "")
            if not declared:
                continue
            short = declared.rsplit("/", 1)[-1]
            if short not in ("ItemListOrderAscending", "ItemListOrderDescending"):
                fail("itemlist_order_claim",
                     f"{name}: itemListOrder is {declared!r}, which this check "
                     f"cannot evaluate; it reads Ascending and Descending only")
                continue
            # This holds a list of PAGES against those pages' dates. Two
            # of the twelve lists index anchors inside pages instead: the
            # question index carries 547 items at <page>.html#faq-N over 104
            # distinct pages, and the automation round-up's four items name
            # no page at all. A host page's datePublished is not the sort key
            # of a list of sections within it, so a list whose items carry
            # fragments is not this check's business. The two shapes are
            # cleanly separated today, 10 lists with 0 fragments and fully
            # distinct targets against 1 with 547 of 547, so a list that
            # mixes them is a shape this check cannot read and says so rather
            # than passing in silence.
            elements = [e for e in (node.get("itemListElement") or [])
                        if isinstance(e, dict)]
            fragmented = [e for e in elements if "#" in str(e.get("url") or "")]
            if fragmented and len(fragmented) != len(elements):
                fail("itemlist_order_claim",
                     f"{name}: {len(fragmented)} of {len(elements)} items in a "
                     f"list claiming {short} carry a fragment and the rest do "
                     f"not; this check reads a list of pages or a list of "
                     f"anchors, not one that is both")
                continue
            if fragmented:
                continue
            dates = []
            for element in elements:
                url = element.get("url") or ""
                target = url.rsplit("/", 1)[-1]
                if target in _published:
                    dates.append((target, _published[target]))
            if len(dates) < 2:
                continue
            if len({target for target, _ in dates}) != len(dates):
                fail("itemlist_order_claim",
                     f"{name}: a list claiming {short} names the same page "
                     f"more than once, so its order cannot be held against "
                     f"those pages' dates")
                continue
            values = [value for _, value in dates]
            ascending = all(values[i] <= values[i + 1] for i in range(len(values) - 1))
            descending = all(values[i] >= values[i + 1] for i in range(len(values) - 1))
            want_ascending = short == "ItemListOrderAscending"
            if want_ascending and not ascending:
                actual = "descending" if descending else "neither"
                fail("itemlist_order_claim",
                     f"{name}: the list claims {short} and its {len(values)} "
                     f"resolved items run {actual} by datePublished "
                     f"({values[0]} then {values[1]} ... {values[-1]})")
            if not want_ascending and not descending:
                actual = "ascending" if ascending else "neither"
                fail("itemlist_order_claim",
                     f"{name}: the list claims {short} and its {len(values)} "
                     f"resolved items run {actual} by datePublished "
                     f"({values[0]} then {values[1]} ... {values[-1]})")
            if not want_ascending and not descending:
                actual = "ascending" if ascending else "neither"
                fail("itemlist_order_claim",
                     f"{name}: the list claims {short} and its {len(values)} "
                     f"resolved items run {actual} by datePublished "
                     f"({values[0]} then {values[1]} ... {values[-1]})")

        # -- every speakable cssSelector names an element on its own page.
        # speakable is the field that tells a voice assistant and an answer
        # engine which parts of the page to read out. A selector that matches
        # nothing is not a degraded answer, it is no answer, and it fails
        # silently because the field has no visible rendition. 104 dispatches
        # name .article-title, .short-answer and .faq; the lead essay carries
        # no FAQ and names .article-dek in its place. short_answer_not_speakable
        # already holds the .short-answer entry; this holds the other two and
        # any later addition.
        for node in nodes(docs[name]):
            speakable = node.get("speakable")
            if not isinstance(speakable, dict):
                continue
            for selector in speakable.get("cssSelector") or []:
                if not re.fullmatch(r"\\.[A-Za-z][-\\w]*", selector or ""):
                    fail("speakable_selector_unsupported",
                         f"{name}: speakable names {selector!r}, which is not a "
                         f"single class selector; this check reads those only, "
                         f"so it must not be left to pass in silence")
                    continue
                token = selector[1:]
                if not re.search(r'class="[^"]*\\b' + re.escape(token) + r'\\b[^"]*"', text):
                    fail("speakable_selector_unresolved",
                         f"{name}: speakable names {selector} and no element on "
                         f"the page carries that class")

        # -- a declared width and height is the file's width and height.
        # og-image.png is 1200x630 and apple-touch-icon.png is 180x180, and
        # every ImageObject on the site states one of those pairs. A social
        # card is laid out from the stated numbers before the bytes arrive, so
        # a stated pair that the file contradicts is a broken card everywhere
        # the page is shared, and nothing on the page would show it.
        for where, node in _image_objects(docs[name]):
            width, height = node.get("width"), node.get("height")
            if width is None and height is None:
                continue
            url = str(node.get("url") or node.get("contentUrl") or "")
            local = url.rsplit("/", 1)[-1].split("#")[0].split("?")[0]
            if not local or not os.path.exists(local):
                continue
            size = _png_size(local)
            if size is None:
                fail("image_object_dims",
                     f"{name}: {where} states {width}x{height} for {local}, "
                     f"whose dimensions this check cannot read")
                continue
            if (width, height) != size:
                fail("image_object_dims",
                     f"{name}: {where} states {width}x{height} for {local}, "
                     f"which is {size[0]}x{size[1]}")
'''


def main():
    if not os.path.exists(TARGET):
        sys.exit("run me from the repository root; %s is not here" % TARGET)
    with io.open(TARGET, encoding="utf-8") as handle:
        source = handle.read()

    if MARK in source:
        print("01: already installed, nothing to do")
        return 0

    if source.count(ANCHOR) != 1:
        sys.exit("01: refusing to write: the report anchor appears %d times, "
                 "not once" % source.count(ANCHOR))

    updated = source.replace(ANCHOR, BLOCK.rstrip("\n") + "\n\n" + ANCHOR, 1)

    handle = tempfile.NamedTemporaryFile("w", suffix=".py", delete=False,
                                         encoding="utf-8")
    handle.write(updated)
    handle.close()
    try:
        py_compile.compile(handle.name, cfile=handle.name + "c", doraise=True)
    except py_compile.PyCompileError as exc:
        sys.exit("01: refusing to write a seo-check.py that does not "
                 "compile: %s" % exc)
    finally:
        for path in (handle.name, handle.name + "c"):
            if os.path.exists(path):
                os.unlink(path)

    with io.open(TARGET, "w", encoding="utf-8") as out:
        out.write(updated)

    # read-back: the three categories are present, the file still compiles,
    # and nothing but the inserted block moved.
    with io.open(TARGET, encoding="utf-8") as handle:
        back = handle.read()
    for key in ("itemlist_order_claim", "speakable_selector_unresolved",
                "speakable_selector_unsupported", "image_object_dims"):
        assert key in back, key
    assert len(back) - len(source) == len(BLOCK.rstrip("\n")) + 2, (
        "01: the file grew by %d bytes, expected %d"
        % (len(back) - len(source), len(BLOCK.rstrip("\n")) + 2))
    print("01: installed 3 invariants (4 failure categories), "
          "+%d bytes" % (len(back) - len(source)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
