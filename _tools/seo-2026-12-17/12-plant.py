"""Plant one defect per named branch, run the checker, assert the right
category fires, restore, assert the restore is byte-for-byte.

Runs in $HOME/plantbed only - never in the mounted tree, which is the 12-14
rule after two runs were killed mid-plant and left the plant live. Asserted
against the FAIL category header, not a bare substring, which is the 12-08
rule: every one of these key names also appears in the checker's own comments.
Each plant's XML is parsed before the checker runs, so a malformed plant
cannot fire a parse failure and be mistaken for a working check.
"""
import pathlib, re, subprocess, sys, os
import xml.etree.ElementTree as ET

bed = pathlib.Path(os.environ['HOME']) / 'plantbed'
if pathlib.Path.cwd() != bed:
    sys.exit('run me from %s' % bed)

FEED = bed / 'feed.xml'
PAGE = bed / 'how-to-stop-gift-card-fraud-on-shopify.html'
PROFILE = bed / 'priya-singh.html'

def _feed_sub(pattern, repl, count=1):
    def go():
        t = FEED.read_text(encoding='utf-8')
        new, n = re.subn(pattern, repl, t, count=count, flags=re.S)
        if n != count:
            sys.exit('plant pattern matched %d times, wanted %d' % (n, count))
        FEED.write_text(new, encoding='utf-8')
    return go

def _page_sub(path, pattern, repl):
    def go():
        t = path.read_text(encoding='utf-8')
        new, n = re.subn(pattern, repl, t, count=1, flags=re.S)
        if n != 1:
            sys.exit('plant pattern matched %d times on %s' % (n, path.name))
        path.write_text(new, encoding='utf-8')
    return go

BRANCHES = {
 'title_rewritten': (FEED, 'feed_title_not_headline', _feed_sub(
     r'<title>How to stop gift card fraud on Shopify[^<]*</title>',
     '<title>Gift card fraud</title>')),
 'title_with_suffix': (FEED, 'feed_title_site_suffix', _feed_sub(
     r'(<title>How to stop gift card fraud on Shopify[^<]*)</title>',
     r'\1 | Dugong</title>')),
 'guid_rewritten': (FEED, 'feed_guid_not_link', _feed_sub(
     r'<guid isPermaLink="true">https://blog\.dugong\.live/how-to-stop-gift-card-fraud-on-shopify\.html</guid>',
     '<guid isPermaLink="true">https://blog.dugong.live/index.html</guid>')),
 'guid_absent': (FEED, 'feed_guid_missing', _feed_sub(
     r'\s*<guid isPermaLink="true">https://blog\.dugong\.live/how-to-stop-gift-card-fraud-on-shopify\.html</guid>',
     '')),
 'creator_rewritten': (FEED, 'feed_creator_not_author', _feed_sub(
     r'(<link>https://blog\.dugong\.live/how-to-stop-gift-card-fraud-on-shopify\.html</link>.*?<dc:creator>)[^<]*',
     r'\1Someone Else')),
 'creator_absent': (FEED, 'feed_creator_missing', _feed_sub(
     r'(<link>https://blog\.dugong\.live/how-to-stop-gift-card-fraud-on-shopify\.html</link>.*?)\s*<dc:creator>[^<]*</dc:creator>',
     r'\1')),
 'category_rewritten': (FEED, 'feed_category_not_section', _feed_sub(
     r'(<link>https://blog\.dugong\.live/how-to-stop-gift-card-fraud-on-shopify\.html</link>.*?<category>)[^<]*',
     r'\1Opinion')),
 'language_wrong': (FEED, 'feed_language_claim', _feed_sub(
     r'<language>[^<]*</language>', '<language>fr-fr</language>')),
 'language_absent': (FEED, 'feed_language_missing', _feed_sub(
     r'\s*<language>[^<]*</language>', '')),
 'ogtype_wrong': (PAGE, 'og_type_wrong', _page_sub(
     PAGE, r'<meta property="og:type" content="article"\s*/?>',
     '<meta property="og:type" content="website" />')),
 'ogtype_absent': (PAGE, 'og_type_missing', _page_sub(
     PAGE, r'\s*<meta property="og:type" content="article"\s*/?>', '')),
 'ogtype_profile_wrong': (PROFILE, 'og_type_wrong', _page_sub(
     PROFILE, r'<meta property="og:type" content="profile"\s*/?>',
     '<meta property="og:type" content="article" />')),
 'twitter_title_drift': (PAGE, 'twitter_title_not_og', _page_sub(
     PAGE, r'(<meta name="twitter:title" content=")[^"]*',
     r'\1Something the page does not call itself')),
}

def run_checker():
    p = subprocess.run([sys.executable, '_tools/seo-check.py'],
                       capture_output=True, text=True, cwd=bed)
    return p.stdout + p.stderr

for branch in sys.argv[1:]:
    if branch not in BRANCHES:
        sys.exit('unknown branch %r' % branch)
    path, key, plant = BRANCHES[branch]
    original = path.read_bytes()
    try:
        plant()
        if path.suffix == '.xml':
            try:
                ET.parse(path)
            except Exception as exc:
                sys.exit('plant %s produced unparseable XML: %s' % (branch, exc))
        out = run_checker()
        header = re.search(r'^  %s \((\d+)\):' % re.escape(key), out, re.M)
        verdict = 'FIRES' if header else 'DID NOT FIRE'
        n = header.group(1) if header else '-'
        print('%-22s %-12s %s (%s)' % (branch, verdict, key, n))
        if not header:
            print('    categories that did fire:',
                  ', '.join(sorted(set(re.findall(r'^  (\w+) \(\d+\):', out, re.M)))) or 'none')
    finally:
        path.write_bytes(original)
        if path.read_bytes() != original:
            sys.exit('RESTORE FAILED on %s' % path)
