# -*- coding: utf-8 -*-
"""Build the dispatch page and its md rendition from content.py.

Clones the structural chrome (head links, <style> blocks, nav, footer, reveal
script) from the previous dispatch verbatim, so the new page cannot drift from
the house stylesheet, and writes everything content-bearing from content.py so
the page, the JSON-LD and the md rendition are generated from one source.
"""
import importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import content as C

spec = importlib.util.spec_from_file_location(
    "seocheck", os.path.join(ROOT, "_tools", "seo-check.py"))
seocheck = importlib.util.module_from_spec(spec)
sys.argv = ["seo-check", "--import-only"]
try:
    spec.loader.exec_module(seocheck)
except SystemExit:
    pass
heading_slug = seocheck.heading_slug

TEMPLATE = os.path.join(ROOT, "how-to-catch-shopify-checkouts-with-no-shipping-rates-available.html")
BASE = "https://blog.dugong.live/"
PAGE = C.SLUG + ".html"
URL = BASE + PAGE

tpl = open(TEMPLATE, encoding="utf-8").read()

# ---- chrome lifted verbatim from the previous dispatch -------------------
head_links = tpl[tpl.index("</script>\n<link rel=\"preconnect\"") + len("</script>\n"):
                 tpl.index("</head><body>")]
nav = tpl[tpl.index("<header class=\"nav\">"):tpl.index("</header>") + len("</header>")]
footer = tpl[tpl.index("<footer class=\"foot\">"):tpl.index("</body>")]
skip = tpl[tpl.index("<a class=\"skip-link\""):tpl.index("<div class=\"ticker\"")]


# ---- helpers -------------------------------------------------------------
def md_inline(html):
    """HTML prose -> markdown prose."""
    out = re.sub(r'<a href="([^"]+)"[^>]*>(.*?)</a>',
                 lambda m: "[%s](%s)" % (re.sub(r"\s+", " ", m.group(2)).strip(),
                                         m.group(1) if m.group(1).startswith("http")
                                         else BASE + m.group(1)),
                 html, flags=re.S)
    out = re.sub(r"<code>(.*?)</code>", r"`\1`", out, flags=re.S)
    out = re.sub(r"<strong>(.*?)</strong>", r"**\1**", out, flags=re.S)
    out = re.sub(r"<em>(.*?)</em>", r"*\1*", out, flags=re.S)
    out = re.sub(r"<[^>]+>", "", out)
    return re.sub(r"\s+", " ", out).strip()


def plain(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html)).strip()


