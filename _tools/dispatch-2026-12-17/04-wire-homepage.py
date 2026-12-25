# -*- coding: utf-8 -*-
"""Homepage wiring, plus the dateModified on every page this run touched.

The hero masthead, the featured card, the article grid and the tag cloud are
each written at publication and never revisited, which is the drift the README
records for all four. They are written here together so one run cannot advance
three of them and leave the fourth.
"""
import importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
spec = importlib.util.spec_from_file_location("wire", os.path.join(HERE, "03-wire-site.py"))
# 03 is a script, not a module; re-read the shared constants from 01 instead
spec = importlib.util.spec_from_file_location("pagebuild", os.path.join(HERE, "01-build-page.py"))
pb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pb)
C, BASE, URL, PAGE = pb.C, pb.BASE, pb.URL, pb.PAGE
PREV = "how-to-get-landed-cost-into-shopify-cost-per-item.html"
os.chdir(ROOT)

s = open("index.html", encoding="utf-8").read()

# ---- JSON-LD: Blog.dateModified and a blogPost entry at the head ---------
ld = re.search(r'(<script type="application/ld\+json">\n)(.*?)(\n</script>)', s, re.S)
doc = json.loads(ld.group(2))
for node in doc["@graph"]:
    if node.get("@id") == BASE + "#blog":
        node["dateModified"] = C.DATE
        posts = node["blogPost"]
        if not any(p.get("url") == URL for p in posts):
            posts.insert(0, {
                "@type": "BlogPosting", "@id": URL + "#article", "headline": C.NAME,
                "url": URL, "mainEntityOfPage": URL, "description": C.META_DESC,
                "datePublished": C.DATE, "dateModified": C.DATE,
                "author": {"@id": BASE + "#priya-singh"},
                "publisher": {"@id": BASE + "#organization"},
                "image": BASE + "og-image.png", "inLanguage": "en",
                "wordCount": pb.WORDS})
    if node.get("@type") == "WebPage" and node.get("@id") == BASE + "#webpage":
        node["dateModified"] = C.DATE
s = s[:ld.start()] + ld.group(1) + json.dumps(doc, indent=2, ensure_ascii=False) \
    + ld.group(3) + s[ld.end():]


def sub(old, new, n=1):
    global s
    if old not in s:
        raise SystemExit("index.html: anchor not found: %r" % old[:100])
    s = s.replace(old, new, n)


# ---- ticker, hero masthead ------------------------------------------------
def resub(pattern, repl, expect=1):
    global s
    s, n = re.subn(pattern, repl, s)
    if n != expect:
        raise SystemExit("index.html: %r matched %d times, expected %d"
                         % (pattern, n, expect))


# the ticker and hero are written with a literal glyph on some lines and an
# entity on others, so each is matched by pattern rather than compared byte
# for byte
resub(r"\d+ NEW DISPATCH(?:ES)? THIS MONTH", "10 NEW DISPATCHES THIS MONTH", 2)
resub(r'(<span class="hero-issue">ISSUE N(?:&ordm;|º) )\d+(</span>)',
      r"\g<1>%d\g<2>" % C.ISSUE)
resub(r'(<span class="hero-date">)[A-Z]{3} \d+ (&middot;|·) 2026(</span>)',
      r"\g<1>DEC 17 \g<2> 2026\g<3>")
resub(r'(<span class="stat-num">)162(</span>)', r"\g<1>%d\g<2>" % C.ISSUE)

# ---- counts the homepage claims about lists it links ----------------------
sub("lists all 613 questions", "lists all 619 questions")
sub("all 115 dispatches by Priya Singh", "all 116 dispatches by Priya Singh")

