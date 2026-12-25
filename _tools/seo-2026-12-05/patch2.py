import re, sys
P = "_tools/seo-check.py"
src = open(P, encoding="utf-8").read()
edits = []
def sub(old, new, label):
    global src
    n = src.count(old)
    if n != 1:
        print(f"REFUSED {label}: occurs {n} times, not once"); sys.exit(1)
    src = src.replace(old, new); edits.append(label)

ESSAY = "the-death-of-the-drag-and-drop-builder.html"

# ---- exemption keys ------------------------------------------------------
sub('''    "page_node_exempt": {"index.html", "404.html"},''',
    '''    "page_node_exempt": {"index.html", "404.html"},
    # 2026-12-05. The lead essay, dispatch Nº 47, is the one dispatch that is
    # not a how-to: it carries no FAQ, cites no documentation and belongs to
    # none of the eight topic guides, all three on purpose. Each of those
    # three facts used to make a check skip it in silence, which is the same
    # shape as the glyph hole this pass opened with: the page that falls out
    # of a check looks exactly like a page the check approved. The skips are
    # named here instead, so the first *other* page to fall out is heard.
    "citation_exempt": {%(essay)r},
    "guide_membership_exempt": {%(essay)r},
    "faq_exempt": {%(essay)r},''' % {"essay": ESSAY},
    "three exemption keys")

# ---- 1. citation ---------------------------------------------------------
sub('''            listed = node.get("citation")
            if listed is None:
                continue''',
    '''            listed = node.get("citation")
            if listed is None:
                # Named exemption rather than a silent skip, 2026-12-05.
                if name not in EXCEPTIONS["citation_exempt"]:
                    fail("dispatch_without_citation",
                         f"{name}: the BlogPosting cites nothing, so none of "
                         f"the citation checks below read this page")
                continue''',
    "citation skip -> named exemption")

# ---- 2. guide membership -------------------------------------------------
sub('''        _cols = [_p for _p in _part if isinstance(_p, dict)
                 and _p.get("@type") == "CollectionPage"]
        if not _cols:
            continue''',
    '''        _cols = [_p for _p in _part if isinstance(_p, dict)
                 and _p.get("@type") == "CollectionPage"]
        if not _cols:
            # Named exemption rather than a silent skip, 2026-12-05.
            if _name not in EXCEPTIONS["guide_membership_exempt"]:
                fail("dispatch_without_guide",
                     f"{_name}: isPartOf names no CollectionPage, so this "
                     f"dispatch declares membership of no topic guide and the "
                     f"breadcrumb-against-guide check does not read it")
            continue''',
    "guide membership skip -> named exemption")

# ---- 3. faq ---------------------------------------------------------------
sub('''        if not on_page:
            continue
        for block in re.findall(
                r'<script[^>]*application/ld\\+json[^>]*>(.*?)</script>', text, re.S):''',
    '''        if not on_page:
            # Named exemption rather than a silent skip, 2026-12-05. A page
            # with FAQPage JSON-LD and no visible questions is the defect this
            # check exists for, so the exemption only excuses having neither.
            if name not in EXCEPTIONS["faq_exempt"]:
                fail("faq_not_on_page",
                     f"{name}: no visible .faq-item this check can read, so "
                     f"its FAQ JSON-LD is compared against nothing")
            continue
        for block in re.findall(
                r'<script[^>]*application/ld\\+json[^>]*>(.*?)</script>', text, re.S):''',
    "faq skip -> named exemption")

open(P, "w", encoding="utf-8").write(src)
print("applied:", len(edits))
for e in edits: print("  -", e)