def wrap(text, indent="      ", width=76):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(indent) + len(cur) + 1 + len(w) > width:
            lines.append(indent + cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(indent + cur)
    return "\n".join(lines)


# ---- assemble the ordered section list ----------------------------------
sections = []          # (heading, slug, blocks) in page order
sections.append(("The short answer", heading_slug("The short answer"),
                 [("p", p) for p in C.SHORT_ANSWER]))
for s in C.SECTIONS:
    sections.append((s["h"], heading_slug(s["h"]), s["blocks"]))

playbook_blocks = [("p", "Seven steps. The first three catch the pair while the card still "
                         "has money on it, the next two decide and act inside the window, "
                         "and the last two keep you defensible and keep real customers out "
                         "of it.")]
pre_lines = ['<span class="c"># trigger</span>',
             '<span class="k">On</span> ' + C.PLAYBOOK_TRIGGER[0].replace("On ", ""),
             C.PLAYBOOK_TRIGGER[1], "", '<span class="c"># steps</span>']
for i, (verb, name, lines, _body) in enumerate(C.PLAYBOOK_STEPS, 1):
    first = lines[0]
    assert first.startswith(verb), (verb, first)
    pre_lines.append('%d. <span class="k">%s</span>%s' % (i, verb, first[len(verb):]))
    for extra in lines[1:]:
        pre_lines.append("   " + extra)
playbook_blocks.append(("pre", "\n".join(pre_lines)))
for _verb, name, _lines, body in C.PLAYBOOK_STEPS:
    playbook_blocks.append(("p", "<strong>%s.</strong> %s" % (name, body)))
PLAYBOOK_H = "The playbook worth building this week"
sections.append((PLAYBOOK_H, heading_slug(PLAYBOOK_H), playbook_blocks))

sections.append((C.AI_SECTION["h"], heading_slug(C.AI_SECTION["h"]), C.AI_SECTION["blocks"]))

closing_blocks = list(C.CLOSING["blocks"])
rc = C.READING_CALLOUT
parts = [rc["lead"]]
for href, text, tail in rc["links"]:
    parts.append('<a href="%s">%s</a> %s' % (href, text, tail))
closing_blocks.append(("callout", " ".join(parts)))
closing_blocks.append(("p", "If you have a version of this story, the card issued at two "
                            "in the morning and emptied before breakfast, the three recipient "
                            "addresses you learned by heart, the month you switched gift cards "
                            "off and counted what it cost, the inbox is open: "
                            "<code>field-notes@dugong.live</code>. We are collecting case "
                            "studies for the next issue."))
sections.append((C.CLOSING["h"], heading_slug(C.CLOSING["h"]), closing_blocks))

# ---- word count over visible article prose ------------------------------
words = 0
for text in C.OPENERS:
    words += len(plain(text).split())
for _h, _s, blocks in sections:
    for kind, body in blocks:
        if kind == "pre":
            continue
        words += len(plain(body).split())
for _h, _s, _b in sections:
    pass
words += len(plain(C.DEK).split())
WORDS = words
RATE = WORDS / C.MINUTES
assert 150 <= RATE <= 320, "words per minute out of band: %.0f" % RATE

# ---- JSON-LD -------------------------------------------------------------
def ent_nodes():
    return [{"@type": "Thing", "@id": "https://www.wikidata.org/wiki/" + qid, "name": name,
             "sameAs": [wiki, "https://www.wikidata.org/wiki/" + qid]}
            for name, qid, wiki in C.ENTITIES]


def ent_refs():
    return [{"@id": "https://www.wikidata.org/wiki/" + qid} for _n, qid, _w in C.ENTITIES]


SHOPIFY_PUB = {"@type": "Organization", "@id": "https://www.wikidata.org/wiki/Q7501150",
               "name": "Shopify",
               "sameAs": ["https://en.wikipedia.org/wiki/Shopify",
                          "https://www.wikidata.org/wiki/Q7501150"]}

AUTHOR = {"@type": "Person", "@id": BASE + "#priya-singh", "name": "Priya Singh",
          "url": BASE + "priya-singh.html", "jobTitle": "Commerce Research, Dugong",
          "worksFor": {"@id": BASE + "#organization"}}

PUBLISHER = {"@type": "Organization", "@id": BASE + "#organization", "name": "Dugong",
             "url": "https://dugong.live",
             "logo": {"@type": "ImageObject", "url": BASE + "apple-touch-icon.png",
                      "width": 180, "height": 180, "caption": "Dugong"}}

HOWTO_DESC = ("The AI playbook for gift card fraud on Shopify, where the purchase is "
              "scored and the redemption is documented to be excluded from a fraud "
              "recommendation: holding the code rather than the whole order on a flagged "
              "gift card purchase so the rest of the store keeps fulfilling, watching "
              "the hours between issue and first redemption in the card's own "
              "transactions, linking the purchase to the redemption through the only "
              "object that knows both, scoring the redemption order Shopify refuses to "
              "score using your own shipping history, deactivating once with a human on "
              "the approval because deactivation cannot be undone, keeping the evidence "
              "the chargeback will ask for weeks later, and tuning the rule weekly "
              "against the real buyers it held.")

graph = [
 {"@type": "WebPage", "@id": URL + "#webpage", "url": URL, "name": C.NAME, "inLanguage": "en",
  "isPartOf": {"@type": "WebSite", "@id": BASE + "#website", "name": "Dugong Field Notes",
               "url": BASE},
  "primaryImageOfPage": {"@id": URL + "#primaryimage"},
  "mainEntity": {"@id": URL + "#article"},
  "datePublished": C.DATE, "dateModified": C.DATE,
  "breadcrumb": {"@id": URL + "#breadcrumb"}},

 {"@type": "BlogPosting", "@id": URL + "#article",
  "isPartOf": [
    {"@type": "Blog", "@id": BASE + "#blog", "name": "Dugong Field Notes", "url": BASE,
     "isPartOf": {"@type": "WebSite", "@id": BASE + "#website",
                  "name": "Dugong Field Notes", "url": BASE}},
    {"@type": "CollectionPage", "@id": BASE + C.GUIDE_SLUG + ".html#collection",
     "name": C.GUIDE_NAME, "url": BASE + C.GUIDE_SLUG + ".html"}],
  "mainEntityOfPage": {"@id": URL + "#webpage"},
  "url": URL,
  "headline": C.NAME,
  "abstract": C.SHORT_ANSWER[0],
  "description": C.META_DESC,
  "datePublished": C.DATE, "dateModified": C.DATE,
  "articleSection": "Research",
  "keywords": C.KEYWORDS,
  "wordCount": WORDS,
  "timeRequired": "PT%dM" % C.MINUTES,
  "inLanguage": "en",
  "isAccessibleForFree": True,
  "image": {"@type": "ImageObject", "@id": URL + "#primaryimage",
            "url": BASE + "og-image.png", "width": 1200, "height": 630},
  "about": ent_nodes(),
  "speakable": {"@type": "SpeakableSpecification",
                "cssSelector": [".article-title", ".short-answer", ".faq"]},
  "author": AUTHOR,
  "publisher": PUBLISHER,
  "citation": [{"@type": "WebPage", "@id": u, "name": n, "url": u, "publisher": SHOPIFY_PUB}
               for n, u in C.CITATIONS],
  "hasPart": [{"@id": URL + "#howto"}, {"@id": URL + "#faq"}]},

 {"@type": "BreadcrumbList", "@id": URL + "#breadcrumb", "itemListElement": [
   {"@type": "ListItem", "position": 1, "name": "Field Notes", "item": BASE},
   {"@type": "ListItem", "position": 2, "name": C.GUIDE_NAME,
    "item": BASE + C.GUIDE_SLUG + ".html"},
   {"@type": "ListItem", "position": 3, "name": C.SHORT_NAME, "item": URL}]},

 {"@type": "FAQPage", "@id": URL + "#faq", "url": URL + "#faq-heading", "inLanguage": "en",
  "isPartOf": {"@id": URL + "#article"},
  "about": ent_refs(),
  "author": {"@id": BASE + "#priya-singh"},
  "publisher": {"@id": BASE + "#organization"},
  "datePublished": C.DATE, "dateModified": C.DATE,
  "mainEntity": [
    {"@type": "Question", "@id": "%s#faq-%d" % (URL, i), "url": "%s#faq-%d" % (URL, i),
     "name": q,
     "acceptedAnswer": {"@type": "Answer", "@id": "%s#faq-%d-answer" % (URL, i),
                        "url": "%s#faq-%d-answer" % (URL, i), "text": a}}
    for i, (q, a) in enumerate(C.FAQ, 1)]},

 {"@type": "HowTo", "@id": URL + "#howto", "url": URL + "#playbook",
  "name": C.SHORT_NAME, "description": HOWTO_DESC, "inLanguage": "en",
  "isPartOf": {"@id": URL + "#article"},
  "about": ent_refs(),
  "author": {"@id": BASE + "#priya-singh"},
  "publisher": {"@id": BASE + "#organization"},
  "image": {"@id": URL + "#primaryimage"},
  "datePublished": C.DATE, "dateModified": C.DATE,
  "totalTime": "PT%dM" % C.MINUTES,
  "step": [{"@type": "HowToStep", "position": i, "name": name, "text": name,
            "url": URL + "#playbook"}
           for i, (_v, name, _l, _b) in enumerate(C.PLAYBOOK_STEPS, 1)]},
]

ld = json.dumps({"@context": "https://schema.org", "@graph": graph},
                indent=2, ensure_ascii=False)

# ---- HTML ----------------------------------------------------------------
def render_blocks(blocks):
    out = []
    for kind, body in blocks:
        if kind == "p":
            out.append("    <p>\n" + wrap(body) + "\n    </p>\n")
        elif kind == "pre":
            out.append('    <pre id="playbook"><code>' + body + "\n</code></pre>\n")
        elif kind == "callout":
            out.append('    <div class="callout">\n'
                       '      <span class="callout-mark">&#9670; READING</span>\n'
                       "      <span>\n" + wrap(body, "        ") + "\n      </span>\n"
                       "    </div>\n")
    return "\n".join(out)


body_parts = []
for text in C.OPENERS:
    body_parts.append("    <p>\n" + wrap(text) + "\n    </p>\n")

short_h, short_slug, short_blocks = sections[0]
sa = ['    <div class="short-answer" id="short-answer">',
      '      <h2 id="%s">%s</h2>' % (short_slug, short_h), ""]
for _k, body in short_blocks:
    sa.append("      <p>\n" + wrap(body, "        ") + "\n      </p>\n")
sa.append("    </div>\n")
body_parts.append("\n".join(sa))

for heading, slug, blocks in sections[1:]:
    body_parts.append('    <h2 id="%s">%s</h2>\n' % (slug, heading))
    body_parts.append(render_blocks(blocks))

faq_items = "\n".join(
    '    <div class="faq-item" id="faq-%d">\n'
    '      <h2 class="faq-q">%s</h2>\n'
    '      <p class="faq-a" id="faq-%d-answer">%s</p>\n'
    "    </div>" % (i, q, i, a) for i, (q, a) in enumerate(C.FAQ, 1))

related_cards = "\n".join(
    '<a href="%s" class="card">\n'
    '      <div class="card-body">\n'
    '        <div class="post-meta">\n'
    '          <span class="tag tag-%s">%s</span>\n'
    '          <span class="post-read">%d&nbsp;min</span>\n'
    "        </div>\n"
    '        <h3 class="card-title">%s</h3>\n'
    '        <p class="card-dek">\n          %s\n        </p>\n'
    '        <div class="card-foot">\n'
    '          <span class="card-date">%s</span>\n'
    '          <span class="card-author">P. Singh</span>\n'
    "        </div>\n      </div>\n    </a>" % (href, tag, tag, mins, title, dek, date)
    for href, tag, mins, title, dek, date in C.RELATED)

ticker_spans = (
    '    <span>&#9670; DISPATCH N&ordm; %d &middot; %s</span>\n'
    '    <span>&#9670; FILED UNDER: RESEARCH &middot; SHOPIFY</span>\n'
    '    <span>&#9670; %d MIN READ &middot; %s WORDS</span>\n'
    '    <span>&#9670; BY PRIYA SINGH</span>\n' % (C.ISSUE, C.DATE_HUMAN, C.MINUTES,
                                                   "{:,}".format(WORDS)))

html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>%(title_tag)s</title>
<meta name="description" content="%(desc)s" />
<link rel="canonical" href="%(url)s" />
<meta name="author" content="Priya Singh" />
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
<meta name="keywords" content="%(keywords)s, Dugong" />
<meta name="theme-color" content="#c6fe1e" />
<link rel="icon" type="image/svg+xml" href="/favicon.svg" />
<link rel="icon" type="image/png" sizes="32x32" href="/favicon.png" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<link rel="alternate" type="application/rss+xml" title="Dugong Field Notes RSS" href="/feed.xml" />
<link rel="alternate" type="text/markdown" href="/md/%(slug)s.md" title="Markdown version for answer engines" />
<meta property="article:published_time" content="%(date)s" />
<meta property="article:modified_time" content="%(date)s" />
<meta property="article:author" content="Priya Singh" />
<meta property="article:section" content="Research" />

<!-- Open Graph -->
<meta property="og:type" content="article" />
<meta property="og:site_name" content="Dugong Field Notes" />
<meta property="og:title" content="%(name)s" />
<meta property="og:description" content="%(desc)s" />
<meta property="og:url" content="%(url)s" />
<meta property="og:image" content="https://blog.dugong.live/og-image.png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="Dugong Field Notes" />
<meta property="og:locale" content="en_US" />

<!-- Twitter -->
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="%(name)s" />
<meta name="twitter:description" content="%(desc)s" />
<meta name="twitter:image" content="https://blog.dugong.live/og-image.png" />
<meta name="twitter:image:alt" content="Dugong Field Notes" />

<script type="application/ld+json">
%(ld)s
</script>
%(head_links)s</head><body>
%(skip)s<div class="ticker" aria-hidden="true">
  <div class="ticker-track">
%(ticker)s%(ticker)s  </div>
</div>

%(nav)s


<article class="article" id="main" role="main">

  <a href="index.html" class="article-back">&larr; back to field notes</a>

  <div class="article-meta">
<span class="tag tag-research">research</span>
<span style="color: var(--cream-dim);">DISPATCH N&ordm; %(issue)d</span>
<span class="meta-pair"><span style="color: rgba(15,15,12,.45);" aria-hidden="true">&middot;</span><time datetime="%(date)s" style="color: var(--cream-dim);">%(date_human)s</time></span>
<span class="meta-pair"><span style="color: rgba(15,15,12,.45);" aria-hidden="true">&middot;</span><span style="color: var(--cream-dim);">%(minutes)d MIN READ</span></span>
</div>

  <h1 class="article-title">
    %(h1)s
  </h1>

  <p class="article-dek">
%(dek)s
  </p>

  <div class="article-byline">
    <span class="byline-avatar" style="background: var(--gold);">PS</span>
    <span class="byline-name"><a href="priya-singh.html" rel="author">Priya Singh</a></span>
    <span class="byline-divider" aria-hidden="true">&middot;</span>
    <span class="byline-role">Commerce Research, Dugong</span>
  </div>

  <div class="article-body">

%(body)s
  </div>

  <div class="article-end">
    <div class="article-end-tags">
      <span class="tag tag-research">research</span>
      <span class="tag tag-essay">essay</span>
    </div>
    <span class="article-end-share">share &middot; copy link &middot; &#10022;</span>
  </div>

</article>
<section class="faq" aria-labelledby="faq-heading">
  <div class="section-head">
    <span class="section-eyebrow" id="faq-heading">&#9670; COMMON QUESTIONS</span>
    <span class="section-rule"></span>
  </div>
  <div class="faq-list">
%(faq)s
  </div>
</section>

<section class="related" aria-labelledby="related-heading">
  <div class="section-head">
    <span class="section-eyebrow" id="related-heading">&#9670; READ NEXT</span>
    <span class="section-rule"></span>
  </div>
  <div class="related-grid">
%(related)s
  </div>
</section>

%(footer)s</body>
</html>
""" % dict(title_tag=C.TITLE_TAG, desc=C.META_DESC, url=URL, keywords=C.KEYWORDS,
           slug=C.SLUG, date=C.DATE, name=C.NAME, ld=ld, head_links=head_links,
           skip=skip, ticker=ticker_spans, nav=nav, issue=C.ISSUE,
           date_human=C.DATE_HUMAN, minutes=C.MINUTES, h1=C.H1_HTML,
           dek=wrap(C.DEK, "    "), body="\n".join(body_parts), faq=faq_items,
           related=related_cards, footer=footer)

open(os.path.join(ROOT, PAGE), "w", encoding="utf-8").write(html)
print("wrote %s (%d bytes, %d words, %d min, %.0f wpm)" % (PAGE, len(html), WORDS,
                                                           C.MINUTES, RATE))