# ---- featured card: point it at the new dispatch -------------------------
feat_start = s.index('<a href="%s" class="featured-card">' % PREV)
feat_end = s.index("</a>\n</section>", feat_start) + len("</a>\n")
featured = ('<a href="%s" class="featured-card">\n'
            '    <div class="featured-visual">\n'
            '      <div class="playbook-mock">\n'
            '        <div class="pb-header">\n'
            '          <span class="pb-dot"></span>\n'
            '          <span class="pb-dot"></span>\n'
            '          <span class="pb-dot"></span>\n'
            '          <span class="pb-file">shipping-claims.playbook</span>\n'
            '          <span class="pb-status">&#9654; live</span>\n'
            '        </div>\n'
            '        <div class="pb-node">\n'
            '          <span class="pb-icon">&#9889;</span>\n'
            '          <div class="pb-node-body">\n'
            '            <div class="pb-node-title">Trigger &middot; a parcel whose tracking has gone quiet</div>\n'
            '            <div class="pb-node-sub">last scan older than this lane normally takes, no ticket needed</div>\n'
            '          </div>\n'
            '          <span class="pb-tag">ai-detected</span>\n'
            '        </div>\n'
            '        <div class="pb-line"></div>\n'
            '        <div class="pb-node">\n'
            '          <span class="pb-icon">&#129504;</span>\n'
            '          <div class="pb-node-body">\n'
            '            <div class="pb-node-title">Route the claim to the desk that takes it, and pack the evidence</div>\n'
            '            <div class="pb-node-sub">carrier, Shopify Support or Shipsurance, each wants different proof</div>\n'
            '          </div>\n'
            '          <span class="pb-tag">ai-generated</span>\n'
            '        </div>\n'
            '        <div class="pb-line"></div>\n'
            '        <div class="pb-branch">\n'
            '          <div class="pb-branch-arm">IF the window closes this week &rarr; &#9888; file it today</div>\n'
            '          <div class="pb-branch-arm">ELSE &rarr; &#10003; queue it in deadline order and keep watching</div>\n'
            '        </div>\n'
            '        <div class="pb-line"></div>\n'
            '        <div class="pb-node muted">\n'
            '          <span class="pb-icon">&#128202;</span>\n'
            '          <div class="pb-node-body">\n'
            '            <div class="pb-node-title">Reconcile the billing credit against the claim you filed</div>\n'
            '            <div class="pb-node-sub">the payout lands in billing, not in the bank, weeks later</div>\n'
            '          </div>\n'
            '          <span class="pb-tag">ai-injected</span>\n'
            '        </div>\n'
            '      </div>\n'
            '    </div>\n\n'
            '    <div class="featured-body">\n'
            '      <div class="post-meta">\n'
            '        <span class="tag tag-research">research</span>\n'
            '        <span class="post-read">%d&nbsp;min&nbsp;read</span>\n'
            '      </div>\n'
            '      <h2 class="featured-title">\n        %s\n      </h2>\n'
            '      <p class="featured-dek">\n        %s\n      </p>\n'
            '      <div class="post-byline">\n'
            '        <span class="byline-avatar" style="background: var(--gold);">PS</span>\n'
            '        <span class="byline-name">Priya Singh</span>\n'
            '        <span class="byline-divider" aria-hidden="true">&middot;</span>\n'
            '        <span class="byline-role">Commerce Research</span>\n'
            '      </div>\n'
            '      <span class="featured-arrow">read the dispatch &rarr;</span>\n'
            '    </div>\n'
            '  </a>\n' % (PAGE, C.MINUTES, C.NAME, C.META_DESC))
s = s[:feat_start] + featured + s[feat_end:]

# ---- article grid: new card-tall, previous one demoted to a plain card ----
tall = ('        <a class="card card-tall" href="%s" style="text-decoration:none;">\n'
        '      <div class="card-art card-art-2">\n'
        '        <span class="art-glyph">&#128230;</span>\n'
        '        <span class="art-coord">3 CLAIM DESKS &middot; 4 CLOCKS &middot; 0 REMINDERS</span>\n'
        '      </div>\n'
        '      <div class="card-body">\n'
        '        <div class="post-meta">\n'
        '          <span class="tag tag-research">research</span>\n'
        '          <span class="post-read">%d&nbsp;min</span>\n'
        '        </div>\n'
        '        <h3 class="card-title">%s</h3>\n'
        '        <p class="card-dek">\n          %s\n        </p>\n'
        '        <div class="card-foot">\n'
        '          <time class="card-date" datetime="%s">%s</time>\n'
        '          <span class="card-author">P. Singh</span>\n'
        '        </div>\n      </div>\n    </a>\n\n'
        % (PAGE, C.MINUTES, C.H1_HTML, C.META_DESC, C.DATE, C.DATE_CARD))

old_tall_start = s.index('        <a class="card card-tall" href="%s"' % PREV)
old_tall_end = s.index("</a>\n", s.index('class="card-foot"', old_tall_start)) + len("</a>\n")
old_tall = s[old_tall_start:old_tall_end]
demoted = old_tall.replace('class="card card-tall"', 'class="card"')
demoted = re.sub(r'\n      <div class="card-art card-art-1">.*?\n      </div>', "", demoted, flags=re.S)
s = s[:old_tall_start] + tall + demoted + s[old_tall_end:]

# ---- tag cloud -----------------------------------------------------------
sub('    <a href="%s" class="topic" style="--topic-size:2.3rem;">landed cost</a>' % PREV,
    '    <a href="%s" class="topic" style="--topic-size:2.3rem;">shipping claims</a>\n'
    '    <a href="%s" class="topic" style="--topic-size:1.3rem;">lost parcels</a>\n'
    '    <a href="%s" class="topic" style="--topic-size:2.1rem;">landed cost</a>'
    % (PAGE, PAGE, PREV))

open("index.html", "w", encoding="utf-8").write(s)
print("  index.html")

# ---- dateModified on the other pages this run touched --------------------
for path, old in (("priya-singh.html", "2026-12-16"),
                  ("shopify-automation-questions.html", "2026-12-16"),
                  (C.GUIDE_SLUG + ".html", "2026-12-15")):
    t = open(path, encoding="utf-8").read()
    t = t.replace('"dateModified": "%s"' % old, '"dateModified": "%s"' % C.DATE)
    t = t.replace('<meta property="article:modified_time" content="%s" />' % old,
                  '<meta property="article:modified_time" content="%s" />' % C.DATE)
    open(path, "w", encoding="utf-8").write(t)
    print("  %s" % path)

# ---- the question index's own counts ------------------------------------
t = open("shopify-automation-questions.html", encoding="utf-8").read()
t = t.replace("115 DISPATCHES", "116 DISPATCHES")
t = t.replace("all 613 of them", "all 619 of them")
t = t.replace("613 QUESTIONS", "619 QUESTIONS")
open("shopify-automation-questions.html", "w", encoding="utf-8").write(t)
print("  shopify-automation-questions.html counts")
