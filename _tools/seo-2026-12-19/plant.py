"""Plant one defect on the bed, run the checker, assert the category fires,
restore, assert the restore is byte-for-byte. Never run in the tree."""
import json, os, re, subprocess, sys, hashlib

PLANTS = {
 "claim_count_wrong":   ("llms.txt", lambda s: s.replace(
        "on all 129 pages that name it", "on all 128 pages that name it", 1),
        "llms_entity_page_claim"),
 "claim_absent":        ("llms.txt", lambda s: s.replace(
        " Shopify is https://www.wikidata.org/wiki/Q7501150 on all 129 pages "
        "that name it.", "", 1),
        "llms_entity_page_claim_missing"),
 "archive_count_wrong": ("llms.txt", lambda s: s.replace(
        "Author archive with all 118", "Author archive with all 117", 1),
        "llms_author_archive_claim"),
 "archive_tree_side":   ("priya-singh.html", lambda s: s.replace(
        '"numberOfItems": 118', '"numberOfItems": 117', 1),
        "llms_author_archive_claim"),
 "archive_two_lists":   ("priya-singh.html", lambda s: s.replace(
        '"@graph": [', '"@graph": [{"@type": "ItemList", '
        '"itemListElement": []},', 1),
        "llms_author_archive_claim"),
 "archive_claim_gone":  ("llms.txt", lambda s: s.replace(
        " Author archive with all 118, newest first.", " Author archive.", 1),
        None),
}

def jsonld_parses(path):
    if not path.endswith(".html"):
        return True
    text = open(path, encoding="utf-8").read()
    blocks = re.findall(
        r'<script type="application/ld\+json">(.*?)</script>', text, re.S)
    for block in blocks:
        json.loads(block)
    return bool(blocks)

def run():
    out = subprocess.run([sys.executable, "_tools/seo-check.py"],
                         capture_output=True, text=True)
    return out.stdout

for key in sys.argv[1:]:
    path, mutate, want = PLANTS[key]
    original = open(path, encoding="utf-8").read()
    before = hashlib.sha256(original.encode()).hexdigest()
    planted = mutate(original)
    if planted == original:
        print(f"{key:22} PLANT MATCHED 0 TIMES - check the pattern AND the check")
        continue
    try:
        open(path, "w", encoding="utf-8").write(planted)
        jsonld_parses(path)
        out = run()
        fired = [c for c in
                 ("llms_entity_page_claim", "llms_entity_page_claim_missing",
                  "llms_author_archive_claim")
                 if re.search(r"(?m)^  %s \(" % c, out)]
        note = re.search(r"corpus claims: (\d+) Shopify page count and "
                         r"(\d+) author archive count", out)
        if want is None:
            ok = "OK  " if not fired else "BAD "
            print(f"{key:22} {ok} silent (fired={fired}) note={note.groups() if note else None}")
        else:
            ok = "FIRES" if want in fired else "DID NOT FIRE"
            print(f"{key:22} {ok:12} want={want} fired={fired}")
    finally:
        open(path, "w", encoding="utf-8").write(original)
        after = hashlib.sha256(
            open(path, encoding="utf-8").read().encode()).hexdigest()
        assert after == before, f"{key}: RESTORE FAILED on {path}"
