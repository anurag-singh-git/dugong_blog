"""Install the two 2026-12-19 invariants into _tools/seo-check.py.

Idempotent: refuses to write if the anchor is already followed by the block.
"""
import sys

PATH = "_tools/seo-check.py"
ANCHOR = "    # ------------------------------------- citation address and publisher\n"

BLOCK = '''    # ---- added 2026-12-19: the two counts in llms.txt that nothing read.
    #
    # The 12-17 pass inventoried every channel this site publishes against
    # this file's own source and left three for the next run: robots.txt's
    # directives, the md twins' metadata keys and llms.txt's own line labels.
    # The labels are these. Two of the three turned out to be clean: every
    # one of the md twins' thirteen keys is read somewhere above (`Keywords`
    # reads as unnamed only because this file spells it lowercase, which is
    # the substring over-reporting the README warns about), and `Topics:`,
    # `Full text:` and `Per-article Markdown:` carry no claim the tree can
    # contradict. What the sweep found is two counts that the corpus has
    # outgrown, in the file a model reads first, and that nothing reads.
    #
    # `Author archive with all 107, newest first.` against a priya-singh.html
    # that states 118 in seven visible places and in its own
    # ItemList.numberOfItems. Her archive gains a card every publishing day
    # and the `## Authors` block was written once, which is the drift shape
    # this file has recorded for READ NEXT (10-21), the tag cloud (10-25),
    # the hero masthead (10-31) and 404.html's list (11-02): written at
    # publication, never revisited.
    #
    # `Shopify is <Q7501150> on all 104 pages that name it.` against 129 that
    # do. That sentence sits one line above the `Source citations:` paragraph
    # the 12-05 pass templated for exactly this reason, and whose own
    # `Shopify's Flow manual ... on all 50 pages that cite it` is current
    # today because of it. The disease was diagnosed and cured in one
    # paragraph and left standing in the one above it.
    #
    # Exact, because both are counts and the tree knows them, which is the
    # 12-17 rule for the three claims in this same file. A count is read
    # where it appears and is not required of every author:
    # aanya-rao.html's archive holds one dispatch and her entry names no
    # number, which is an absence rather than a contradiction, the 11-17
    # precedent. The coverage note is what stops a later writer deleting a
    # number to pass, which is the 12-05 counting rule.
    _llms_claims = [0, 0]
    if os.path.exists("llms.txt"):
        _llms_text = read("llms.txt")

        _entity_pages = 0
        for _name in rendered:
            _hit = False
            for _node in nodes(docs[_name]):
                if not isinstance(_node, dict):
                    continue
                for _prop in ("about", "mentions", "knowsAbout"):
                    _value = _node.get(_prop)
                    for _entry in (
                        _value if isinstance(_value, list) else [_value]
                    ):
                        if (isinstance(_entry, dict)
                                and _entry.get("@id") == SHOPIFY_WIKIDATA):
                            _hit = True
            if _hit:
                _entity_pages += 1
        _claim = re.search(
            r"Shopify is %s on all (\\d+) pages that name it"
            % re.escape(SHOPIFY_WIKIDATA),
            _llms_text,
        )
        if _claim is None:
            fail(
                "llms_entity_page_claim_missing",
                "llms.txt: the 'Entity identifiers:' paragraph states no page "
                f"count for Shopify; {_entity_pages} of the {len(rendered)} "
                "rendered pages name it in an entity list",
            )
        else:
            _llms_claims[0] += 1
            if int(_claim.group(1)) != _entity_pages:
                fail(
                    "llms_entity_page_claim",
                    f"llms.txt says Shopify is named on {_claim.group(1)} "
                    f"pages; {_entity_pages} of the {len(rendered)} rendered "
                    "pages name it in an about, mentions or knowsAbout list",
                )

        for _name in rendered:
            _profile = [
                _node for _node in nodes(docs[_name])
                if isinstance(_node, dict)
                and _node.get("@type") == "ProfilePage"
                and _node.get("url") == expected_url(_name)
            ]
            if not _profile:
                continue
            _lists = [
                _node for _node in nodes(docs[_name])
                if isinstance(_node, dict) and _node.get("@type") == "ItemList"
            ]
            _claim = re.search(
                r"\\[[^\\]]+\\]\\(%s\\):[^\\n]*?Author archive with all (\\d+)"
                % re.escape(expected_url(_name)),
                _llms_text,
            )
            if _claim is None:
                continue
            if len(_lists) != 1:
                fail(
                    "llms_author_archive_claim",
                    f"{_name}: a ProfilePage whose llms.txt entry claims a "
                    f"count and which carries {len(_lists)} ItemList nodes, "
                    "so which list the count describes cannot be read",
                )
                continue
            _items = _lists[0].get("itemListElement") or []
            _held = _lists[0].get("numberOfItems", len(_items))
            _llms_claims[1] += 1
            if int(_claim.group(1)) != _held:
                fail(
                    "llms_author_archive_claim",
                    f"llms.txt says {_name} is an archive of all "
                    f"{_claim.group(1)} dispatches; its own ItemList holds "
                    f"{_held}",
                )
        notes.append(
            "llms.txt corpus claims: %d Shopify page count and %d author "
            "archive count read against the tree" % tuple(_llms_claims)
        )

'''

text = open(PATH, encoding="utf-8").read()
if "llms_entity_page_claim" in text:
    print("already installed: 0 written")
    sys.exit(0)
if text.count(ANCHOR) != 1:
    sys.exit("REFUSED: anchor appears %d times" % text.count(ANCHOR))
open(PATH, "w", encoding="utf-8").write(text.replace(ANCHOR, BLOCK + ANCHOR, 1))
print("seo-check.py written: 3 invariants and 1 coverage note")
