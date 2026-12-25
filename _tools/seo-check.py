#!/usr/bin/env python3
"""
seo-check.py - invariant checker for blog.dugong.live

Run from the repository root:

    python3 _tools/seo-check.py

Exit code 0 when every invariant holds, 1 otherwise. Add --quiet to print
only failures. Lives under _tools/ so Jekyll never publishes it.

Written 2026-10-17. The checks here are the ones the daily blog run has
actually broken in the past, plus the standing field-level audit:

  * 2026-10-16: a dispatch shipped a 201-character meta description.
  * 2026-10-16: four pages gained a dispatch without their dateModified moving.
  * 2026-10-17: a dispatch shipped a 74-character <title>.
  * 2026-10-17: three pages had sitemap lastmod moved but not dateModified.
  * 2026-10-18: every HowTo block was a paraphrase of the visible playbook
    rather than a copy of it, and 6 claimed a step the page does not show.
  * 2026-10-18: the FAQPage and BreadcrumbList nodes had no @id, and no
    article claimed either of them as a part.

Every one of those would have been caught by running this file.

DOCUMENTED EXCEPTIONS (deliberate, not drift) are listed in EXCEPTIONS below.
Add to it only with a reason, and only when the exception is genuinely
intended.
"""
import os, re, sys, json, glob
from html import unescape as html_unescape
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import datetime
from html.entities import codepoint2name

BASE = "https://blog.dugong.live/"
# The site-name suffix belongs to the browser tab and to nothing else;
# written literally in three places until 2026-12-17, which is the drift
# this file warns about everywhere else.
TITLE_SUFFIX = " | Dugong"
TITLE_MAX = 60
# Node types that must carry an @id so other nodes can reference them.
GRAPH_NODE_TYPES = (
    "BlogPosting", "Article", "FAQPage", "HowTo", "BreadcrumbList",
    "ItemList", "CollectionPage", "ProfilePage", "Blog", "WebSite",
    "Organization", "WebPage",
)
DESC_MIN, DESC_MAX = 70, 165

EXCEPTIONS = {
    # index.html and 404.html carry hand-written og:/twitter: copy that
    # deliberately differs from their meta description. Both inside the caps.
    "desc_channel_mismatch": {"index.html", "404.html"},
    # Lapsed 2026-10-31. The lead essay's URL first appeared 2026-10-14 while
    # the essay text had not changed since 2026-05-28, so its lastmod and its
    # dateModified disagreed on purpose and the exception held the difference.
    # On 2026-10-31 the essay gained a short answer, which is new prose the
    # reader has not seen, so both dates moved to that day together and the
    # exception has nothing left to excuse. The key is kept, empty, because
    # the same situation will recur the next time a page's URL is republished
    # without its text changing.
    "lastmod_vs_datemodified": set(),
    # The two dispatches that carry no `<pre id="playbook">` on purpose: the
    # lead essay, which is an essay and not a how-to, and the pillar page,
    # which is an index of the playbooks rather than one of them. Named
    # 2026-12-07; before that both relied on a bare `continue`.
    "playbook_exempt": {"the-death-of-the-drag-and-drop-builder.html",
                        "best-shopify-automations-to-set-up.html"},
    # 404.html is noindex by design and is intentionally not linked from
    # anywhere, so it is exempt from the orphan and sitemap checks.
    "noindex_allowed": {"404.html"},
    "orphan_allowed": {"404.html"},
    "sitemap_exempt": {"404.html"},
    # Entities whose concept has a Wikidata item but no en.wikipedia article.
    # Pointing these at the nearest Wikipedia page would be a disambiguation
    # page or a near-miss concept, so they carry Wikidata alone. Verified
    # 2026-10-19 against the Wikipedia and Wikidata APIs in both directions.
    #   Click and collect -> Q15794580, "shopping in which merchandise is
    #   purchased online and picked up at a local store". No sitelinks.
    #   en.wikipedia.org/wiki/Click_and_collect is a disambiguation page
    #   (Q101423394) and was the target until this pass.
        #   Shipping label -> Q117208324, "label attached to a package
    #   during transport". No sitelinks. Verified 2026-11-23 in both
    #   directions: en.wikipedia.org/wiki/Shipping_label does not
    #   exist, and the id this site had asserted for it since 11-17,
    #   Q7498793, is "Shirley Manson discography".
    "wikidata_only_entity": {"Click and collect", "Shipping label"},
    # Bare structural wrappers that group children and are never themselves
    # painted, plus one label that inherits its parent's type on purpose.
    # Verified 2026-10-31: each renders identically with and without a rule.
    "unstyled_class": {"faq-list", "signup-left", "hero-date", "qa-post"},
    # index.html declares a WebSite and a Blog rather than a page node, which
    # is correct: the home page of a blog is the Blog. 404.html carries no
    # JSON-LD at all and is noindex by design, so there is nothing for a page
    # node to anchor. Every other rendered page must say what it is.
    "page_node_exempt": {"index.html", "404.html"},
    # 404.html is noindex by design and carries no JSON-LD at all, so there is
    # no graph for a site-membership edge to live in. Added 2026-12-14 with
    # the website_node_absent and blog_not_in_website checks, and named here
    # rather than reached by a bare `continue` for the 12-05 reason.
    "website_edge_exempt": {"404.html"},
    # 2026-12-05. The lead essay, dispatch Nº 47, is the one dispatch that is
    # not a how-to: it carries no FAQ, cites no documentation and belongs to
    # none of the eight topic guides, all three on purpose. Each of those
    # three facts used to make a check skip it in silence, which is the same
    # shape as the glyph hole this pass opened with: the page that falls out
    # of a check looks exactly like a page the check approved. The skips are
    # named here instead, so the first *other* page to fall out is heard.
    "citation_exempt": {'the-death-of-the-drag-and-drop-builder.html'},
    "guide_membership_exempt": {'the-death-of-the-drag-and-drop-builder.html'},
    "faq_exempt": {'the-death-of-the-drag-and-drop-builder.html'},
    # 2026-11-22. Two cited urls on one host ending in the same path segment
    # is how one document cited under two addresses looks from inside the
    # tree: three urls resolved to `Understanding inventory states` and two to
    # `Managing orders with deferred payments` before this pass. Three pairs
    # are intended and each is a different reason.
    #   /conditions   collection conditions, and Flow's condition reference.
    #   /metafields   the metafields manual, and Flow's metafield concepts.
    #   /FulfillmentEventStatus  the pinned 2026-10 revision beside `latest`.
    #     Both are cited on purpose: the prose of how-to-handle-return-to-
    #     sender-orders links the pinned one with the anchor text "2026-10
    #     Admin GraphQL" and reasons about that revision. Shopify's own
    #     canonical for it is the `latest` url, so it is also the single
    #     entry in NON_CANONICAL_CITATION that is deliberately not corrected.
    "citation_shared_last_segment": {
        ("help.shopify.com", "conditions"),
        ("help.shopify.com", "metafields"),
        ("shopify.dev", "FulfillmentEventStatus"),
    },

    # .pb-node.muted .pb-icon is a single emoji in a bordered box, sitting
    # beside a text label that says the same thing, so dimming it moves no
    # text contrast. Every other fractional opacity on a container is a
    # finding; see fractional_opacity_on_container.
    # .pb-node.muted .pb-icon is a single emoji in a bordered box, sitting
    # beside a text label that says the same thing, so dimming it moves no
    # text contrast.
    # .qa-list a and .qa-guide-link a on the question index dim near-black ink
    # (#11110e) on #f6f6f1, which measures 10.49 and 7.34 against the 4.5 AA
    # needs even after the opacity is folded in. Measured in Chromium with the
    # real webfonts, 2026-11-18. These are intended and are listed rather than
    # the check being softened; anything else is a finding.
    "fractional_opacity_ok": {
        ".pb-node.muted .pb-icon",
        ".qa-list a",
        ".qa-guide-link a",
    },

    # Lapsed 2026-11-19. index.html used to wrap its whole page, header and
    # footer included, in one <div class="view" role="main">, so its
    # hand-written sections were inside a landmark already and axe's region
    # rule passed them unnamed. That wrapper was the defect they were hiding
    # behind; on 2026-11-19 role="main" moved onto a <main> that holds only
    # the content sections and all nine sections were named from the text
    # already on screen, so there is nothing left to excuse. The key is kept,
    # empty, because the next hand-written page will want the same decision.
    "section_name_exempt": set(),

    # Selectors allowed to truncate with an ellipsis; see
    # text_truncated_by_ellipsis. Empty on 2026-11-19: the site's one such
    # rule was the defect that added the check. A selector goes in here only
    # with the other way a reader can reach the text written beside it.
    "ellipsis_ok": set(),
    # The 2026-11-25 QA pass found four dispatches whose llms-full.txt segment
    # heads sections the page does not carry as an <h2>, and one whose md twin
    # drops an <h2> the page and llms-full both carry. The prose under every
    # one of those headings is on the page, so nothing is stale or missing:
    # what differs is where the section boundaries fall and what they are
    # called. Which rendition is right is an editorial call, because
    # "Nine emails before ten" reads like a section the page dropped rather
    # than one llms-full invented, so the repair is a writer's decision and
    # not a QA one. Listed here so rendition_section_headings can hold every
    # other dispatch while this is decided. Remove a name when it is settled.
    "rendition_section_structure": {
        "how-to-make-shopify-wholesale-customers-tax-exempt.html",
        "how-to-handle-price-adjustment-requests-on-shopify.html",
        "how-to-handle-shopify-returns-the-customer-never-sends-back.html",
        "how-to-bulk-edit-variant-metafields-on-shopify.html",
    },
}

# Claimed words per minute. The 89 dispatches run 172 to 312; the band is
# widened a little at each end so honest editorial variation does not fire.
# Smallest -webkit-line-clamp that truncates no card dek on the site, plain
# or under the WCAG 1.4.12 text-spacing override. Measured 2026-11-17 at 12
# and raised to 15 on 2026-11-18: the 11-17 measurement reported 11 lines as
# the most any dek needs under the override, and re-measuring all 5,597 deks
# at 320, 360, 375, 414, 768, 1024 and 1280px found aanya-rao.html's one card
# dek needing 14 lines at 320px under the override, so the clamp of 12 was
# still cutting it. 11 is the most needed plain, 14 the most under the
# override, and 15 is one line of headroom above both. It costs no height:
# nothing on the site reaches 12 lines today.
CLAMP_MIN = 15

WPM_MIN = 150
WPM_MAX = 320

fails = defaultdict(list)
notes = []


def fail(key, detail):
    fails[key].append(detail)


def publish_state():
    """Whether the tree these invariants just certified is the tree a reader gets.

    Added 2026-12-08 (QA pass), and it is the one fact the other hundred-odd
    invariants in this file could not see. That morning this checker was
    green on 125 rendered pages and 112 dispatches while blog.dugong.live
    served 120 sitemap URLs whose newest lastmod was 2026-12-04. Four
    dispatches, one per day from 12-05 to 12-08, had been written, wired into
    every rendition, checked by every check here, and never committed; so had
    the contrast fixes of the 12-07 QA pass. `origin/main` and `HEAD` were
    equal, so nothing was even waiting to be pushed.

    "Agreement is not truth" was the 11-16 lesson about a date agreeing with
    its own sitemap entry while both were stale. This is that lesson about
    the repository: a tree can satisfy every invariant it has and still be a
    tree nobody is reading.

    Deliberately a NOTE and not a fail(). Whether to publish is the owner's
    call, and a checker that goes red in an unattended publishing run is a
    worse failure than a note that is read a day late. Promote it to fail()
    once the pipeline is known to tolerate a non-zero exit.

    Reports its own coverage, per the 12-05 and 12-07 lessons: "not a git
    work tree" and "git unavailable" are stated rather than skipped in
    silence, because a check that reads nothing prints the same line as a
    check that passes. This matters here more than usual, because the sweeps
    in this repository run in a cloud container where the tree is an extract
    and there is no .git at all.
    """
    import subprocess

    def git(*args):
        try:
            out = subprocess.run(("git",) + args, capture_output=True,
                                 text=True, timeout=30)
        except (OSError, subprocess.SubprocessError):
            return None
        return out.stdout if out.returncode == 0 else None

    if git("rev-parse", "--is-inside-work-tree") is None:
        notes.append("publish_state: not a git work tree (or git unavailable), "
                     "so whether this tree is published was NOT checked")
        return

    status = git("status", "--porcelain")
    if status is None:
        notes.append("publish_state: git status failed, so whether this tree "
                     "is published was NOT checked")
        return

    # Only what a reader is served counts. Reports, scratch and the tooling
    # itself are allowed to sit uncommitted; a dispatch is not.
    reader_facing = []
    for line in status.splitlines():
        if len(line) < 4:
            continue
        path = line[3:].split(" -> ")[-1].strip().strip('"')
        if path.startswith(("_qa_tmp/", "_tools/", ".claude/")):
            continue
        if re.match(r"(QA-report|SEO-GEO-report|blog-run)-\d{4}-\d{2}-\d{2}", path):
            continue
        if path.endswith((".pyc", ".DS_Store")) or "__pycache__" in path:
            continue
        if path.endswith((".html", ".md", ".xml", ".txt", ".png", ".svg", ".ico")) \
                or path in ("CNAME", ".nojekyll"):
            reader_facing.append((line[:2].strip() or "??", path))

    ahead = git("rev-list", "--count", "origin/main..HEAD")
    behind = git("rev-list", "--count", "HEAD..origin/main")

    if reader_facing:
        new = [p for st, p in reader_facing if st == "??"]
        mod = [p for st, p in reader_facing if st != "??"]
        head = git("log", "-1", "--format=%h %ci")
        notes.append(
            "publish_state: %d reader-facing files are NOT COMMITTED "
            "(%d never tracked, %d modified). HEAD is %s. These pages pass "
            "every invariant above and no reader is being served them. "
            "First few never-tracked: %s"
            % (len(reader_facing), len(new), len(mod),
               (head or "unknown").strip(), ", ".join(sorted(new)[:4]) or "none"))
    if ahead and ahead.strip().isdigit() and int(ahead.strip()) > 0:
        notes.append("publish_state: %s commit(s) on HEAD are not on "
                     "origin/main, so they are not published"
                     % ahead.strip())
    if behind and behind.strip().isdigit() and int(behind.strip()) > 0:
        notes.append("publish_state: origin/main is %s commit(s) ahead of "
                     "HEAD; this tree is not what is being served"
                     % behind.strip())
    if not reader_facing:
        if ahead is None or behind is None:
            notes.append("publish_state: the work tree is clean, but "
                         "origin/main could not be read, so whether this "
                         "tree is published was NOT confirmed")
        elif ahead.strip() == "0" and behind.strip() == "0":
            notes.append("publish_state: the work tree is clean and level "
                         "with origin/main, so what these invariants certify "
                         "is what is published")


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


PLAYBOOK = re.compile(r'<pre id="playbook"><code>(.*?)</code></pre>', re.S)


def folded(value):
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", value.lower())).strip()


def glyph(ch):
    """A pattern matching every spelling one character can have in this tree.

    Added 2026-12-05. This site writes the same glyph as a literal character
    and as an HTML entity, in no fixed ratio and with no rule about which: 46
    pages to 73 for `(c)`, 36 to 121 for the ticker diamond, 34 to 86 for the
    back arrow. The 12-04 pass found `copyright_year_stale` reading 46 of 119
    pages because it matched only the literal form, and left a sweep of the
    other categories for whoever came next. That sweep is what this helper is
    for: a check written against `glyph(ch)` cannot acquire the blind spot,
    and the numeric forms are included so that a publishing run that invents a
    third spelling does not reopen it.

    The named form comes from the stdlib table rather than a list kept here,
    so a glyph that acquires a named entity is covered without an edit.
    """
    cp = ord(ch)
    forms = [re.escape(ch)]
    name = codepoint2name.get(cp)
    if name:
        forms.append("&%s;" % name)
    forms.append(r"&#0*%d;" % cp)
    forms.append(r"&#[xX]0*(?:%x|%X);" % (cp, cp))
    return "(?:" + "|".join(forms) + ")"


def tag_open(name, cls=None):
    """A pattern matching one tag's opening form whatever attributes it carries.

    Added 2026-12-07. `glyph()` closed the class where a check matched one
    spelling of a character. This closes the class underneath it, where a
    check matched one spelling of a *tag*. Two checks on this site were dead
    for the same reason: `<section class="related">` stopped matching on
    2026-11-18 when the accessibility pass added `aria-labelledby` to that
    tag on all 124 pages, and `<h2>The short answer</h2>` stopped matching
    when the heading gained an `id`. Neither said a word; both were a
    `continue` on a failed match, and the output of a check that skipped a
    page is byte-identical to the output of one that approved it.

    An attribute is added to a tag by any accessibility or anchor pass, so a
    check written against the bare form is one such pass from reading nothing.
    `cls` is matched as a whole word inside `class`, so `class="related"` and
    `class="related hub-grid"` both match and `class="related-grid"` does not.
    """
    if cls is None:
        return r"<%s\b[^>]*>" % re.escape(name)
    return r'<%s\b[^>]*\bclass="[^"]*\b%s\b[^"]*"[^>]*>' % (
        re.escape(name), re.escape(cls))


def heading_slug(inner_html):
    """The id a section heading is entitled to: its own visible words under the
    `h-` convention the question index has used since it was written.

    Two things are deliberately dropped before slugging, because an anchor is a
    promise that a URL keeps working and this site's numbers do not keep still:

      * a rendered count, whether it trails the heading as `&middot; 86
        QUESTIONS` or leads it as `18 DISPATCHES IN THIS GUIDE`. Every one of
        those counts is recomputed on publication, and six of them moved in the
        week before this check was written, so a count in an anchor is a dead
        link waiting for the next dispatch.
      * a leading list ordinal, `1. `, `2. `, so a numbered section is addressed
        by what it says rather than by where it currently sits in the list.

    A digit that is part of what the heading means is kept, which is why
    `h-the-14-0-8-gap` and `h-the-27-billion-that-never-gets-spent` survive.
    Apostrophes are dropped rather than hyphenated, so "doesn't hold" gives
    `h-doesnt-hold` and not `h-doesn-t-hold`."""
    count_noun = r"(?:dispatch|dispatches|question|questions)"
    text = html_unescape(re.sub(r"<[^>]+>", "", inner_html))
    text = text.replace("\u25c6", " ").lower()
    text = text.replace("'", "").replace("\u2019", "")
    text = text.strip(" \t\n\u00b7")
    text = re.sub(r"\u00b7\s*\d+\s+" + count_noun + r"\s*$", "", text)
    text = re.sub(r"^\s*\d+[.)]\s+", "", text)
    text = re.sub(r"^\s*\d+\s+(?=" + count_noun + r"\b)", "", text)
    return "h-" + re.sub(r"[^a-z0-9]+", "-", text).strip("-")


# h2 classes that are not section headings: the FAQ questions are addressed by
# their .faq-item wrapper's #faq-N, and the rest are component titles in the
# page furniture rather than places in an argument.
NON_SECTION_H2 = {"faq-q", "cta-title", "featured-title", "signup-title", "author-name"}


# A `## ` heading in a machine rendition that is not an <h2> carrying an id of
# its own. Both of these sections are addressable; the id sits on the element
# that labels the section rather than on the heading, so the heading's own text
# cannot resolve it and the mapping has to be written down. `#faq-heading` is
# the anchor the FAQ section's `aria-labelledby` has always pointed at and the
# `url` the FAQPage node has carried since 2026-11-18.
SECTION_BY_LABEL = {
    "Common questions": "faq-heading",
    "Read next": "related-heading",
}


def expertise_line(entries):
    """A knowsAbout list in the house `Name (URL)` rendition.

    One function, used by the checker and imported by the writer, so the
    page's JSON-LD and the `Expertise:` line in llms.txt cannot drift apart
    the way the two short-answer writers did before 2026-10-31. `; ` is the
    separator for the same reason the `- Entities:` line uses it: a name may
    itself end in parentheses, as `Last mile (transportation)` does.
    """
    out = []
    for entry in entries:
        if isinstance(entry, dict):
            out.append("%s (%s)" % (entry.get("name", "?"), entry.get("@id", "?")))
        else:
            out.append(str(entry))
    return "; ".join(out)


# The `Source citations:` paragraph of llms.txt, owned here so the two writers
# that render it cannot drift apart. 2026-11-21 added the paragraph and
# 2026-11-22 added its last two sentences, the publisher and the canonical
# check; the 11-21 writer held its own copy, so whichever writer ran second
# reverted the other without a word. Same reasoning as sources_line below.
# 2026-12-05 (QA pass): the four counts in this paragraph are no longer
# written here. Until today they were literal text and three of them were
# wrong: the file read 361 of 371 references and ten third-party publishers
# against the corpus's 472 of 485 and thirteen, because nine dispatches
# shipped citations after the 2026-11-22 sweep and nothing ever read the
# numbers. The 12-05 SEO/GEO report named the drift under "Known stale, not
# touched" and left it, which is the right call for a publishing run and the
# reason a count belongs in the checker rather than in prose. The template is
# filled from the corpus at check time, so a number llms.txt states that the
# site contradicts is now a failure instead of a sentence nobody re-reads.
LLMS_SOURCE_TEMPLATE = (
    'Source citations: every dispatch lists the documents it cites in its '
    'JSON-LD, and each cited document carries its own url as its `@id`, '
    'so the same source referenced on two pages is one identified '
    "document rather than two strings that happen to match. Shopify's "
    'Flow manual is https://help.shopify.com/en/manual/shopify-flow on '
    'all {flow_pages} pages that cite it. Every per-article Markdown '
    'rendition and every llms-full.txt segment repeats the list on a '
    '`Sources:` line in the same `Name (URL)` form as the `Entities:` line '
    'beside it, so you do not have to read the HTML to see what a dispatch '
    'is built on. Each cited document also names its publisher: '
    '{shopify_refs} of the {total_refs} references are first-party Shopify '
    'documentation, carrying the same '
    'https://www.wikidata.org/wiki/Q7501150 the site uses for Shopify in '
    'every other entity list, and the other {other_words} name their '
    'publisher without an identifier. All {sweep_urls} distinct cited urls '
    "have been fetched and checked against that document's own "
    'rel=canonical, most recently on {sweep_date}, so a citation addresses '
    'the document and not one of its superseded paths; the single exception '
    'is the pinned 2026-10 revision of FulfillmentEventStatus, which '
    'how-to-handle-return-to-sender-orders cites on purpose because its '
    'prose reasons about that revision.'
)

# The one fact in that paragraph a run cannot re-derive offline, and the
# reason it is a constant rather than a sentence. 2026-11-22 fetched the 253
# distinct urls cited then through the desktop browser pane. 2026-12-05
# fetched the 86 that had shipped since, through WebFetch: every one answered
# 200 and declared a rel=canonical equal to the url the site cites, or
# declared none at all. Neither shell reaches help.shopify.com, shopify.dev
# or community.shopify.com, both proxies answering 403 to CONNECT, so a pass
# that adds a citation cannot check it from a shell and has to go through the
# browser pane or WebFetch and then bump these two.
CITATION_SWEEP_DATE = "2026-12-25"
CITATION_SWEEP_URLS = 449

# Small cardinals in the house spelling, for the one count the paragraph
# writes as a word. Digits from twenty-one up, which is where the site's own
# prose switches.
NUMBER_WORDS = (
    "zero", "one", "two", "three", "four", "five", "six", "seven", "eight",
    "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
    "sixteen", "seventeen", "eighteen", "nineteen", "twenty",
)

SHOPIFY_WIKIDATA = "https://www.wikidata.org/wiki/Q7501150"
FLOW_MANUAL = "https://help.shopify.com/en/manual/shopify-flow"


def number_word(value):
    """`thirteen` for 13, `21` for 21: the paragraph's own register."""
    return NUMBER_WORDS[value] if value < len(NUMBER_WORDS) else str(value)


def llms_source_note(page_citations):
    """The `Source citations:` paragraph the corpus says is true right now."""
    refs = [cite for cites in page_citations.values() for cite in cites
            if isinstance(cite, dict)]
    shopify = 0
    for cite in refs:
        publisher = cite.get("publisher")
        if isinstance(publisher, dict) and publisher.get("@id") == SHOPIFY_WIKIDATA:
            shopify += 1
    flow_pages = sum(
        1 for cites in page_citations.values()
        if any(isinstance(cite, dict)
               and (cite.get("url") or "").rstrip("/") == FLOW_MANUAL
               for cite in cites))
    return LLMS_SOURCE_TEMPLATE.format(
        flow_pages=flow_pages,
        shopify_refs=shopify,
        total_refs=len(refs),
        other_words=number_word(len(refs) - shopify),
        sweep_urls=CITATION_SWEEP_URLS,
        sweep_date=CITATION_SWEEP_DATE,
    )


def citation_urls(page_citations):
    """Every distinct url the corpus cites."""
    return {cite.get("url") for cites in page_citations.values()
            for cite in cites if isinstance(cite, dict) and cite.get("url")}


# ------------------------------------------------- WCAG AA contrast floor
# 2026-12-05 (QA pass). `--text-faint` was #71716a, which clears 4.5:1
# against the flat paper background by 0.03 and against nothing else this
# site paints it on. body::before lays a lime glow over every page and the
# card art lays lime pills on top of that, and 444 runs of 12px metadata on
# 110 of the 122 rendered pages sat on those surfaces between 4.27:1 and
# 4.50:1. axe reported `color-contrast` *incomplete* on every page, 109
# times, reason "background color could not be determined due to a background
# gradient", so every sweep this site has ever run walked past it: an
# incomplete is not a violation, and nothing read the incompletes. The 11-29
# backdrop-filter finding is the same blind spot one property over.
#
# The floor is arithmetic on the page's own tokens, so an edit to any of them
# fires this check rather than waiting for the next rendered sweep. The two
# surfaces no token states are supplied here: SURFACE_GLOW_FLOOR is the
# darkest background found under a faint glyph anywhere on the site, sampled
# from a pair of full-page Chromium screenshots with the text painted
# transparent in one of them, and `--lime` at full strength is the darkest
# surface the stylesheet can put behind text at all.
CONTRAST_FLOOR = 4.5
SURFACE_GLOW_FLOOR = (227, 248, 163)

# 2026-12-07 (QA pass). SURFACE_GLOW_FLOOR above is described as the darkest
# background found under a glyph anywhere on the site. It is not. It was
# sampled under *faint* glyphs only, while chasing --text-faint, and it was
# sampled with every <details> on the page shut, which on this site hides
# 58.8% of the text (34,033 of 57,912 elements on 77 of 124 pages) behind a
# subtree that still reports display:block, visibility:visible, opacity:1 and
# a full-size rect while painting nothing. Re-measured with the details open,
# 1,362 text elements sit on a base surface darker than that constant.
#
# It is deliberately left alone rather than lowered, because
# `text_token_contrast` pairs every text token with every surface token, and
# most of those pairs never occur on the page. Lowering the floor there makes
# the check fire on pairings the site does not paint. The cross-product is
# why that floor had to be set light enough to be green.
#
# SURFACE_ART_FLOOR is used only where ink and surface are known to co-occur,
# which the stylesheet states exactly when one rule declares both a
# background and a colour. It is the darkest base surface measured behind a
# translucent pill, backed out of the painted pixels on all 124 pages at 390
# and 1280 with the details open.
SURFACE_ART_FLOOR = (207, 232, 133)
PILL_ON_ART = re.compile(r"(^|[\s,>])\.tag(\b|-)")
TEXT_TOKENS = ("--text", "--text-dim", "--text-faint", "--lime-deep",
               "--green", "--pink")
SURFACE_TOKENS = ("--bg", "--surface", "--surface-2", "--lime")


def _channel(value):
    value /= 255.0
    return value / 12.92 if value <= 0.03928 else ((value + 0.055) / 1.055) ** 2.4


def luminance(rgb):
    """WCAG relative luminance of an sRGB triple."""
    red, green, blue = (_channel(component) for component in rgb)
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast_ratio(one, other):
    """WCAG contrast ratio between two sRGB triples."""
    first, second = luminance(one), luminance(other)
    return (max(first, second) + 0.05) / (min(first, second) + 0.05)


def hex_rgb(value):
    """(r, g, b) for #rgb or #rrggbb, None for anything else."""
    text = (value or "").strip().lower()
    if not re.fullmatch(r"#[0-9a-f]{3}|#[0-9a-f]{6}", text):
        return None
    body = text[1:]
    if len(body) == 3:
        body = "".join(char * 2 for char in body)
    return tuple(int(body[at:at + 2], 16) for at in (0, 2, 4))


def root_tokens(page_html):
    """The page's own `:root` custom properties, name -> raw value."""
    block = re.search(r":root\s*\{(.*?)\}", page_html, re.S)
    if not block:
        return {}
    return {name: value.strip() for name, value in
            re.findall(r"(--[a-z0-9-]+)\s*:\s*([^;]+);", block.group(1))}


# ------------------------------------------- WCAG AA non-text contrast
# 2026-12-05 (QA pass). The site has exactly one form field, the email
# input in the homepage signup panel, and its boundary was
# `1px solid var(--border-strong)`, which is rgba(15,15,12,.18): (212,212,211)
# over the field's own white fill, 1.49:1. The field is white on a panel that
# is a lime-to-white gradient, so the fill does not mark it either, at
# 1.12:1 against the tinted end. Nothing but that border says where to type,
# which is WCAG 1.4.11 at 1.49:1 against a 3:1 floor. The rule is written on
# all 16 pages that carry the panel's stylesheet and the markup is on
# index.html alone, so the fix goes to all 16 for the same reason every other
# house rule does.
#
# The check reads the rule rather than the token, so a future control gets
# read whatever colour it is given, and a page that keeps the panel's CSS
# cannot drift from the page that renders it. Buttons are deliberately out of
# scope: `.btn` sets a transparent border and `.btn-primary` is lime on
# paper at 1.05:1, which is a design decision about whether a filled shape
# with a bold label needs a boundary at all, and not something a QA pass
# should settle on its own. The measurement is in the 2026-12-05 report.
CONTROL_CONTRAST_FLOOR = 3.0
CONTROL_SELECTOR = re.compile(r"\b(input|textarea|select)\b")


def _flat_rgb(value, tokens, over=(255, 255, 255)):
    """An sRGB triple for a flat colour value, or None if it is not one.

    `var(--x)` is resolved through the page's own `:root`, one hop, which is
    as deep as this stylesheet goes. An `rgba()` is composited over `over`,
    because a translucent border is only ever as visible as what is behind
    it, which is the whole point of the 1.49:1 above.
    """
    text = (value or "").strip()
    # A declaration that ends in `!important` is still a colour. Added
    # 2026-12-08: without this, `color: #11110e !important` fell through to
    # `return None` and the rule was skipped whole, which hid 992 of the 6,178
    # pairings `pill_label_contrast` looks at, on the four rules whose
    # declarations win the cascade outright.
    text = re.sub(r"\s*!\s*important\s*$", "", text, flags=re.I).strip()
    hop = re.fullmatch(r"var\((--[a-z0-9-]+)\)", text)
    if hop:
        text = (tokens.get(hop.group(1)) or "").strip()
        inner = re.fullmatch(r"var\((--[a-z0-9-]+)\)", text)
        if inner:
            text = (tokens.get(inner.group(1)) or "").strip()
    direct = hex_rgb(text)
    if direct:
        return direct
    parts = re.fullmatch(r"rgba?\(([^)]*)\)", text)
    if not parts:
        return None
    bits = [b.strip() for b in parts.group(1).replace("/", ",").split(",")]
    try:
        channels = [float(b) for b in bits[:3]]
        alpha = float(bits[3]) if len(bits) > 3 else 1.0
    except ValueError:
        return None
    return tuple(channels[i] * alpha + over[i] * (1 - alpha) for i in range(3))

def sources_line(entries):
    """A citation list in the house `Name (URL)` rendition.

    One function, used by the checker and imported by the writer, so a
    dispatch's JSON-LD, its Markdown rendition and its llms-full.txt segment
    cannot drift apart the way the two short-answer writers did before
    2026-10-31. `; ` is the separator for the same reason the `- Entities:`
    and `Section anchors:` lines use it: a name may itself contain a comma,
    as `Shopify Help Center | Shipping label billing, taxes and price
    adjustments` did before this pass, and 23 of the 246 still do.

    The url is rendered rather than the `@id` even though the pass that added
    this made them equal, because the url is the property a reader follows
    and an `@id` that has drifted from it is `citation_without_id`'s business,
    not this function's.
    """
    return "; ".join(
        "%s (%s)" % (e.get("name", "?"), e.get("url", "?")) for e in entries
    )

def section_anchor_pairs(page_html, md_text):
    """The (heading, anchor) pairs a dispatch's two machine renditions are
    entitled to: one for every `## ` heading the md writes, in the order it
    writes them, each resolved against an id that is already in the page's
    markup.

    Resolution is by the heading's visible text first, because 765 of the 876
    headings are an <h2> whose text is identical in both renditions, and only
    then by SECTION_BY_LABEL and by the slug convention. An anchor is returned
    as None when nothing on the page resolves it, so the caller can say which
    heading has no address rather than inventing one.

    This lives here, beside heading_slug, so the writer imports it instead of
    restating it. Two implementations of one convention is how the two short
    answer writers came to disagree."""
    ids = set(re.findall(r'\sid="([^"]+)"', page_html))
    by_text = {}
    for attr, inner in re.findall(r"<h2([^>]*)>(.*?)</h2>", page_html, re.S):
        got = re.search(r'id="([^"]+)"', attr)
        if got:
            plain = html_unescape(re.sub(r"<[^>]+>", "", inner))
            by_text.setdefault(re.sub(r"\s+", " ", plain).strip(), got.group(1))
    pairs = []
    for heading in re.findall(r"^## (.+)$", md_text, re.M):
        heading = heading.strip()
        anchor = by_text.get(heading) or SECTION_BY_LABEL.get(heading)
        if anchor is None:
            slug = heading_slug(heading)
            anchor = slug if slug in ids else None
        pairs.append((heading, anchor))
    return pairs, ids


def heading_regions(text, name):
    """Where section headings are expected to be addressable. On a dispatch
    that is the <article>; on a topic guide or author archive the headings sit
    outside one, so the whole page counts. 404.html is noindex and unlinked by
    design, so it is left alone for the same reason it is exempt elsewhere."""
    if name in EXCEPTIONS["noindex_allowed"]:
        return []
    start = re.search(r"<article\b", text)
    if start:
        end = text.find("</article>", start.start())
        return [text[start.start(): end if end != -1 else len(text)]]
    if re.search(r'"@type":\s*"(CollectionPage|ProfilePage)"', text):
        return [text]
    return []



def _ld_json_text_global(_html):
    """Every ld+json block's text, whitespace collapsed. Defined at module
    level because two sweeps need it and the first one runs before the
    function-local copy is bound. Added 2026-11-21."""
    return " ".join(
        re.sub(r"\s+", " ", html_unescape(_m.group(1)))
        for _m in re.finditer(
            r"<script[^>]*application/ld\+json[^>]*>(.*?)</script>",
            _html, re.S))


def visible_text(html):
    """The page as a reader sees it: scripts and styles gone, tags stripped,
    whitespace collapsed, punctuation and case folded away. Markup that claims
    something the page does not say is invisible to a reader and contradicts
    the page for an answer engine, so several checks below compare against
    this rather than against the raw file."""
    body = re.sub(r"<script.*?</script>", " ", html, flags=re.S)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
    body = re.sub(r"<[^>]+>", " ", body)
    return folded(html_unescape(body))


def element_contents(html, class_name):
    """Yield the inner HTML of every element carrying class_name.

    Walks tags so a container holding nested elements of the same name,
    such as the <p> children of .article-body, is measured whole rather
    than cut off at the first closing tag.
    """
    opener = re.compile(
        r'<([a-z]+)[^>]*\bclass="[^"]*\b' + re.escape(class_name) + r'\b[^"]*"[^>]*>'
    )
    for match in opener.finditer(html):
        tag = match.group(1)
        depth, pos = 1, match.end()
        token = re.compile(r"<(/?)" + tag + r"\b[^>]*>")
        while depth and pos < len(html):
            nxt = token.search(html, pos)
            if not nxt:
                break
            depth += -1 if nxt.group(1) else 1
            pos = nxt.end()
            if depth == 0:
                yield html[match.end():nxt.start()]
                break


def playbook_steps(html):
    """The numbered steps of the visible <pre id="playbook"> block, in order.
    Returns None when the page has no playbook."""
    match = PLAYBOOK.search(html)
    if not match:
        return None
    raw = html_unescape(re.sub(r"<[^>]+>", "", match.group(1)))
    if "# steps" not in raw:
        return None
    steps = []
    for line in raw.split("# steps", 1)[1].split("\n"):
        numbered = re.match(r"\s*(\d+)\.\s+(.*)$", line)
        if numbered:
            steps.append(numbered.group(2).strip())
        elif steps and line.strip():
            steps[-1] += " " + line.strip()
    return [re.sub(r"\s+", " ", s).strip() for s in steps if s.strip()]



# ---------------------------------------------------------------- discovery
def classify():
    """Split *.html into rendered pages and redirect stubs."""
    rendered, stubs = [], []
    for name in sorted(glob.glob("*.html")):
        text = read(name)
        if 'http-equiv="refresh"' in text.lower() or len(text) < 3000:
            stubs.append(name)
        else:
            rendered.append(name)
    return rendered, stubs


def jsonld(text, name):
    out = []
    for block in re.findall(
        r'<script type="application/ld\+json">(.*?)</script>', text, re.S
    ):
        try:
            out.append(json.loads(block))
        except Exception as exc:  # noqa: BLE001
            fail("jsonld_parse", f"{name}: {exc}")
    return out


def date_days(value):
    """Days since 2026-01-01 for a YYYY-MM-DD string, for comparing recency
    without pulling in a clock. Only differences are ever used."""
    year, month, day = (int(part) for part in value.split("-")[:3])
    return (year - 2026) * 372 + month * 31 + day


def nodes(docs):
    for doc in docs:
        for node in doc.get("@graph", [doc]) if isinstance(doc, dict) else doc:
            if isinstance(node, dict):
                yield node


def expected_url(name):
    return BASE + ("" if name == "index.html" else name)


def served_junk(robots_text):
    """Files in the served commit that are not content, and that nothing blocks.

    Added 2026-12-25, and this is the pass's finding. It exists because
    publish_state() answered its question on 2026-12-19 - the tree is now
    clean and level with origin/main - and answering it exposed a second
    question nobody had asked: not whether what this file certifies is
    published, but whether anything ELSE is.

    90 files were. 89 `.fuse_hidden*` snapshots, 4.02 MB, each one a byte
    copy of an older version of a real page, left behind by the FUSE mount
    when a file was replaced while open; and one `.DS_Store`, which publishes
    the directory listing of the machine that built the site. They were
    committed with everything else and no Disallow rule in any of the 40
    user-agent groups covers them.

    Why it matters is the GEO half rather than the SEO half. Each snapshot
    carries the real page's `<link rel="canonical">`, so a search engine that
    fetched one should consolidate it, and none is in the sitemap or linked
    from anywhere. But each also carries that page's JSON-LD verbatim,
    including `#article`, `#webpage` and `#organization` @id values, served
    from a different URL and holding an older version of every count and date
    on the page. The 11-17 pass spent itself making one entity one @id so a
    consumer could merge on it; a stale duplicate of the document that
    asserts those ids is the same defect arriving from the other direction.

    The check is deliberately not "no junk in the repo". A repository is
    allowed working files: reports, scratch, the tooling itself. What a
    reader-facing site may not have is a tracked file that is neither content
    it publishes nor blocked from crawlers in every group. So this reads the
    same longest-match arithmetic as robots_blocks_own_content (RFC 9309,
    ties to Allow) and asks it of what git says is in the commit.

    A note and not a fail(), for publish_state's reason: whether a file
    belongs in the commit is the owner's call, and a checker that goes red in
    an unattended publishing run is worse than a note read a day late. The
    count is what makes it unmissable, and the fail() is reserved for the
    case where the junk is reachable AND the site is clean, which is the
    state that means a reader can fetch it today.

    Reports its own coverage (12-05, 12-07): a check that read nothing prints
    the same line as a check that passed.
    """
    import subprocess

    def git(*args):
        try:
            out = subprocess.run(("git",) + args, capture_output=True,
                                 text=True, timeout=30)
        except (OSError, subprocess.SubprocessError):
            return None
        return out.stdout if out.returncode == 0 else None

    if git("rev-parse", "--is-inside-work-tree") is None:
        notes.append("served_junk: not a git work tree (or git unavailable), "
                     "so what else the commit publishes was NOT checked")
        return

    listing = git("ls-files")
    if listing is None:
        notes.append("served_junk: git ls-files failed, so what else the "
                     "commit publishes was NOT checked")
        return

    # Infrastructure a static host is expected to serve. Each is here for a
    # stated reason, per the deliberate-exceptions convention in the README.
    #   CNAME, .nojekyll  - GitHub Pages reads both; neither carries content
    #   robots.txt        - is the file doing the blocking
    #   .gitignore        - fetchable on any Pages site and says nothing a
    #                       reader could be misled by
    infra = {"CNAME", ".nojekyll", "robots.txt", ".gitignore"}

    def is_content(p):
        if p in infra:
            return True
        if p.startswith("md/") and p.endswith(".md"):
            return True
        if "/" in p:
            return False          # everything else in a subdirectory
        return p.endswith((".html", ".png", ".svg", ".xml")) or p in (
            "llms.txt", "llms-full.txt")

    rules_by_group = []
    for chunk in re.split(r"(?im)^user-agent:", robots_text or "")[1:]:
        agent = chunk.splitlines()[0].strip()
        rules = []
        for line in chunk.splitlines()[1:]:
            line = line.split("#", 1)[0].strip()
            hit = re.match(r"(?i)^(allow|disallow)\s*:\s*(\S*)$", line)
            if hit:
                rules.append((hit.group(1).lower(), hit.group(2)))
            elif re.match(r"(?i)^(user-agent|sitemap)\s*:", line):
                break
        rules_by_group.append((agent, rules))

    def blocked_everywhere(url_path):
        for agent, rules in rules_by_group:
            best = None
            for kind, value in rules:
                if not value:
                    continue
                if url_path.startswith(value.rstrip("*")):
                    ln = len(value.rstrip("*"))
                    if (best is None or ln > best[1]
                            or (ln == best[1] and kind == "allow")):
                        best = (kind, ln, value)
            if not best or best[0] != "disallow":
                return False, agent
        return True, None

    tracked = [p for p in listing.splitlines() if p.strip()]
    noncontent = [p for p in tracked if not is_content(p)]
    exposed = []
    for p in noncontent:
        ok, agent = blocked_everywhere("/" + p)
        if not ok:
            exposed.append((p, agent))

    notes.append(
        "served_junk: %d tracked files, %d of them not content this site "
        "publishes, read against %d user-agent groups by longest match; "
        "%d reachable" % (len(tracked), len(noncontent),
                          len(rules_by_group), len(exposed))
    )
    if not exposed:
        return

    shapes = {}
    for p, agent in exposed:
        key = re.sub(r"[0-9a-f]{6,}", "*", p.rsplit("/", 1)[-1])
        shapes.setdefault(key, []).append(p)
    summary = ", ".join("%s (%d)" % (k, len(v))
                        for k, v in sorted(shapes.items(),
                                           key=lambda kv: -len(kv[1]))[:6])
    notes.append(
        "served_junk: %d tracked files are fetchable and blocked by no "
        "user-agent group: %s. They are not in the sitemap and nothing links "
        "them, but they are served. Either remove them from the commit or "
        "Disallow them in every group." % (len(exposed), summary)
    )

    # Red only when a reader can fetch them today: the commit is what is
    # served, so a clean tree means these are live.
    status = git("status", "--porcelain")
    if status is not None and not status.strip():
        fail("served_junk_live",
             "%d tracked non-content files are reachable on the live site "
             "(the work tree is clean, so the commit is what is served): %s"
             % (len(exposed), summary))


# ------------------------------------------------------------------- checks
def main():
    quiet = "--quiet" in sys.argv
    if not os.path.exists("sitemap.xml"):
        print("seo-check: run me from the repository root", file=sys.stderr)
        return 2

    rendered, stubs = classify()
    stub_target = {}
    for name in stubs:
        hit = re.search(r'url=https://blog\.dugong\.live/([^"\']+)', read(name))
        if hit:
            stub_target[name] = hit.group(1)
    docs = {n: jsonld(read(n), n) for n in rendered}
    titles, descs = defaultdict(list), defaultdict(list)
    date_modified = {}
    posts = []
    # considered, fired - counted, never inferred from a PASS line
    # [0] pairings evaluated, [1] under the floor, [2] skipped for an
    # unreadable surface, [3] skipped for a gradient fill, [4] skipped
    # because the rule declares a cascade keyword and so no new ink.
    # Added 2026-12-08: the note used to print [0] alone and call it
    # "considered", which reads as coverage and was not.
    _pill_seen = [0, 0, 0, 0, 0]
    _pill_unread = {}

    for name in rendered:
        text = read(name)
        page_nodes = list(nodes(docs[name]))

        if len(re.findall(r"<h1\b", text)) != 1:
            fail("h1_count", name)

        # Every colour this site paints text in has to clear WCAG AA against
        # every surface it can land on, and the surfaces include a lime glow
        # no token names. See CONTRAST_FLOOR above for what was found and why
        # no sweep had reported it.
        tokens = root_tokens(text)

        # A form control's boundary has to be visible: WCAG 1.4.11, 3:1.
        # See CONTROL_CONTRAST_FLOOR above for what was found and what is
        # deliberately not in scope.
        sheet = "".join(re.findall(r"<style[^>]*>(.*?)</style>", text, re.S))
        for selector, body in re.findall(r"([^{}]+)\{([^{}]*)\}", sheet):
            if not CONTROL_SELECTOR.search(selector):
                continue
            edge = re.search(r"border(?:-color)?:\s*([^;}]+)", body)
            if not edge:
                continue
            words = edge.group(1).strip()
            paint = re.sub(r"^\s*[\d.]+(?:px|em|rem)\s+\w+\s+", "", words)
            fill = re.search(r"background(?:-color)?:\s*([^;}]+)", body)
            surface = _flat_rgb(fill.group(1) if fill else "", tokens)
            if surface is None:
                surface = hex_rgb(tokens.get("--surface")) or (255, 255, 255)
            line = _flat_rgb(paint, tokens, over=surface)
            if line is None or paint.strip() in ("none", "transparent"):
                continue
            edge_ratio = contrast_ratio(line, surface)
            if edge_ratio < CONTROL_CONTRAST_FLOOR:
                fail(
                    "control_border_contrast",
                    "%s: %s has border %s, which is %.2f:1 against its own "
                    "background, under the %s:1 floor"
                    % (name, selector.strip(), paint, edge_ratio,
                       CONTROL_CONTRAST_FLOOR),
                )
        surfaces = [(label, hex_rgb(tokens[label])) for label in SURFACE_TOKENS
                    if label in tokens]
        surfaces.append(("the lime glow floor", SURFACE_GLOW_FLOOR))
        for token in TEXT_TOKENS:
            ink = hex_rgb(tokens.get(token))
            if ink is None:
                continue
            for label, surface in surfaces:
                if surface is None:
                    continue
                got_ratio = contrast_ratio(ink, surface)
                if got_ratio < CONTRAST_FLOOR:
                    fail(
                        "text_token_contrast",
                        "%s: %s is %s, which is %.2f:1 against %s %s, under "
                        "the %s:1 floor"
                        % (name, token, tokens[token], got_ratio, label,
                           "#%02x%02x%02x" % surface, CONTRAST_FLOOR),
                    )

        # A rule that declares both a background and a colour states a
        # pairing the page really paints, so it can be checked without the
        # cross-product above. The background may be translucent, in which
        # case the pill is only as light as whatever is behind it, and the
        # label's contrast is a property of the page rather than of the
        # stylesheet. Added 2026-12-07 (QA pass): `.tag-research` was
        # --lime-deep on a .22-alpha lime pill and `.tag-essay` was --green on
        # a .12-alpha green pill, both 12px, and over the card art on a guide
        # hero at 390px they painted 4.37:1 and 4.08:1. At 1280 the same two
        # rules clear the floor, which is why a desktop sweep reported the
        # site clean; and the pages carrying them sat inside a closed
        # <details>, which is why a rendered sweep did too.
        for selector, body in re.findall(r"([^{}]+)\{([^{}]*)\}", sheet):
            fill = re.search(r"(?:^|;)\s*background(?:-color)?:\s*([^;}]+)", body)
            ink_decl = re.search(r"(?:^|;)\s*color:\s*([^;}]+)", body)
            if not fill or not ink_decl:
                continue
            bases = [("the paper", hex_rgb(tokens.get("--bg"))),
                     ("a white card", hex_rgb(tokens.get("--surface")))]
            # The card art floor is a surface only card furniture reaches. A
            # tag pill rides on the card art; `.article-body code` and the
            # callout fills sit in running prose on paper or on a white card
            # and never touch it, and both clear the floor on those two
            # (5.13:1 and 5.47:1), so pairing them with the art floor would be
            # the same cross-product error this check exists to avoid.
            if PILL_ON_ART.search(selector):
                bases.append(("the card art floor", SURFACE_ART_FLOOR))
            for label, base in bases:
                if base is None:
                    _pill_seen[2] += 1
                    continue
                # `none` and `transparent` are not unreadable: they mean the
                # label sits on whatever is behind this rule, which is the
                # surface already being iterated. Added 2026-12-08, worth 248
                # pairings that were being skipped as unparseable.
                _fill_value = fill.group(1).strip()
                if re.fullmatch(r"(?:none|transparent)\s*(?:!\s*important)?",
                                _fill_value, re.I):
                    pill = base
                else:
                    pill = _flat_rgb(_fill_value, tokens, over=base)
                if pill is None:
                    # A gradient cannot be flattened to one colour, so it is
                    # named rather than skipped: this is the surface axe files
                    # as `incomplete`, and the 444-run --text-faint defect of
                    # 12-05 sat behind exactly this silence.
                    _pill_unread.setdefault(_fill_value[:70], set()).add(name)
                    _pill_seen[3] += 1
                    continue
                _ink_value = ink_decl.group(1).strip()
                # `inherit`, `currentColor` and the other cascade keywords
                # declare no new ink: the rule takes its parent's colour, and
                # the rule that sets that colour is the one with a pairing to
                # check. This parser resolves one `var()` hop and no cascade,
                # by design, so these are counted as declaring no pairing
                # rather than failed. Added 2026-12-08 after the first version
                # of this edit failed `.article-body pre code`, which is
                # `background: none; color: inherit` on 113 pages and correct.
                if re.fullmatch(r"(?:inherit|currentcolor|unset|initial|revert"
                                r"|revert-layer)\s*(?:!\s*important)?",
                                _ink_value, re.I):
                    _pill_unread.setdefault("color: " + _ink_value[:60],
                                            set()).add(name)
                    _pill_seen[4] += 1
                    continue
                ink = _flat_rgb(_ink_value, tokens, over=pill)
                if ink is None:
                    # Not a cascade keyword and not parseable, so it is a
                    # declaration form this parser has never seen. It must not
                    # pass in silence: that is how 992 !important pairings went
                    # unread until an AST probe counted the skips.
                    fail("pill_label_colour_unreadable",
                         "%s: %s declares color: %s, which the contrast "
                         "parser cannot read, so its label was never checked"
                         % (name, selector.strip()[:60], _ink_value[:40]))
                    continue
                _pill_seen[0] += 1
                pill_ratio = contrast_ratio(ink, pill)
                if pill_ratio < CONTRAST_FLOOR:
                    _pill_seen[1] += 1
                    fail(
                        "pill_label_contrast",
                        "%s: %s paints %s on %s, which over %s is %.2f:1, "
                        "under the %s:1 floor"
                        % (name, selector.strip()[:60], ink_decl.group(1).strip(),
                           fill.group(1).strip(), label, pill_ratio,
                           CONTRAST_FLOOR),
                    )

        # A -webkit-line-clamp cuts the dek at a fixed number of lines and drops
        # the rest. On 2026-11-17 the clamp was 5 (8 on tall and wide cards) and
        # 19 deks across 11 pages needed 6 to 8 lines, so each lost the closing
        # clause the card exists to sell, and the WCAG 1.4.12 text-spacing
        # override cut 281 of them. Measured in Chromium over all 5,597 deks on
        # the site: 8 lines is the most any dek needs rendered plain and 11 the
        # most under the override, and the clamp costs 314px of height across
        # all 109 pages at 12. Anything below 12 can truncate, so anything below
        # 12 is a failure rather than a smaller clamp.
        for value in re.findall(r"-webkit-line-clamp:\s*(\d+)", text):
            if int(value) < CLAMP_MIN:
                fail("card_dek_clamp_too_low", f"{name}: -webkit-line-clamp: {value}")

        # The base .article-body pre rule carried overflow-x: auto and the
        # initial white-space: pre. On 2026-11-17 six playbooks ran 588px wide
        # against a 580px content box, which made each one a horizontally
        # scrollable region that no keyboard user can reach (WCAG 2.1.1) and
        # whose last 8px of text only a mouse drag revealed. The <=820px rule
        # has wrapped these blocks since they were written; the base rule has to
        # wrap them too, or the next long line reopens the same hole in silence.
        base_pre = re.search(r"\.article-body pre \{([^}]*)\}", text)
        if base_pre and "white-space: pre-wrap" not in base_pre.group(1):
            fail("pre_does_not_wrap", name)

        # .article-title carried no overflow-wrap, so a long word in a headline
        # had nothing to break on. On 2026-11-18 "personalization" plus the
        # WCAG 1.4.12 letter-spacing override rendered 330px wide in a 320px
        # viewport and pushed the whole page 10px sideways. The site already
        # writes overflow-wrap 588 times elsewhere; the headline rule is the
        # one place it was missing, and the defect is one long headline away
        # at any time. Same shape as pre_does_not_wrap added 2026-11-17.
        base_title = re.search(r"\.article-title \{([^}]*)\}", text)
        if base_title and "overflow-wrap" not in base_title.group(1):
            fail("article_title_does_not_wrap", name)

        # Exactly one main landmark per rendered page. Added 2026-11-18:
        # 404.html carried no landmark of any kind, no header, no nav, no main
        # and no footer, while the other 109 pages carry all four. That is the
        # third time 404.html has shipped without something every other page
        # has: :focus-visible on 11-02 and prefers-reduced-motion on 11-04.
        n_main = len(re.findall(r'<main\b|role="main"', text))
        n_main -= len(re.findall(r'<main\b[^>]*role="main"', text))
        if n_main != 1:
            fail("main_landmark_count", f"{name}: {n_main}")

        # No banner and no contentinfo inside the main landmark. Added
        # 2026-11-19: index.html wrapped its whole document, header and
        # footer included, in <div class="view" role="main">, so main on the
        # most-crawled page of the site contained the entire page and carried
        # no information, and the nav and the footer were announced as main
        # content. axe reported it as landmark-banner-is-top-level and
        # landmark-contentinfo-is-top-level, the only two automated a11y
        # violations left anywhere on the site, and it had stood since at
        # least 11-18. The landmark is now a <main> holding only the content
        # sections. Page-wise rather than site-wise for the same reason
        # main_landmark_count is: the page that got this wrong is the one
        # page nothing else writes.
        _main = re.search(r'<main\b[^>]*>|<[a-z]+[^>]*role="main"[^>]*>', text)
        if _main:
            _tag = re.match(r"<([a-z]+)", _main.group(0)).group(1)
            _depth, _end = 0, None
            for _m in re.finditer(r"<(/?)" + _tag + r"\b[^>]*>", text[_main.start():]):
                _depth += -1 if _m.group(1) else 1
                if _depth == 0:
                    _end = _main.start() + _m.start()
                    break
            _inside = text[_main.end():_end] if _end else text[_main.end():]
            for _land, _why in (("header", "banner"), ("footer", "contentinfo")):
                if re.search(r"<" + _land + r"\b", _inside):
                    fail("landmark_inside_main", f"{name}: <{_land}> ({_why})")

        # Truncation that hides text the reader cannot get back. Added
        # 2026-11-19: .pb-node-sub carried white-space: nowrap with
        # overflow: hidden and text-overflow: ellipsis, which cut 112px of
        # "type, vendor, weight, tags, title pattern" at 320px plain and
        # 181px of it at 1280 under the WCAG 1.4.12 text-spacing override, on
        # a line that renders in full at 1280 without the override. Content
        # the reader loses by setting their own spacing is exactly what
        # 1.4.12 forbids, and an ellipsis is an affordance only where there
        # is some other way to read the text. There was none here. Same shape
        # as pre_does_not_wrap on 11-17 and article_title_does_not_wrap on
        # 11-18, and the same remedy: let it wrap.
        for _sel, _body in re.findall(
                r"([^{}\n]+)\{([^{}]*text-overflow:\s*ellipsis[^{}]*)\}", text):
            _sel = _sel.strip()
            if _sel in EXCEPTIONS["ellipsis_ok"]:
                continue
            fail("text_truncated_by_ellipsis", f"{name}: {_sel}")

        # A fractional opacity on a container scales the alpha of every text
        # run inside it, so it silently moves that text's contrast ratio.
        # Added 2026-11-18: .pb-node.muted { opacity: 0.72 } put two text runs
        # in the homepage's DISPATCH OF THE WEEK card at 2.78 and 3.02 against
        # the 4.5 AA needs, and no opacity below 0.98 would have kept them
        # above it, so dimming by opacity was the wrong tool rather than the
        # wrong value. Muting is expressed with background and border instead.
        # Rules inside @keyframes are exempt: an animation on a decorative
        # element is not a standing contrast claim.
        _no_frames = re.sub(r"@keyframes[^{]*\{(?:[^{}]|\{[^{}]*\})*\}", "", text)
        for _sel, _body in re.findall(r"([^{}\n]+)\{([^{}]*opacity:\s*0?\.\d+[^{}]*)\}",
                                      _no_frames):
            _sel = _sel.strip()
            if _sel in EXCEPTIONS["fractional_opacity_ok"]:
                continue
            # A ::before or ::after whose content is the empty string renders
            # no text, so its opacity cannot move any contrast ratio. This is
            # scoping the check to its subject, not relaxing it: a pseudo
            # element with real content in it is still read.
            if re.search(r"::(?:before|after)$", _sel) and re.search(
                    r'content:\s*(?:""|\'\')\s*;', _body):
                continue
            fail("fractional_opacity_on_container",
                 f"{name}: {_sel} {{{_body.strip()}}}")

        # Every aria-labelledby resolves on its own page. Added 2026-11-18
        # after the pass that added the names below first wrote
        # aria-labelledby="related-heading" onto ten pages whose section-head
        # already carried its own h2 id, leaving ten dangling references, which
        # is worse for a screen reader than the unnamed section it replaced.
        _ids = set(re.findall(r'\bid="([^"]+)"', text))
        for _ref in re.findall(r'aria-labelledby="([^"]+)"', text):
            for _tok in _ref.split():
                if _tok not in _ids:
                    fail("aria_labelledby_unresolved", f"{name}: {_tok}")

        # Every <section> outside an <article> carries an accessible name, so
        # it is a region a screen reader can reach and name. Added 2026-11-18:
        # <section class="related"> on 107 pages, <section class="topics"> on
        # the 8 guides and <section class="cta-band"> on 35 pages had none,
        # while <section class="faq"> directly above the first of them has
        # carried aria-labelledby since it was written. 536 nodes of content
        # sat in no region at all. The node exists, the edge does not, the same
        # shape as the FAQPage before 10-18 and the 660 ListItem entries
        # before 11-04.
        if name not in EXCEPTIONS["section_name_exempt"]:
            _depth = 0
            for _m in re.finditer(r"<(/?)(article|section)\b([^>]*)>", text):
                _close, _tag, _attrs = _m.group(1), _m.group(2), _m.group(3)
                if _tag == "article":
                    _depth += -1 if _close else 1
                    continue
                if _close or _depth > 0:
                    continue
                if "aria-label" not in _attrs:
                    _cls = re.search(r'class="([^"]*)"', _attrs)
                    fail("section_without_accessible_name",
                         f"{name}: <section class=\"{_cls.group(1) if _cls else ''}\">")

        canon = re.search(r'<link rel="canonical" href="([^"]+)"', text)
        ogurl = re.search(r'<meta property="og:url" content="([^"]+)"', text)
        want = expected_url(name)
        if not canon or canon.group(1) != want:
            fail("canonical", f"{name}: {canon.group(1) if canon else 'missing'}")
        if not ogurl or ogurl.group(1) != want:
            fail("og_url", f"{name}: {ogurl.group(1) if ogurl else 'missing'}")

        title = re.search(r"<title>(.*?)</title>", text, re.S)
        if not title:
            fail("title_missing", name)
        else:
            value = title.group(1).strip()
            titles[value].append(name)
            if len(value) > TITLE_MAX:
                fail("title_too_long", f"{name}: {len(value)} chars > {TITLE_MAX}")

        desc = re.search(r'<meta name="description" content="([^"]*)"', text)
        if not desc:
            fail("desc_missing", name)
        else:
            value = desc.group(1)
            descs[value].append(name)
            if not DESC_MIN <= len(value) <= DESC_MAX:
                fail(
                    "desc_length",
                    f"{name}: {len(value)} chars, want {DESC_MIN}-{DESC_MAX}",
                )
            if name not in EXCEPTIONS["desc_channel_mismatch"]:
                for prop, pattern in (
                    ("og:description", r'<meta property="og:description" content="([^"]*)"'),
                    ("twitter:description", r'<meta name="twitter:description" content="([^"]*)"'),
                ):
                    other = re.search(pattern, text)
                    if other and other.group(1) != value:
                        fail("desc_channel_mismatch", f"{name}: {prop} differs")

        ids = re.findall(r'\sid="([^"]+)"', text)
        for dup in {i for i in ids if ids.count(i) > 1}:
            fail("duplicate_id", f"{name}: #{dup}")

        # Every section heading a reader can see is a place an answer engine, a
        # search result jump link or another dispatch may want to point at, and
        # a heading with no id cannot be pointed at. The slug is the heading's
        # own words under the `h-` convention the question index has used since
        # it was written, so the anchor stays derivable from the visible text
        # instead of being a number that means nothing. A `-2` suffix is
        # allowed because two sections on one page may share a headline.
        for region in heading_regions(text, name):
            for attrs, inner in re.findall(r"<h2([^>]*)>(.*?)</h2>", region, re.S):
                klass = re.search(r'class="([^"]*)"', attrs)
                if klass and set(klass.group(1).split()) & NON_SECTION_H2:
                    continue
                got = re.search(r'id="([^"]+)"', attrs)
                want = heading_slug(inner)
                label = re.sub(r"<[^>]+>", "", inner).strip()[:52]
                if not got:
                    fail("heading_without_id", f"{name}: '{label}'")
                elif got.group(1) != want and not re.fullmatch(
                    re.escape(want) + r"-\d+", got.group(1)
                ):
                    fail(
                        "heading_id_not_slug",
                        f"{name}: '{label}' carries #{got.group(1)}, want #{want}",
                    )

        if re.search(r'name="robots" content="[^"]*noindex', text):
            if name not in EXCEPTIONS["noindex_allowed"]:
                fail("unexpected_noindex", name)

        if "�" in text:
            fail("mojibake", name)
        for dash in ("—", "–"):
            if dash in text:
                fail("em_or_en_dash", name)
                break

        if text.count("<style") != text.count("</style>"):
            fail("style_tag_balance", name)

        # A link the reader cannot see is a link the reader cannot click.
        # .article-dek had no anchor rule, so 15 editorial links across 11
        # pages rendered in the dek's own colour with no underline.
        style = re.search(r"<style>(.*?)</style>", text, re.S)
        css = style.group(1) if style else ""
        for container in ("article-dek", "article-body", "card-dek"):
            linked = sum(
                len(re.findall(r"<a ", chunk))
                for chunk in element_contents(text, container)
            )
            if linked and f".{container} a" not in css:
                fail(
                    "unstyled_link_container",
                    f"{name}: {linked} link(s) in .{container} with no "
                    f"'.{container} a' rule",
                )

        # Any page that declares a dateModified must agree with its sitemap
        # lastmod, not only the dispatches. The 2026-10-17 drift was on a
        # ProfilePage and two CollectionPages, which an Article-only sweep
        # would have walked straight past.
        for node in page_nodes:
            if node.get("dateModified") and name not in date_modified:
                date_modified[name] = node["dateModified"][:10]

        # structured data integrity
        for node in page_nodes:
            kind = node.get("@type")
            if kind in ("BlogPosting", "Article"):
                posts.append(name)
                for required in (
                    "headline", "description", "datePublished", "dateModified",
                    "author", "publisher", "image", "inLanguage",
                    "isAccessibleForFree", "about",
                ):
                    if not node.get(required):
                        fail("blogposting_field", f"{name}: missing {required}")
                about = node.get("about") or []
                for thing in about if isinstance(about, list) else [about]:
                    same = thing.get("sameAs")
                    label = thing.get("name", "?")
                    if isinstance(same, str):
                        fail(
                            "entity_no_wikidata",
                            f"{name}: '{label}' has only {same}",
                        )
                    elif isinstance(same, list):
                        wiki_only = label in EXCEPTIONS["wikidata_only_entity"]
                        has_wiki = any(
                            "en.wikipedia.org/wiki/" in u for u in same
                        )
                        if not has_wiki and not wiki_only:
                            fail("entity_no_wikipedia", f"{name}: '{label}'")
                        if has_wiki and wiki_only:
                            fail(
                                "entity_wikipedia_unexpected",
                                f"{name}: '{label}' is documented as "
                                "Wikidata-only but carries a Wikipedia URL",
                            )
                        if not any("wikidata.org/wiki/Q" in u for u in same):
                            fail("entity_no_wikidata", f"{name}: '{label}'")
                    else:
                        fail("entity_no_sameas", f"{name}: '{label}'")
                authors = node.get("author") or []
                for person in authors if isinstance(authors, list) else [authors]:
                    if not isinstance(person, dict):
                        continue
                    who = person.get("name", "?")
                    if not person.get("url"):
                        fail("author_without_url", f"{name}: '{who}'")
                    if not person.get("@id"):
                        fail("author_without_id", f"{name}: '{who}'")
            elif kind == "CollectionPage":
                about = node.get("about") or []
                about = about if isinstance(about, list) else [about]
                if not any(
                    isinstance(t, dict) and t.get("sameAs") for t in about
                ):
                    fail("collection_about_ungrounded", name)
            elif kind == "FAQPage":
                entities = node.get("mainEntity") or []
                if not entities:
                    fail("faq_empty", name)
                for question in entities:
                    if question.get("@type") != "Question" or not question.get("name"):
                        fail("faq_question", name)
                    answer = question.get("acceptedAnswer") or {}
                    if answer.get("@type") != "Answer" or not answer.get("text"):
                        fail("faq_answer", f"{name}: {question.get('name', '?')[:48]}")
            elif kind == "HowTo":
                steps = node.get("step") or []
                if not steps:
                    fail("howto_no_steps", name)
                for step in steps:
                    if step.get("@type") not in ("HowToStep", "HowToSection"):
                        fail("howto_step_type", name)
                    if not step.get("name"):
                        fail("howto_step_name", name)
                # The markup must describe the procedure the reader is shown.
                # On 2026-10-18 all 82 HowTo blocks were paraphrases of the
                # visible playbook: 474 of 572 step texts appeared nowhere on
                # the page and 6 pages claimed a seventh step that did not
                # exist. See the three checks below.
                visible = playbook_steps(text)
                if visible is None:
                    fail("howto_without_playbook", name)
                else:
                    if len(steps) != len(visible):
                        fail(
                            "howto_step_count",
                            f"{name}: markup {len(steps)} steps, page shows {len(visible)}",
                        )
                    page_text = visible_text(text)
                    for step in steps:
                        for field in ("text", "name"):
                            value = step.get(field) or ""
                            if value and folded(value) not in page_text:
                                fail(
                                    f"howto_step_{field}_not_visible",
                                    f"{name}: {value[:56]}",
                                )
            elif kind in ("BreadcrumbList", "ItemList"):
                items = node.get("itemListElement") or []
                positions = [i.get("position") for i in items]
                if positions != list(range(1, len(items) + 1)):
                    fail(
                        "itemlist_positions",
                        f"{name} ({kind}): {len(items)} items, positions not 1..n",
                    )

            # Every node in a @graph needs an @id, or nothing can point at it.
            # Until 2026-10-18 the FAQPage and BreadcrumbList nodes had none,
            # so the blocks sat in the same array as the article asserting no
            # relationship to it.
            if kind in GRAPH_NODE_TYPES and "@id" not in node:
                fail("node_without_id", f"{name}: {kind}")

        # An article, its how-to and its FAQ sitting in one @graph array
        # asserts no relationship between them; adjacency is not an edge.
        # The article has to say which blocks are part of it.
        article = next(
            (n for n in page_nodes if n.get("@type") in ("BlogPosting", "Article")),
            None,
        )
        if article is not None:
            want = [
                n["@id"]
                for n in page_nodes
                if n.get("@type") in ("HowTo", "FAQPage") and "@id" in n
            ]
            have = [
                p.get("@id")
                for p in (article.get("hasPart") or [])
                if isinstance(p, dict)
            ]
            for part in want:
                if part not in have:
                    fail("article_haspart", f"{name}: does not claim {part.split('#')[-1]}")

        # The same lesson one level up: a Blog and a WebSite sitting in one
        # graph assert no relationship either. Added 2026-12-14.
        #
        # The 12-08 and 12-09 reports both carried "#website is absent from 12
        # of the 126 rendered pages" as the largest structural gap in the
        # graph. Auditing the Blog nodes to write this check found the reports
        # had understated it. All 125 rendered pages that carry a graph write
        # a #blog node, and not one of them said the Blog was part of the
        # site - not the 113 dispatches, which reference #website from their
        # WebPage node and leave #blog dangling, and not index.html, where
        # #blog and #website are defined side by side in a single graph. A
        # crawler reading one topic guide in isolation saw no WebSite at all.
        #
        # The second check is the one a publishing run breaks. The throwaway
        # builder retypes each <head> from a literal, so a fix applied to all
        # 125 heads is correct on all 125 and absent from tomorrow's dispatch,
        # and a head that lost the nesting looks exactly like a head that
        # never had it. That is the 11-29 lesson; this is its guard.
        if name not in EXCEPTIONS["website_edge_exempt"]:
            _site_id = BASE + "#website"
            _stack, _blogs, _names_site = list(page_nodes), [], False
            while _stack:
                _o = _stack.pop()
                if isinstance(_o, dict):
                    if _o.get("@type") == "Blog":
                        _blogs.append(_o)
                    if _o.get("@id") == _site_id:
                        _names_site = True
                    _stack.extend(list(_o.values()))
                elif isinstance(_o, list):
                    _stack.extend(list(_o))
            if not _names_site:
                fail("website_node_absent",
                     f"{name}: graph never names {_site_id}")
            for _blog in _blogs:
                _part = _blog.get("isPartOf")
                _part = _part if isinstance(_part, dict) else {}
                if _part.get("@id") != _site_id:
                    fail("blog_not_in_website",
                         f"{name}: {_blog.get('@id', 'a Blog node')} does not "
                         f"say it is part of the site")

    posts = sorted(set(posts))

    for value, owners in titles.items():
        if len(owners) > 1:
            fail("duplicate_title", f"{owners}: {value[:60]}")
    for value, owners in descs.items():
        if len(owners) > 1:
            fail("duplicate_description", f"{owners}: {value[:60]}")

    # ------------------------------------------------------------- linkage
    on_disk = set(os.listdir("."))
    if os.path.isdir("md"):
        on_disk |= {"md/" + f for f in os.listdir("md")}
    page_ids = {n: set(re.findall(r'\sid="([^"]+)"', read(n))) for n in rendered}

    for name in rendered + stubs:
        text = read(name)
        local_ids = set(re.findall(r'\sid="([^"]+)"', text))
        for href in re.findall(r'href="([^"]+)"', text):
            if href.startswith(("http", "mailto:", "tel:", "//", "data:")):
                continue
            if href.startswith("#"):
                if href[1:] and href[1:] not in local_ids:
                    fail("broken_anchor", f"{name}: {href}")
                continue
            target = href.split("#")[0].split("?")[0].lstrip("/")
            if not target:
                continue
            if target not in on_disk and not os.path.exists(target):
                fail("broken_link", f"{name}: {href}")
                continue
            frag = href.split("#")[1] if "#" in href else ""
            if frag and target in page_ids and frag not in page_ids[target]:
                fail("broken_cross_anchor", f"{name}: {href}")

    inbound = defaultdict(int)
    for name in rendered + stubs:
        for href in set(re.findall(r'href="/?([a-z0-9\-]+\.html)[\"#]', read(name))):
            if href != name:
                inbound[href] += 1
    for name in rendered:
        if inbound[name] == 0 and name not in EXCEPTIONS["orphan_allowed"]:
            fail("orphan_page", name)

    # ------------------------------------------------------------- sitemap
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    root = ET.parse("sitemap.xml").getroot()
    locs, lastmod = [], {}
    for entry in root.findall("s:url", ns):
        loc = entry.find("s:loc", ns).text
        locs.append(loc)
        node = entry.find("s:lastmod", ns)
        if node is not None:
            lastmod[loc] = node.text
    if len(locs) != len(set(locs)):
        fail("sitemap_duplicate", f"{len(locs) - len(set(locs))} duplicate loc(s)")
    listed = set()
    for loc in locs:
        rel = loc.replace(BASE, "") or "index.html"
        listed.add(rel)
        if rel not in on_disk:
            fail("sitemap_ghost", loc)
        if rel in stubs:
            fail("sitemap_lists_stub", loc)
    notes.append("%d background+colour rule pairings considered for "
                 "pill_label_contrast, %d under the floor"
                 % (_pill_seen[0], _pill_seen[1]))
    # Count what the check read; do not infer it from PASS. The standing rule
    # since 2026-12-05, applied here to the pairings this check cannot
    # evaluate rather than to the pages it cannot parse. Each cause is counted
    # on its own: one number covering two causes is the defect this file calls
    # "the number in the prose is the one nobody recounts".
    if any(_pill_seen[2:]):
        notes.append(
            "%d pairings were not evaluated for pill_label_contrast: %d with a "
            "gradient fill that cannot be flattened to one colour, %d whose "
            "rule declares a cascade keyword and so no new ink of its own, %d "
            "with an unreadable surface%s"
            % (sum(_pill_seen[2:]), _pill_seen[3], _pill_seen[4],
               _pill_seen[2],
               ("; " + ", ".join(
                   "%s on %d pages" % (decl, len(pages))
                   for decl, pages in sorted(_pill_unread.items())))
               if _pill_unread else ""))

    for name in rendered:
        if name not in listed and name not in EXCEPTIONS["sitemap_exempt"]:
            fail("sitemap_missing", name)
    for name, declared in date_modified.items():
        if name in EXCEPTIONS["lastmod_vs_datemodified"]:
            continue
        hint = lastmod.get(expected_url(name))
        if hint and hint[:10] != declared:
            fail(
                "lastmod_vs_datemodified",
                f"{name}: sitemap says {hint}, page says {declared}",
            )
    for name in rendered:
        if name in EXCEPTIONS["sitemap_exempt"]:
            continue
        if expected_url(name) in lastmod and name not in date_modified:
            notes.append(f"{name} is in the sitemap with a lastmod but declares "
                         f"no dateModified of its own")

    # ---------------------------------------------------------------- feed
    feed = ET.parse("feed.xml").getroot()
    items = feed.findall(".//item")
    if len(items) != len(posts):
        fail("feed_count", f"feed has {len(items)} items, site has {len(posts)} posts")
    for item in items:
        link = item.find("link")
        rel = (link.text or "").replace(BASE, "") if link is not None else ""
        if rel not in on_disk:
            fail("feed_ghost", link.text if link is not None else "<no link>")

    # ------------------------------------------- feed and head field claims
    # Added 2026-12-17. Found by inventorying every head-level meta/link
    # channel and every feed/sitemap element against this file's own source,
    # which is the 12-16 "dump the inventory, do not count the field you
    # already know about" rule applied one level out from the graph.
    #
    # The feed states the article's name, its author, its section and its
    # identity, and seo-check.py named none of those four anywhere: `guid`,
    # `dc:creator` and `category` appeared in this file zero times, and the
    # item `title` only as part of the channel-level title. The feed is
    # documented here (11-20) as the one rendition that is written rather
    # than copied, so it is the one that can drift on its own, and these are
    # the four fields of it that nothing read.
    #
    # What that cost: on `how-to-handle-return-to-sender-orders-on-shopify`
    # the feed item's title was the page's <title> minus the ` | Dugong`
    # suffix, a 48-character form, while the h1, og:title, twitter:title,
    # WebPage.name, BlogPosting.headline and the md twin's `# ` line all
    # carried the full 84-character headline. That is the 10-25 defect
    # exactly - a list built from <title> rather than from the headline, the
    # one 404.html shipped - in the one rendition a reader subscribes to.
    # It survived because <title> and headline are the same string on the 55
    # dispatches whose headline fits under the 60-character cap, so more than
    # half the corpus agrees with either source and no sample would show it.
    _DC = "{http://purl.org/dc/elements/1.1/}creator"

    def _feed_article(rel):
        for _n in nodes(docs.get(rel, [])):
            if _n.get("@type") == "BlogPosting":
                return _n
        return None

    def _feed_author_name(rel, article):
        _a = article.get("author")
        if isinstance(_a, dict):
            if _a.get("name"):
                return _a["name"]
            _ref = _a.get("@id")
            for _n in nodes(docs.get(rel, [])):
                if _n.get("@id") == _ref and _n.get("name"):
                    return _n["name"]
        return None

    _feed_read = [0, 0, 0, 0]
    for item in items:
        _link = item.find("link")
        _rel = (_link.text or "").replace(BASE, "") if _link is not None else ""
        if _rel not in on_disk:
            continue
        _title = item.find("title")
        _title = (_title.text or "").strip() if _title is not None else ""
        _guid = item.find("guid")
        _guid = (_guid.text or "").strip() if _guid is not None else None
        _creator = item.find(_DC)
        _creator = (_creator.text or "").strip() if _creator is not None else None
        _category = item.find("category")
        _category = (_category.text or "").strip() if _category is not None else None

        # The identity half. `guid isPermaLink="true"` says this string is the
        # item's address, so an item whose guid is not its own link publishes
        # two addresses for one article and an aggregator may file it twice.
        if _guid is None:
            fail("feed_guid_missing", f"{_rel}: feed item carries no guid")
        else:
            _feed_read[0] += 1
            if _guid != (_link.text or "").strip():
                fail("feed_guid_not_link",
                     f"{_rel}: guid {_guid} against link {(_link.text or '').strip()}")

        # The site-name suffix belongs to the browser tab and never to a
        # headline rendered anywhere else, which is the 10-25 rule. Checked
        # ahead of the headline comparison because it names the cause rather
        # than the symptom when a writer has read <title> instead.
        if _title.endswith(TITLE_SUFFIX):
            fail("feed_title_site_suffix",
                 f"{_rel}: feed item title ends in the site-name suffix, so it "
                 f"was built from <title> rather than from the headline: {_title!r}")

        _article = _feed_article(_rel)
        if _article is None:
            continue
        _headline = _article.get("headline")
        if _headline is not None:
            _feed_read[1] += 1
            if _title != _headline:
                fail("feed_title_not_headline",
                     f"{_rel}: feed title {_title!r} against headline {_headline!r}")

        _want_author = _feed_author_name(_rel, _article)
        if _want_author is not None:
            if _creator is None:
                fail("feed_creator_missing",
                     f"{_rel}: feed item names no dc:creator, while the page's "
                     f"article is by {_want_author}")
            else:
                _feed_read[2] += 1
                if _creator != _want_author:
                    fail("feed_creator_not_author",
                         f"{_rel}: dc:creator {_creator!r} against the article's "
                         f"author {_want_author!r}")

        _want_section = _article.get("articleSection")
        if isinstance(_want_section, list):
            _want_section = _want_section[0] if _want_section else None
        if _want_section is not None and _category is not None:
            _feed_read[3] += 1
            if _category != _want_section:
                fail("feed_category_not_section",
                     f"{_rel}: feed category {_category!r} against articleSection "
                     f"{_want_section!r}")

    notes.append(
        "feed item claims: %d guids, %d titles, %d dc:creator and %d category "
        "values read against the page's own graph" % tuple(_feed_read))

    # The feed states the site's language a fifth time, beside og:locale, the
    # html lang attribute and every inLanguage in the graph, which 11-29 pinned
    # to each other and which this one was not part of. It is read by its
    # primary subtag only: RSS `<language>` draws on its own value list, where
    # `en-us` is a legitimate narrowing of the `en` the graph states, and which
    # of the two the feed should carry is editorial. What cannot be true is the
    # feed naming a different language from the page, which is the 11-29
    # keywords precedent: enforce what holds whatever the editorial call is.
    _feed_lang = feed.find("./channel/language")
    _feed_lang = (_feed_lang.text or "").strip() if _feed_lang is not None else None
    if _feed_lang is None:
        fail("feed_language_missing", "feed.xml declares no <language>")
    else:
        _graph_langs = set()
        for _n in nodes(docs.get("index.html", [])):
            _one = _n.get("inLanguage")
            if isinstance(_one, str):
                _graph_langs.add(_one.split("-")[0].lower())
        if _graph_langs and _feed_lang.split("-")[0].lower() not in _graph_langs:
            fail("feed_language_claim",
                 "feed.xml says language %r and the homepage graph says %s"
                 % (_feed_lang, ", ".join(sorted(_graph_langs))))
        notes.append("feed language: %r against the graph's %s"
                     % (_feed_lang, ", ".join(sorted(_graph_langs)) or "nothing"))

    # og:type and twitter:title, on 130 of 130 pages each and named nowhere in
    # this file until today. og:type is the field that tells every social and
    # several answer-engine crawlers what kind of thing the page is, and the
    # site already states that in its own page node; twitter:title is the
    # fourth rendition of the headline in the head, and og:title, the second,
    # has been pinned since 10-16 while this one was not. Both agree today on
    # all 130, which is what makes them a convention worth holding rather than
    # a defect worth reporting.
    def _head_meta(_text, _kind, _key):
        """A meta tag's content, whichever order its two attributes are in."""
        _pat = r'<meta[^>]*\b%s="%s"[^>]*>' % (_kind, re.escape(_key))
        _tag = re.search(_pat, _text, re.I)
        if _tag is None:
            return None
        _content = re.search(r'\bcontent="([^"]*)"', _tag.group(0), re.I)
        return _content.group(1) if _content else None

    _ogtype_read = [0, 0]
    for name in rendered:
        _text = read(name)
        # Read tolerantly of attribute order, which is the 12-07 tag_open
        # lesson: a check that matches one spelling of a tag reads zero pages
        # the day the writer swaps two attributes, and its output is
        # byte-identical to a pass. The coverage note below is the other half
        # of that guard - it counts what was read rather than inferring it.
        _ogtype = _head_meta(_text, "property", "og:type")
        _ogt = _head_meta(_text, "property", "og:title")
        _twt = _head_meta(_text, "name", "twitter:title")
        if _ogt is not None and _twt is not None:
            _ogtype_read[1] += 1
            if _ogt != _twt:
                fail("twitter_title_not_og",
                     f"{name}: twitter:title {_twt!r} against og:title {_ogt!r}")
        if _ogtype is None:
            fail("og_type_missing", f"{name}: no og:type")
            continue
        _ogtype_read[0] += 1
        if name in posts:
            _want = "article"
        elif any(_n.get("@type") == "ProfilePage"
                 and _n.get("url") == expected_url(name)
                 for _n in nodes(docs[name])):
            _want = "profile"
        else:
            _want = "website"
        if _ogtype != _want:
            fail("og_type_wrong",
                 f"{name}: og:type is {_ogtype!r} and this page's own "
                 f"node makes it {_want!r}")
    notes.append("og:type read on %d of %d rendered pages, twitter:title "
                 "against og:title on %d" % (_ogtype_read[0], len(rendered),
                                             _ogtype_read[1]))

    # ------------------------------------------------- llms.txt and /md/
    llms = read("llms.txt") if os.path.exists("llms.txt") else ""
    llms_full = read("llms-full.txt") if os.path.exists("llms-full.txt") else ""

    # ---- added 2026-12-17 (QA pass): the two renditions describe themselves
    # llms.txt and llms-full.txt each carry a sentence telling a fetcher how
    # big this site is before it decides whether to read the whole thing:
    # how many dispatches llms-full.txt holds, how many megabytes that is,
    # and how large a single /md/ twin runs. Those are the numbers an answer
    # engine budgets against, and on 2026-12-17 all three were stale: the
    # count read 108 against a real 117, both files called llms-full.txt
    # "roughly 1.7 MB" against a real 2.68 MB, and both bounded the md twins
    # at "10 to 25 KB" against a real 7.7 to 36.0 KB.
    #
    # Nothing wrote them and nothing read them. The daily pipeline maintains
    # the citation counts and the question-index count by explicit edit() and
    # has never touched these, so they had been frozen since the site held
    # 108 dispatches, nine dispatches earlier. This is the 11-25 lesson in a
    # third register: the checks around these files compare llms.txt against
    # the md twins and llms-full.txt against its own headers, which verifies
    # two indexes and leaves the prose that an engine actually acts on
    # unread.
    #
    # Exact on the count, because it is a count and the tree knows it.
    # Tolerant on the two sizes, because a dispatch a day moves llms-full.txt
    # about 1% and a check that goes red on growth gets muted. The band is
    # wide enough to survive a month and narrow enough that 1.7 against 2.68
    # could never have sat inside it.
    _md_files = sorted(glob.glob("md/*.md"))
    if _md_files and os.path.exists("llms-full.txt"):
        _md_kb = [os.path.getsize(_p) / 1024.0 for _p in _md_files]
        _full_mb = os.path.getsize("llms-full.txt") / 1048576.0
        for _rend, _text in (("llms.txt", llms), ("llms-full.txt", llms_full)):
            if not _text:
                continue
            for _claim in re.findall(
                    r"same text for all\s+(\d+)\s+dispatches", _text):
                if int(_claim) != len(_md_files):
                    fail("rendition_self_description",
                         "%s says llms-full.txt holds %s dispatches; the tree "
                         "has %d md twins" % (_rend, _claim, len(_md_files)))
            for _claim in re.findall(
                    r"(?:roughly |in one )([\d.]+) MB", _text):
                if abs(float(_claim) - _full_mb) / _full_mb > 0.15:
                    fail("rendition_self_description",
                         "%s calls llms-full.txt %s MB; it is %.2f MB"
                         % (_rend, _claim, _full_mb))
            for _lo, _hi in re.findall(r"(\d+) to (\d+) KB", _text):
                if min(_md_kb) < int(_lo) - 1 or max(_md_kb) > int(_hi) + 1:
                    fail("rendition_self_description",
                         "%s bounds the md twins at %s to %s KB; they run "
                         "%.1f to %.1f KB"
                         % (_rend, _lo, _hi, min(_md_kb), max(_md_kb)))
        # The same sentence in llms.txt also sizes the question index, and on
        # 2026-12-17 it was stale in the same vintage: "565 questions these
        # 107 dispatches answer" against a page carrying 619 questions drawn
        # from 116 dispatches. The page's own six copies of its dispatch count
        # are already held by question_index_count_claim; this holds the one
        # copy that lives in another file and that check never sees.
        _qi_name = "shopify-automation-questions.html"
        if os.path.exists(_qi_name):
            _qi_html = read(_qi_name)
            _qi_q = len(set(re.findall(r'href="[^"]*#faq-\d+"', _qi_html)))
            _qi_d = len(set(re.findall(r'href="([^"#]+\.html)#faq-\d+"', _qi_html)))
            for _cq, _cd in re.findall(
                    r"All ([\d,]+) questions these ([\d,]+) dispatches answer",
                    llms):
                if int(_cq.replace(",", "")) != _qi_q:
                    fail("rendition_self_description",
                         "llms.txt says the question index holds %s questions; "
                         "%s links %d" % (_cq, _qi_name, _qi_q))
                if int(_cd.replace(",", "")) != _qi_d:
                    fail("rendition_self_description",
                         "llms.txt says the question index draws on %s "
                         "dispatches; %s links %d"
                         % (_cd, _qi_name, _qi_d))
    # ---- added 2026-12-18 (QA pass): the headline the page shows, against
    # the headline every other rendition names.
    #
    # Every dispatch publishes its headline seven times: the rendered h1, the
    # md twin's own first line, the BlogPosting headline, the page node name,
    # the feed item title, the llms.txt index entries, and the llms-full.txt
    # segment header. The h1 carries an <em> on its closing clause, and every
    # md twin states what that whole line reads as in a "Full headline on
    # page:" field, which makes the twin its own witness: the field cannot
    # drift silently because it sits three lines under the heading it
    # contradicts.
    #
    # On 2026-12-18 six dispatches contradicted themselves. Five of them had
    # all six machine renditions frozen at a shorter earlier headline while
    # the page, the hub links and the twin's own field had moved on; the
    # sixth had moved everywhere except its four mentions in llms.txt and
    # llms-full.txt. Nothing caught it: title_length holds <title>, which is
    # SHORTER than the headline on 55 of 118 dispatches by design and so
    # cannot be compared to it, and every other check reads these renditions
    # against each other rather than against the page. Five of the six also
    # pass the feed and llms checks, because those compare feed to llms to md
    # and all three carried the same stale string.
    #
    # Scored against the field, not between renditions, because a check that
    # compares two copies of the same stale string passes.
    #
    # NOT scored: anchor text inside llms-full.txt prose, and list entries
    # that use a dispatch's essay title ("The image alt text no one writes"
    # for the alt-text dispatch, 60-odd of them). Those are editorial aliases
    # and always have been; only entries that open a line with "- [" in the
    # two index files, where the list is an index of headlines, are held.
    _hl_feed = read("feed.xml") if os.path.exists("feed.xml") else ""
    _hl_lines = llms_full.split("\n")
    for _hl_md in sorted(glob.glob("md/*.md")):
        _hl_slug = os.path.basename(_hl_md)[:-3]
        _hl_page = _hl_slug + ".html"
        if not os.path.exists(_hl_page):
            continue
        _hl_text = read(_hl_md)
        _hl_claim = re.search(
            r"^- Full headline on page:\s*(.+?)\s*$", _hl_text, re.M)
        if not _hl_claim:
            fail("headline_agreement",
                 "%s: md twin names no full headline on page" % _hl_slug)
            continue
        _hl_full = " ".join(_hl_claim.group(1).replace("*", "").split())
        _hl_html = read(_hl_page)
        _hl_h1 = re.search(r"<h1[^>]*>(.*?)</h1>", _hl_html, re.S)
        if _hl_h1:
            _hl_rendered = " ".join(html_unescape(
                re.sub(r"<[^>]+>", "", _hl_h1.group(1))).split())
            if _hl_rendered != _hl_full:
                fail("headline_agreement",
                     "%s: the md twin names the page headline '%s'; the "
                     "rendered h1 reads '%s'"
                     % (_hl_slug, _hl_full, _hl_rendered))
        _hl_first = _hl_text.split("\n", 1)[0].strip()
        if _hl_first != "# " + _hl_full:
            fail("headline_agreement",
                 "%s: md twin heading reads '%s'; its own field names the "
                 "page headline '%s'"
                 % (_hl_slug, _hl_first.lstrip("# "), _hl_full))
        for _hl_key in ("headline", "name"):
            for _hl_value in re.findall(
                    r'"%s":\s*"([^"]*)"' % _hl_key, _hl_html):
                if (_hl_value.startswith(_hl_full[:25])
                        and _hl_value != _hl_full):
                    fail("headline_agreement",
                         "%s: JSON-LD %s reads '%s'; the page headline is '%s'"
                         % (_hl_slug, _hl_key, _hl_value, _hl_full))
        for _hl_item in re.findall(r"<item>(.*?)</item>", _hl_feed, re.S):
            if _hl_slug + ".html" not in _hl_item:
                continue
            _hl_title = re.search(r"<title>(.*?)</title>", _hl_item, re.S)
            if (_hl_title
                    and html_unescape(_hl_title.group(1)).strip() != _hl_full):
                fail("headline_agreement",
                     "%s: feed item title reads '%s'; the page headline is "
                     "'%s'" % (_hl_slug, _hl_title.group(1), _hl_full))
        for _hl_rend, _hl_body in (("llms.txt", llms),
                                   ("llms-full.txt", llms_full)):
            for _hl_label in re.findall(
                    r"^- \[([^\]]+)\]\(https://blog\.dugong\.live/(?:md/)?"
                    + re.escape(_hl_slug) + r"\.(?:md|html)\)",
                    _hl_body, re.M):
                if (_hl_label != _hl_full
                        and _hl_label[:18] == _hl_full[:18]):
                    fail("headline_agreement",
                         "%s: %s indexes it as '%s'; the page headline is "
                         "'%s'" % (_hl_slug, _hl_rend, _hl_label, _hl_full))
        _hl_marker = "URL: https://blog.dugong.live/%s.html" % _hl_slug
        for _hl_i, _hl_line in enumerate(_hl_lines):
            if _hl_line.strip() != _hl_marker:
                continue
            for _hl_j in (_hl_i - 1, _hl_i - 2, _hl_i - 3):
                if _hl_j >= 0 and _hl_lines[_hl_j].startswith("# "):
                    if _hl_lines[_hl_j].strip() != "# " + _hl_full:
                        fail("headline_agreement",
                             "%s: llms-full.txt heads its segment '%s'; the "
                             "page headline is '%s'"
                             % (_hl_slug, _hl_lines[_hl_j].strip()[2:],
                                _hl_full))
                    break

    _md_seen = [0]

    # ---- added 2026-12-08: the site-level renditions are named in the HTML
    # Every dispatch advertises its own Markdown twin and has since the twins
    # were written. The two renditions the whole GEO architecture rests on,
    # llms.txt and llms-full.txt, were named in no page's markup at all: the
    # only route from this site's HTML to either file was one sentence on
    # 404.html, which is the page the site asks crawlers not to index. They
    # were otherwise reachable by guessing the convention, because robots.txt
    # names them in `#` comments, which nothing parses as a directive.
    #
    # Checked on index.html alone and deliberately so. `rel="alternate"` on a
    # dispatch would claim llms.txt is an alternate rendition of that
    # dispatch, which is false; on index.html, whose canonical url is the site
    # root, it is exactly true. The `encoding` half sits on the canonical
    # WebSite node for the 2026-11-19 reason: the 112 dispatches carry a
    # deliberately partial restatement of `#website`, and a site-level node's
    # canonical definition lives on the page its own `url` names.
    _RENDITIONS = ("/llms.txt", "/llms-full.txt")
    if "index.html" in rendered:
        _home = read("index.html")
        for _rendition in _RENDITIONS:
            if not os.path.exists(_rendition.lstrip("/")):
                fail("llms_rendition_missing",
                     "index.html advertises %s and no such file is in the tree"
                     % _rendition)
                continue
            _link = re.search(
                r'<link[^>]*rel="alternate"[^>]*href="%s"[^>]*>'
                % re.escape(_rendition), _home)
            if _link is None:
                _link = re.search(
                    r'<link[^>]*href="%s"[^>]*rel="alternate"[^>]*>'
                    % re.escape(_rendition), _home)
            if _link is None:
                fail("llms_rendition_unadvertised",
                     "index.html carries no rel=alternate link for %s, so "
                     "nothing in this site's HTML names it" % _rendition)
            elif 'type="text/markdown"' not in _link.group(0):
                fail("llms_rendition_untyped",
                     "index.html links %s without type=\"text/markdown\"; "
                     "both renditions are Markdown and the Markdown twins "
                     "declare it" % _rendition)
        _site_node = next(
            (n for n in nodes(docs["index.html"])
             if isinstance(n, dict) and n.get("@type") == "WebSite"
             and n.get("@id") == BASE + "#website"),
            None)
        if _site_node is None:
            fail("llms_rendition_unadvertised",
                 "index.html carries no canonical WebSite node, so there is "
                 "nowhere for the renditions to be declared")
        else:
            _enc = _site_node.get("encoding")
            _enc = _enc if isinstance(_enc, list) else ([_enc] if _enc else [])
            _declared = {e.get("contentUrl") for e in _enc
                         if isinstance(e, dict)}
            for _rendition in _RENDITIONS:
                _url = BASE[:-1] + _rendition
                if _url not in _declared:
                    fail("llms_rendition_not_in_graph",
                         "the WebSite node does not name %s in `encoding`, so "
                         "a consumer reading the graph has no route to it"
                         % _url)
            for _e in _enc:
                if not isinstance(_e, dict):
                    fail("llms_rendition_not_a_node",
                         "a WebSite `encoding` entry is %r, not a node"
                         % (_e,))
                    continue
                if _e.get("@id") != _e.get("contentUrl"):
                    fail("llms_rendition_id_drift",
                         "a WebSite `encoding` entry has @id %r and contentUrl "
                         "%r; the url is the identity here, as it is for every "
                         "citation since 2026-11-21"
                         % (_e.get("@id"), _e.get("contentUrl")))
                if _e.get("encodingFormat") != "text/markdown":
                    fail("llms_rendition_format",
                         "%s declares encodingFormat %r and both renditions "
                         "are Markdown"
                         % (_e.get("contentUrl"), _e.get("encodingFormat")))
                if not _e.get("description"):
                    fail("llms_rendition_undescribed",
                         "%s carries no description, so nothing says which of "
                         "the two renditions it is" % _e.get("contentUrl"))
    for name in posts:
        md = "md/" + name.replace(".html", ".md")
        if name not in llms:
            fail("llms_missing", name)
        if name not in llms_full:
            fail("llms_full_missing", name)
        if not os.path.exists(md):
            fail("markdown_twin_missing", md)
        _page = read(name)
        _alt = re.search(r'<link[^>]*type="text/markdown"[^>]*>', _page)
        if _alt is None:
            fail("markdown_alternate_missing", name)
        else:
            # Tightened 2026-12-08. This check has only ever asserted that the
            # string appeared somewhere on the page, so a dispatch carrying
            # another dispatch's Markdown url would have passed it. All 112
            # hrefs are correct and nothing had ever read one.
            _href = re.search(r'href="([^"]+)"', _alt.group(0))
            _want = "/md/" + name[:-5] + ".md"
            if not _href or _href.group(1) != _want:
                fail("markdown_alternate_wrong_href",
                     "%s: its Markdown alternate points at %r and its own "
                     "rendition is %r"
                     % (name, _href.group(1) if _href else None, _want))
        _md_seen[0] += 1

    # llms.txt carries three parallel lists of every dispatch: "Full index",
    # "Articles" and "Markdown versions". A dispatch added to one and not the
    # others is invisible to a reader of that list. On 2026-10-18 the newest
    # dispatch was in two of the three.
    for section, pattern in (
        ("Full index", r"blog\.dugong\.live/([a-z0-9\-]+)\.html"),
        ("Articles", r"blog\.dugong\.live/([a-z0-9\-]+)\.html"),
        ("Markdown versions", r"blog\.dugong\.live/md/([a-z0-9\-]+)\.md"),
    ):
        block = re.search(
            r"\n## " + re.escape(section) + r"\n(.*?)(?=\n## |\Z)", llms, re.S
        )
        if not block:
            fail("llms_section_missing", section)
            continue
        listed = set(re.findall(pattern, block.group(1)))
        for name in posts:
            if name[:-5] not in listed:
                fail("llms_list_incomplete", f"{section}: {name}")

    # Each topic-guide line in llms.txt states a dispatch count. It has to
    # agree with the guide page's own ItemList and its visible card grid.
    # The inventory guide said 16 against 17 from 2026-10-15 to 2026-10-19.
    for guide, claimed in re.findall(
        r"blog\.dugong\.live/(shopify-[a-z\-]+\.html)\) \((\d+) dispatches\)",
        llms,
    ):
        if not os.path.exists(guide):
            fail("llms_guide_missing", guide)
            continue
        text = read(guide)
        cards = len(set(re.findall(
            r'<a href="([a-z0-9\-]+\.html)" class="card"', text
        )))
        counts = [
            node.get("numberOfItems")
            for node in nodes(jsonld(text, guide))
            if node.get("@type") == "ItemList"
        ]
        listed = counts[0] if counts else None
        if int(claimed) != cards or (listed is not None and listed != cards):
            fail(
                "llms_guide_count",
                f"{guide}: llms.txt says {claimed}, ItemList says {listed}, "
                f"page shows {cards} cards",
            )

    # ------------------------------------------------------------- robots
    robots = read("robots.txt") if os.path.exists("robots.txt") else ""
    if not re.search(r"(?im)^sitemap:\s*\S+", robots):
        fail("robots_no_sitemap", "robots.txt declares no Sitemap:")

    # ---- added 2026-12-19, the robots.txt half of the 12-17 channel
    # inventory. That sweep found `Allow` named nowhere in this file and
    # `User-agent` named once, as the thing the report-prefix check splits
    # on. So of the four directives this site publishes, one was read for
    # one purpose and one was not read at all.
    #
    # There is no live defect: all 40 groups carry a byte-identical rule set
    # and every one of them ends in `Allow: /`. What there is instead is the
    # 11-19 `headline` argument - a convention worth holding rather than a
    # defect worth reporting - and it is the most consequential one on the
    # site. This whole architecture rests on an answer engine being able to
    # fetch llms.txt, llms-full.txt and the 119 md twins: the 12-08 pass
    # spent itself giving those renditions `rel="alternate"` links and graph
    # nodes so a crawler could find them, and three passes before it filled
    # them with entities, section anchors and sources. One `Disallow: /md/`
    # typed into one group takes all of that away from one engine, every
    # other invariant in this file stays green, and the only symptom is
    # citations that stop appearing in somebody else's product.
    #
    # Read by longest-match, which is RFC 9309 and the rule Google and Bing
    # both implement: the most specific matching rule wins and a tie goes to
    # Allow. That is why the existing report-prefix check is correct even
    # though `Allow: /` is written after the disallows - `/_tools/` is eight
    # characters against one. The same arithmetic is what proves the
    # renditions are reachable, so it is worth doing once rather than
    # assuming either way.
    #
    # Checked against what the site actually publishes rather than a list
    # typed here: every sitemap url, every md twin on disk, and the three
    # site-level renditions the graph names. A group that blocks any of them
    # fails and the message names the group, the path and the rule.
    if robots:
        _paths = ["/llms.txt", "/llms-full.txt", "/feed.xml", "/sitemap.xml"]
        _paths += ["/" + _p for _p in sorted(glob.glob("md/*.md"))]
        _paths += sorted(
            {"/" + _u.rsplit("/", 1)[-1]
             for _u in re.findall(r"<loc>\s*([^<]+?)\s*</loc>",
                                  read("sitemap.xml"))}
        ) if os.path.exists("sitemap.xml") else []
        _blocked = 0
        for _chunk in re.split(r"(?im)^user-agent:", robots)[1:]:
            _agent = _chunk.splitlines()[0].strip()
            _rules = []
            for _line in _chunk.splitlines()[1:]:
                _line = _line.split("#", 1)[0].strip()
                _hit = re.match(r"(?i)^(allow|disallow)\s*:\s*(\S*)$", _line)
                if _hit:
                    _rules.append((_hit.group(1).lower(), _hit.group(2)))
                elif re.match(r"(?i)^(user-agent|sitemap)\s*:", _line):
                    break
            for _path in _paths:
                _best = None
                for _kind, _value in _rules:
                    if not _value:
                        continue
                    if _path.startswith(_value.rstrip("*")):
                        _len = len(_value.rstrip("*"))
                        if (_best is None or _len > _best[1]
                                or (_len == _best[1] and _kind == "allow")):
                            _best = (_kind, _len, _value)
                if _best and _best[0] == "disallow":
                    _blocked += 1
                    fail(
                        "robots_blocks_own_content",
                        f"robots.txt: the {_agent!r} group blocks {_path} "
                        f"through 'Disallow: {_best[2]}', and this site "
                        "publishes it",
                    )
        notes.append(
            "robots.txt: %d paths this site publishes read against %d "
            "user-agent groups by longest match, %d blocked"
            % (len(_paths),
               len(re.split(r"(?im)^user-agent:", robots)) - 1, _blocked)
        )
    for prefix in ("/QA-report-", "/blog-run-", "/SEO-GEO-report-"):
        groups = re.split(r"(?im)^user-agent:", robots)[1:]
        for group in groups:
            agent = group.splitlines()[0].strip()
            if f"Disallow: {prefix}" not in group:
                fail("robots_report_exposed", f"{agent} may crawl {prefix}*")

    # ---- added 2026-12-25. Four sentences that state a fact about the tree
    # and that nothing read. The 12-19 report named two of them; the sweep
    # that went looking found that neither contains a digit, so the axis is
    # whether the tree can disagree, not whether a number is present.
    #
    # Each is read WHERE IT APPEARS and its presence is counted, which is the
    # 12-05 counting rule: a later writer must not be able to pass by deleting
    # the sentence. An absent sentence is an absence, not a contradiction
    # (the 11-17 precedent), so it lowers the coverage count and fails
    # nothing.
    _claims_read = 0

    # 1. robots.txt: "They are working notes, not articles, and they are not
    #    linked from any page." True on 2026-12-25 and load-bearing: the
    #    Disallow rules keep crawlers off the reports, and this sentence is
    #    the reason the site is content for them to be fetchable at all. One
    #    editorial link to a report from a dispatch makes it false.
    if "not linked from any page" in robots:
        _claims_read += 1
        _report_link = re.compile(
            r"(QA-report|blog-run|SEO-GEO-report)-\d{4}-\d{2}-\d{2}(-\d)?\.md")
        for _name in sorted(rendered) + sorted(glob.glob("md/*.md")):
            _hit = _report_link.search(read(_name))
            if _hit:
                fail("robots_reports_unlinked",
                     f"{_name} links {_hit.group(0)}, and robots.txt says the "
                     "build logs are 'not linked from any page'")

    # 2. robots.txt: "The full list is in llms.txt under \"Markdown
    #    versions\"." The sentence points an answer engine at that section as
    #    the index of the md twins, which is the rendition the whole GEO
    #    architecture is built on. A twin missing from it is a twin nothing
    #    tells a crawler about.
    if "under \"Markdown versions\"" in robots or "under 'Markdown versions'" in robots:
        _claims_read += 1
        _md_section = ""
        _parts = re.split(r"(?m)^## ", read("llms.txt"))
        for _part in _parts:
            if _part.startswith("Markdown versions"):
                _md_section = _part
                break
        if not _md_section:
            fail("robots_md_list_claim",
                 "robots.txt points at llms.txt's 'Markdown versions' section "
                 "and llms.txt has no such section")
        else:
            _listed = set(re.findall(r"/md/([a-z0-9-]+)\.md", _md_section))
            for _twin in sorted(glob.glob("md/*.md")):
                _slug = os.path.basename(_twin)[:-3]
                if _slug not in _listed:
                    fail("robots_md_list_claim",
                         f"{_twin} is not in llms.txt's 'Markdown versions' "
                         "section, which robots.txt calls the full list")

    # 3. robots.txt's header comment states how many files under the scratch
    #    prefixes are in the served commit. This pass wrote that number
    #    (2026-12-25, correcting a 10-21 note that said they were untracked
    #    after a later run committed them). A number this file writes about
    #    the tree is the same drift shape as every other, so it is read.
    _m = re.search(r"#\s*2026-12-25:.*?ARE in the served commit, (\d+)",
                   robots, re.S)
    if _m:
        _claims_read += 1
        import subprocess
        try:
            _ls = subprocess.run(("git", "ls-files"), capture_output=True,
                                 text=True, timeout=30)
            _tracked = _ls.stdout.splitlines() if _ls.returncode == 0 else None
        except (OSError, subprocess.SubprocessError):
            _tracked = None
        if _tracked is None:
            notes.append("robots.txt served-commit claim: git unavailable, so "
                         "the count was NOT checked")
        else:
            _real = len([_p for _p in _tracked if _p.startswith(
                ("_qa_tmp/", "_to_delete/", "_tools/"))])
            if _real != int(_m.group(1)):
                fail("robots_comment_served_claim",
                     f"robots.txt says {_m.group(1)} files under the scratch "
                     f"prefixes are in the served commit; git says {_real}")

    # 4. llms.txt: "All 631 questions these 118 dispatches answer". A third
    #    corpus claim in this file, one line below the two the 12-19 pass
    #    held, and the same shape. 631 is the question index's own
    #    numberOfItems; 118 is the dispatches that carry an FAQ, which is one
    #    short of the 119 dispatches because the lead essay has none - so the
    #    number is informative and a bare dispatch count would be wrong here.
    _m = re.search(r"All (\d+) questions these (\d+) dispatches answer",
                   read("llms.txt"))
    if _m:
        _claims_read += 1
        _qpage = "shopify-automation-questions.html"
        if os.path.exists(_qpage):
            _qsrc = read(_qpage)
            _counts = [int(_n) for _n in
                       re.findall(r'"numberOfItems"\s*:\s*(\d+)', _qsrc)]
            if len(_counts) != 1:
                fail("llms_question_index_claim",
                     f"{_qpage} carries {len(_counts)} numberOfItems values, "
                     "so the question claim cannot be read against one")
            elif _counts[0] != int(_m.group(1)):
                fail("llms_question_index_claim",
                     f"llms.txt claims {_m.group(1)} questions; {_qpage}'s "
                     f"ItemList holds {_counts[0]}")
            _with_faq = len([_n for _n in rendered
                             if 'id="faq-1"' in read(_n)])
            if _with_faq != int(_m.group(2)):
                fail("llms_question_index_claim",
                     f"llms.txt claims {_m.group(2)} dispatches answer them; "
                     f"{_with_faq} pages carry an FAQ")

    notes.append("corpus claims outside llms.txt's own labels: %d of 4 read "
                 "(reports-unlinked, md-list, served-commit count, question "
                 "index)" % _claims_read)



    # ----------------------------------------------- internal link graph
    # Added 2026-10-21. Two distinct failures found that day, both of which
    # left recent dispatches almost invisible inside the site's own link
    # graph while every format check passed:
    #   * six dispatches published 2026-10-15 to 2026-10-21 appeared in 2 or
    #     3 READ NEXT grids against 73 to 82 for every other dispatch,
    #     because the archive grid is written at publication and no later run
    #     goes back to extend it.
    #   * nine dispatches had no editorial link from inside any other
    #     article's prose at all, only card links.
    published = {}
    for name in rendered:
        for node in nodes(docs[name]):
            if node.get("@type") in ("BlogPosting", "Article") and node.get("datePublished"):
                published[name] = node["datePublished"][:10]
                break
    newest_pub = max(published.values()) if published else ""

    # Every archive-shaped READ NEXT grid must carry every dispatch newer
    # than its own newest card. A grid counts as archive-shaped when it holds
    # ten or more cards and its leading run of newest-first dates is at least
    # six long; the short topical grids on recent dispatches are curated and
    # exempt by shape.
    #
    # Tightened 2026-10-24. The first version tested the first ten dates and
    # exempted anything that failed, which let three pages through: Nos 119,
    # 120 and 121 carry a newest-first head of six or seven followed by a
    # curated tail, so the tenth date broke the sort and the whole grid was
    # read as curated. All three heads had in fact stopped at 2026-10-14 and
    # were missing every dispatch from Nº 128 on. Testing the leading run
    # instead of a fixed window catches that shape.
    collection_pages = {
        name for name in rendered
        if any(node.get("@type") in ("CollectionPage", "ProfilePage")
               for node in nodes(docs[name]))
    } | {"index.html", "404.html"}
    _readnext_seen = [0, 0]   # considered, parsed - counted, not inferred
    for name in rendered:
        # Topic guides, the author pages and the front page carry curated
        # topical lists rather than the chronological archive, so they are
        # exempt by kind rather than by shape.
        if name in collection_pages:
            continue
        text = read(name)
        # ---- added 2026-12-07: tag(), coverage assertions, playbook exemptions
        # Was `text.find('<section class="related">')`. The 11-18
        # accessibility pass added aria-labelledby to this tag on every page
        # and this check read 0 of 111 dispatches for the 19 days after, which
        # is how Nos 155, 156 and 157 came to sit in zero archive grids
        # against 34 to 75 for every other dispatch. A section that exists and
        # cannot be parsed is now a failure rather than a skip, per the 10-25
        # rule that a check reporting nothing because it found nothing to read
        # is the same as no check at all.
        _sec = re.search(tag_open("section", "related"), text)
        _readnext_seen[0] += 1
        if _sec is None:
            if 'class="related"' in text or "related-grid" in text:
                fail("readnext_section_unparseable",
                     f"{name}: has a READ NEXT grid this check cannot find; "
                     f"the archive-staleness check would skip it in silence")
            continue
        _readnext_seen[1] += 1
        start = _sec.start()
        section = text[start:text.find("</section>", start)]
        hrefs = re.findall(r'<a href="([a-z0-9\-]+\.html)" class="card"', section)
        dates = [published.get(h) for h in hrefs]
        if len(hrefs) < 10 or any(d is None for d in dates):
            continue
        run = 1
        while run < len(dates) and dates[run] <= dates[run - 1]:
            run += 1
        if run < 6:
            continue
        stale = sorted(
            (d, h) for h, d in published.items()
            if h != name and h not in hrefs and d > dates[0]
        )
        if stale:
            fail(
                "readnext_archive_stale",
                f"{name}: archive newest card is {dates[0]}, missing "
                f"{len(stale)} newer dispatch(es), e.g. {stale[-1][1]}",
            )

    # Every dispatch needs at least one editorial link, meaning an anchor
    # inside another page's <article>. Card grids are navigation; a link in
    # running prose is the one that carries topical meaning. A dispatch
    # published within three days of the newest one is exempt, because the
    # pages that will point at it are usually written after it.
    editorial_in = defaultdict(int)
    for src in rendered:
        text = read(src)
        article = re.search(r"<article.*?</article>", text, re.S)
        if not article:
            continue
        for href in set(re.findall(r'href="([a-z0-9\-]+\.html)[^"]*"', article.group(0))):
            target = href
            seen = 0
            while target in stub_target and seen < 5:
                target = stub_target[target]
                seen += 1
            if target != src and target in published:
                editorial_in[target] += 1
    for name, when in sorted(published.items()):
        if editorial_in[name] or name in EXCEPTIONS.get("editorial_inbound_exempt", set()):
            continue
        if newest_pub and (date_days(newest_pub) - date_days(when)) <= 3:
            notes.append(f"{name} has no editorial inbound link yet, published {when}")
            continue
        fail("dispatch_no_editorial_inbound", f"{name} (published {when})")

    # ------------------------------------- rendition parity: READING callout
    # The md/ rendition is the alternate answer engines are pointed at, so a
    # companion-reading block that exists on the page and not in the md means
    # the two disagree about what the article links to.
    for name in posts:
        text = read(name)
        # Widened 2026-12-05 from `&#9670;` alone, which read 75 of the 109
        # dispatches: the other 34 write the mark as a literal diamond and
        # this check walked past every one of them without a word. An
        # unparseable callout is a failure now, for the reason the ticker
        # gives above: a check that reports nothing because it found nothing
        # to read is the same as no check at all, and this one guards the
        # rendition an answer engine is pointed at.
        callout = re.search(
            r'<span class="callout-mark">' + glyph("\u25c6") +
            r' READING</span>\s*<span>(.*?)</span>',
            text, re.S,
        )
        md_path = os.path.join("md", name[:-5] + ".md")
        if not os.path.exists(md_path):
            continue
        if not callout:
            fail("reading_callout_unparseable",
                 f"{name}: no READING callout this check can read; it is the "
                 f"md link set's only guard, so a page it cannot parse is a "
                 f"page with no parity check at all")
            continue
        on_page = set(re.findall(r'href="([a-z0-9\-]+\.html)"', callout.group(1)))
        md_text = read(md_path)
        md_line = re.search(r"^> \*\*\u25c6 READING\*\* (.*)$", md_text, re.M)
        if not md_line:
            fail("reading_callout_missing_in_md", name)
            continue
        in_md = set(re.findall(r"\]\(https://blog\.dugong\.live/([a-z0-9\-]+\.html)\)", md_line.group(1)))
        if on_page != in_md:
            fail(
                "reading_callout_divergence",
                f"{name}: page links {sorted(on_page)}, md links {sorted(in_md)}",
            )

    # --------------------- rendition parity: READING callout in llms-full.txt
    # Added 2026-10-24 (second pass). The check above compares the page with
    # the md and says nothing about llms-full.txt, which is the third
    # rendition and the one an answer engine is pointed at. On the tree as
    # found, 74 of 89 segments carried the callout as "> \u25c6 READING:" with every
    # URL stripped out, 4 more had lost the blockquote marker, 1 wrote
    # &#9670; into a plain-text file and 6 had no callout at all. Nine
    # editorial URLs survived in the whole file against 209 in the md
    # renditions, so the one block in llms-full.txt whose entire purpose is
    # its links was the one block with no links. The newest generator output
    # writes the md line verbatim, so that is the canonical form and every
    # other rendering is legacy.
    if os.path.exists("llms-full.txt"):
        full = read("llms-full.txt")
        marks = [(m.start(), m.group(1)) for m in
                 re.finditer(r"URL: https://blog\.dugong\.live/([a-z0-9\-]+)\.html", full)]
        for k, (pos, slug) in enumerate(marks):
            end = marks[k + 1][0] if k + 1 < len(marks) else len(full)
            md_path = os.path.join("md", slug + ".md")
            if not os.path.exists(md_path):
                continue
            canon = re.search(r"^> \*\*\u25c6 READING\*\* .*$", read(md_path), re.M)
            if not canon:
                continue
            found = [l for l in full[pos:end].split("\n") if "READING" in l]
            if len(found) != 1 or found[0] != canon.group(0):
                fail("reading_callout_llms_divergence",
                     f"{slug}: llms-full.txt does not carry the md READING line verbatim")

    # ------------------------------------ rendition parity: the short answer
    # llms-full.txt carries a "## The short answer" block for the recent
    # dispatches. On 2026-10-21 eleven of the twelve existed only there: not
    # on the page and not in the md, so the one paragraph written to be
    # quoted back as the answer was invisible to every crawler that reads
    # HTML. Whatever llms-full.txt claims the short answer is, the page and
    # the md have to say it too.
    if os.path.exists("llms-full.txt"):
        for part in re.split(r"\n---\n", read("llms-full.txt")):
            url = re.search(r"^URL: (\S+)", part, re.M)
            short = re.search(r"^## The short answer\s*\n\s*\n(.+?)(?=\n\n)", part, re.M | re.S)
            if not url or not short:
                continue
            name = url.group(1).rsplit("/", 1)[-1]
            if name not in set(rendered):
                continue
            needle = folded(re.sub(r"\s+", " ", short.group(1)).strip())[:120]
            if needle and needle not in visible_text(read(name)):
                fail("short_answer_not_on_page", name)
            md_path = os.path.join("md", name[:-5] + ".md")
            if os.path.exists(md_path) and needle and needle not in folded(read(md_path)):
                fail("short_answer_not_in_md", name)

    # ------------------------------- the short answer is the speakable answer
    # Added 2026-10-24. A short answer is the one paragraph per article that
    # an answer engine is meant to lift whole, so it has to be addressable:
    # wrapped in a container a selector can name, named in speakable, and
    # carried in the article's abstract. Before this pass the block was a bare
    # h2 plus paragraphs with no class, speakable pointed only at the title
    # and the FAQ, and no page carried an abstract, so the most extractable
    # paragraph on the page was the one piece of it no machine was told about.
    # Pattern widened 2026-12-07. Was the literal `<h2>The short answer</h2>`;
    # every page writes `<h2 id="h-the-short-answer">The short answer</h2>`,
    # so this check - the one the 10-24 pass added because the short answer is
    # the paragraph an answer engine is meant to lift whole - read 0 of 124
    # pages. Nothing was broken behind it, which is luck and is the argument
    # for the check. A page carrying a .short-answer container whose heading
    # this cannot find is now a failure.
    _shortans_seen = [0, 0]
    _SA_H2 = re.compile(tag_open("h2") + r"\s*The short answer\s*</h2>")
    for name in rendered:
        text = read(name)
        _shortans_seen[0] += 1
        _sa = _SA_H2.search(text)
        if _sa is None:
            if 'class="short-answer"' in text or 'id="short-answer"' in text:
                fail("short_answer_heading_unparseable",
                     f"{name}: carries a short-answer container and no "
                     f"heading this check can find, so the speakable and "
                     f"abstract assertions below would skip it in silence")
            continue
        _shortans_seen[1] += 1
        i = _sa.start()
        head = text[max(0, i - 200):i]
        if 'class="short-answer"' not in head:
            fail("short_answer_unwrapped",
                 f"{name}: the short answer is not inside a .short-answer container")
        if text.count('id="short-answer"') != 1:
            fail("short_answer_unwrapped",
                 f"{name}: expected exactly one id=\"short-answer\"")
        post = None
        for node in nodes(docs[name]):
            if node.get("@type") in ("BlogPosting", "Article"):
                post = node
                break
        if post is None:
            continue
        selectors = (post.get("speakable") or {}).get("cssSelector") or []
        if ".short-answer" not in selectors:
            fail("short_answer_not_speakable",
                 f"{name}: speakable cssSelector does not name .short-answer")
        abstract = post.get("abstract")
        if not abstract:
            fail("short_answer_no_abstract", f"{name}: BlogPosting carries no abstract")
        else:
            needle = folded(re.sub(r"\s+", " ", abstract).strip())[:120]
            if needle not in visible_text(text):
                fail("short_answer_no_abstract",
                     f"{name}: abstract does not appear in the visible page")

    # ------------------------- the short answer closes before the next heading
    # Added 2026-10-31. The short answer is written into the md rendition and
    # llms-full.txt by script, and two scripts wrote it two ways: 25 of the 90
    # md files and 14 llms-full entries ran the block's last paragraph
    # straight into the following "## " heading with no blank line between
    # them. CommonMark lets an ATX heading interrupt a paragraph, so
    # python-markdown and marked both render it correctly and the defect hid
    # behind that. pandoc's default markdown reader does not: it emits
    # "<p>...last sentence. ## Next heading</p>", which swallows the heading
    # into the one paragraph written to be lifted whole as the answer and
    # loses the section boundary underneath it. The md renditions exist to be
    # read by answer engines, so the block has to end the same way in all 90.
    def short_answer_tail(text, label):
        lines = text.split("\n")
        if "## The short answer" not in lines:
            return
        i = lines.index("## The short answer")
        j = i + 1
        while j < len(lines) and not lines[j].startswith("## "):
            j += 1
        if j < len(lines) and lines[j - 1].strip() != "":
            fail("short_answer_tail",
                 f"{label}: the short answer runs into {lines[j][:48]!r} "
                 f"with no blank line between them")

    for md_path in sorted(glob.glob(os.path.join("md", "*.md"))):
        short_answer_tail(read(md_path), md_path)
    if os.path.exists("llms-full.txt"):
        for part in re.split(r"\n---\n", read("llms-full.txt")):
            url = re.search(r"^URL: \S+/(\S+)$", part, re.M)
            short_answer_tail(part, "llms-full.txt:" + (url.group(1) if url else "?"))

    # ---------------------------------------------- counts a page claims
    # Added 2026-10-24 (second run). The publishing run that shipped Nº 135
    # added it to the inventory guide's ItemList, its card grid and llms.txt,
    # and left the guide's own two visible counts behind: the masthead still
    # said 17 and the list heading said 3. The question index masthead and the
    # homepage's question count drifted the same way, the homepage by twelve
    # on 10-24 and by six again hours later. Every one of these numbers is
    # written by hand next to a list the generator already knows the length
    # of, so each is checked against that list.
    guide_totals = {}
    for name in rendered:
        text = read(name)
        head = re.search(glyph("\u25c6") + r" (\d+) DISPATCHES IN THIS GUIDE", text)
        if head is None:
            continue
        listed = None
        for node in nodes(docs[name]):
            if node.get("@type") == "ItemList":
                listed = len(node.get("itemListElement") or [])
                break
        cards = len(set(re.findall(
            r'<a\b[^>]*href="(?:/)?([a-z0-9\-]+\.html)"[^>]*class="card|'
            r'<a\b[^>]*class="card[^"]*"[^>]*href="(?:/)?([a-z0-9\-]+\.html)"', text)))
        mast = re.search(r">(\d+) DISPATCHES</span>", text)
        claims = {"list heading": int(head.group(1))}
        if mast:
            claims["masthead"] = int(mast.group(1))
        if listed is not None:
            guide_totals[name] = listed
            for where, value in claims.items():
                if value != listed:
                    fail("guide_count_claim",
                         f"{name}: {where} says {value}, the guide lists {listed}")
            if cards and cards != listed:
                fail("guide_count_claim",
                     f"{name}: {cards} dispatch cards against an ItemList of {listed}")

    if guide_totals and os.path.exists("shopify-automation-questions.html"):
        qi = read("shopify-automation-questions.html")
        total = sum(guide_totals.values())
        mast = re.search(r">(\d+) DISPATCHES</span>", qi)
        if mast and int(mast.group(1)) != total:
            fail("guide_count_claim",
                 f"shopify-automation-questions.html: masthead says "
                 f"{mast.group(1)} dispatches, the eight guides list {total}")
        questions = None
        for node in nodes(docs.get("shopify-automation-questions.html", [])):
            if node.get("@type") == "ItemList":
                questions = len(node.get("itemListElement") or [])
                break
        if questions is not None:
            qmast = re.search(r">(\d+) QUESTIONS", qi)
            if qmast and int(qmast.group(1)) != questions:
                fail("question_count_claim",
                     f"shopify-automation-questions.html: masthead says "
                     f"{qmast.group(1)}, the index lists {questions}")
            if os.path.exists("index.html"):
                home = re.search(r"lists all (\d+) questions", read("index.html"))
                if home and int(home.group(1)) != questions:
                    fail("question_count_claim",
                         f"index.html: says the index lists {home.group(1)} "
                         f"questions, it lists {questions}")

    # ------------------------------------------------------ read-time band
    # Added 2026-10-24 (second run). Both dispatches shipped that day were
    # labelled 10 min, putting them at 356 and 326 claimed words per minute
    # against 172 to 312 for the other 87. The read time is written by hand
    # beside the word count, so the pair is checkable.
    #
    # Widened 2026-10-25. The pattern matched only the entity spelling of the
    # ticker's two separators, so it read 56 of the 90 dispatches and walked
    # past the 34 back-catalogue pages that write the same two characters
    # literally. A ticker it cannot parse is now a failure, not a silent pass:
    # a check that reports nothing because it found nothing to read is the
    # same as no check at all.
    # Hand-rolled alternation replaced 2026-12-05 by the shared helper, which
    # adds the numeric spellings the hand-rolled pair did not read.
    TICKER = re.compile(glyph("\u25c6") + r" (\d+) MIN READ " +
                        glyph("\u00b7") + r" ([\d,]+) WORDS")
    for name in posts:
        text = read(name)
        pair = TICKER.search(text)
        if pair is None:
            fail("read_time_band",
                 f"{name}: no parseable MIN READ / WORDS ticker")
            continue
        minutes, words = int(pair.group(1)), int(pair.group(2).replace(",", ""))
        if minutes <= 0:
            fail("read_time_band", f"{name}: claims {minutes} min")
            continue
        wpm = words / minutes
        if not (WPM_MIN <= wpm <= WPM_MAX):
            fail("read_time_band",
                 f"{name}: {words} words in {minutes} min is {wpm:.0f} words "
                 f"per minute, outside {WPM_MIN}-{WPM_MAX}")

    # ------------------------------------- the length claims agree with each other
    # Added 2026-10-25. A dispatch states its own length six times: both
    # ticker spans, the JSON-LD wordCount and timeRequired, the MIN READ span
    # in the byline, and the "- Word count:" and "N min read" lines in the md
    # rendition. Twelve disagreed. Every one was a page an earlier
    # short-answer pass had extended: the pass raised wordCount in the JSON-LD
    # and in the md and left both ticker spans on the old number, so the
    # reader was shown a count 87 to 307 words short of the article in front
    # of them. Worse, the band check above reads the ticker, so for four
    # months it had been certifying read times against the one rendition of
    # the count that was wrong: corrected, 2,584 words in 8 min is 323 words
    # per minute and 3,301 in 10 min is 330, both outside the band.
    for name in posts:
        text = read(name)
        spans = TICKER.findall(text)
        if not spans:
            continue
        if len(set(spans)) > 1:
            fail("length_claim_divergence",
                 f"{name}: the ticker spans disagree: {sorted(set(spans))}")
            continue
        minutes, words = int(spans[0][0]), int(spans[0][1].replace(",", ""))
        jwords = re.search(r'"wordCount":\s*(\d+)', text)
        jmin = re.search(r'"timeRequired":\s*"PT(\d+)M"', text)
        byline = re.search(r">(\d+) MIN READ</span>", text)
        if jwords and int(jwords.group(1)) != words:
            fail("length_claim_divergence",
                 f"{name}: the ticker says {words:,} words, JSON-LD "
                 f"wordCount says {int(jwords.group(1)):,}")
        if jmin and int(jmin.group(1)) != minutes:
            fail("length_claim_divergence",
                 f"{name}: the ticker says {minutes} min, JSON-LD "
                 f"timeRequired says PT{jmin.group(1)}M")
        if byline and int(byline.group(1)) != minutes:
            fail("length_claim_divergence",
                 f"{name}: the ticker says {minutes} min, the byline says "
                 f"{byline.group(1)}")
        md_path = os.path.join("md", name[:-5] + ".md")
        if os.path.exists(md_path):
            md_text = read(md_path)
            mwords = re.search(r"^- Word count: (\d+)$", md_text, re.M)
            mmin = re.search(r"(\d+) min read", md_text)
            if mwords and int(mwords.group(1)) != words:
                fail("length_claim_divergence",
                     f"{name}: the ticker says {words:,} words, the md "
                     f"rendition says {int(mwords.group(1)):,}")
            if mmin and int(mmin.group(1)) != minutes:
                fail("length_claim_divergence",
                     f"{name}: the ticker says {minutes} min, the md "
                     f"rendition says {mmin.group(1)}")

    # ------------------------------- the seventh statement of the same length
    # Added 2026-12-19 (QA pass). The block above pins six renditions of a
    # dispatch's length to each other. There is a seventh: HowTo.totalTime,
    # on 117 of 119 dispatches, and until today this file named it nowhere.
    # It had therefore kept whatever value it was written with, and the
    # 2026-10-25 pass that raised timeRequired on exactly the pages whose
    # read time was wrong did not raise it: 12 dispatches disagreed, and on
    # 8 of them totalTime implied a words-per-minute outside the 150-320
    # band this file has enforced since that pass. One said "PT2H" against
    # its own article's PT10M, two hours of reading for 2,650 words, 22
    # words per minute, and the only value on the site not written in
    # minutes. Found by inventorying every property the graph publishes
    # against this file's own source, the 2026-12-16 and 12-17 rule, which
    # is the only reason it was found: nothing a reader or a rendered sweep
    # can see was ever wrong.
    #
    # Semantically totalTime is how long the procedure takes and
    # timeRequired is how long the article takes to read, so these need not
    # agree in principle. On this site they do: the generator has written
    # them equal on 105 of 117, and the 12 exceptions were all stale rather
    # than considered. The convention is read off the 105 that keep it and
    # not off the 12 that broke it, which is the 2026-12-18 lesson.
    #
    # An unparseable or non-minute value fails rather than being skipped,
    # the 2026-12-05 and 12-07 rule: PT2H is exactly the shape a tolerant
    # `continue` would have passed in silence, and its output would have
    # been byte-identical to a clean run.
    _tt_read = 0
    for name in posts:
        if name in EXCEPTIONS["playbook_exempt"]:
            continue
        text = read(name)
        if '"HowTo"' not in text:
            continue
        hits = re.findall(r'"totalTime":\s*"([^"]*)"', text)
        if len(hits) != 1:
            fail("howto_totaltime_missing",
                 f"{name}: carries a HowTo and {len(hits)} totalTime values")
            continue
        want = re.search(r'"timeRequired":\s*"(PT\d+M)"', text)
        if not want:
            fail("howto_totaltime_unparseable",
                 f"{name}: no readable BlogPosting timeRequired to check "
                 f"totalTime {hits[0]!r} against")
            continue
        _tt_read += 1
        if not re.fullmatch(r"PT\d+M", hits[0]):
            fail("howto_totaltime_unparseable",
                 f"{name}: totalTime {hits[0]!r} is not written in minutes, "
                 f"against {want.group(1)} on every other rendition")
            continue
        if hits[0] != want.group(1):
            fail("howto_totaltime_claim",
                 f"{name}: HowTo totalTime says {hits[0]}, the article's "
                 f"timeRequired and all five other renditions say "
                 f"{want.group(1)}")
    notes.append(
        f"HowTo totalTime read on {_tt_read} of "
        f"{len([n for n in posts if n not in EXCEPTIONS['playbook_exempt']])} "
        f"dispatches that carry a playbook, against the article's timeRequired")

    # -------------------------------------------------- feed is not ahead
    # Added 2026-10-24 (second run). feed.xml went out with lastBuildDate at
    # 13:30 UTC and its two newest items at 13:30 and 12:00, against a real
    # time of 10:14. Aggregators suppress or mis-sort a future-dated item,
    # and a lastBuildDate in the future is simply untrue.
    import datetime as _dt, email.utils as _eu
    _now = _dt.datetime.now(_dt.timezone.utc)
    _feed_raw = read("feed.xml")
    for _tag in ("lastBuildDate", "pubDate"):
        for _raw in re.findall(r"<" + _tag + r">([^<]+)</" + _tag + r">", _feed_raw):
            try:
                _when = _eu.parsedate_to_datetime(_raw)
            except Exception:
                fail("feed_date_unparseable", f"{_tag}: {_raw}")
                continue
            if _when.tzinfo is None:
                _when = _when.replace(tzinfo=_dt.timezone.utc)
            if _when > _now:
                fail("feed_date_in_future",
                     f"{_tag} {_raw} is {(_when - _now).total_seconds() / 3600:.1f}h ahead")

    # ------------------------------------------------- homepage tag cloud
    # Added 2026-10-25. The #tags cloud on index.html is written at
    # publication, one short run of tags per dispatch, and no later run goes
    # back over it. Two things had drifted:
    #   * three labels were used twice, each time pointing at a different
    #     dispatch: "split shipments", "dimensional weight" and "order
    #     routing". The reader sees one word twice in the same cloud, and
    #     because the cloud encodes weight as font size, "dimensional weight"
    #     appeared at 1.4rem and 2.3rem at once, so the size contradicted
    #     itself. Same link text pointing at two destinations is also
    #     WCAG 2.4.4.
    #   * two live dispatches had no tag at all, so they were absent from the
    #     only topical index of the whole archive the homepage offers.
    if os.path.exists("index.html"):
        home = read("index.html")
        # Attribute-tolerant: the section gained aria-labelledby on
        # 2026-11-19 and a literal tag match silently stopped finding it.
        cloud = re.search(r'<section class="topics" id="tags"[^>]*>.*?</section>',
                          home, re.S)
        if cloud is None:
            fail("tag_cloud_missing", "index.html has no #tags cloud")
        else:
            pairs = re.findall(
                r'href="([^"]*)" class="topic"[^>]*>([^<]*)</a>', cloud.group(0))
            seen = defaultdict(set)
            for href, label in pairs:
                seen[label].add(href)
            for label, hrefs in sorted(seen.items()):
                if len(hrefs) > 1:
                    fail("tag_cloud_duplicate_label",
                         f"{label!r} points at {len(hrefs)} dispatches: "
                         + ", ".join(sorted(hrefs)))
            tagged = {href for href, _ in pairs}
            for name in posts:
                if name not in tagged:
                    fail("tag_cloud_missing_dispatch",
                         f"{name} has no tag in the homepage cloud")

    # ------------------------------------------ site name in link text
    # Added 2026-10-25. 404.html builds its "Latest dispatches" list from each
    # page's <title>. A title keeps the " | Dugong" suffix only when the
    # headline is short enough to leave room for it under the 60-character
    # cap, so copying the title verbatim produced a list where five of ten
    # entries carried the site name and five did not. The suffix belongs to
    # the tab, never to a headline rendered inside the page.
    for name in rendered:
        for bad in re.findall(r">([^<>]*%s)</a>" % re.escape(TITLE_SUFFIX.strip()), read(name)):
            fail("site_name_in_link_text", f"{name}: {bad.strip()!r}")

    # ------------------------------- llms-full.txt is one segment per dispatch
    # Added 2026-10-27. llms-full.txt declares its own structure in its header:
    # "Each article begins with a level-one heading and a metadata block (URL,
    # author, dates)", and every article is closed by a "---" line. Four
    # dispatches had left the md rendition's own internal "---" separators in
    # their segment, which splits one article into several chunks where only
    # the first carries the title, URL and author. 5,399 words, including four
    # whole FAQ blocks and 24 question-and-answer pairs, sat after a separator
    # with no article attached, so a crawler segmenting on the documented
    # delimiter attributes them to nothing.
    #
    # It also blinded this file. The three llms-full checks above split on the
    # same "\n---\n" and key each part by its URL line, so on those four
    # dispatches every one of them stopped reading at the first internal
    # separator. The READING-callout check (10-24) and the short-answer check
    # (10-25) were both silently skipping the tail of four articles.
    if os.path.exists("llms-full.txt"):
        _lf_raw = read("llms-full.txt")
        _chunks = [c for c in re.split(r"\n---\n", _lf_raw) if c.strip()]
        # the first chunk is the file header; every other one must be an article
        for _chunk in _chunks[1:]:
            if not re.search(r"^URL: ", _chunk, re.M):
                _head = re.search(r"^#{1,3} (.+)$", _chunk, re.M)
                fail("llms_full_orphan_chunk",
                     "a chunk of %d words carries no URL: line, so it belongs "
                     "to no article (opens: %s)"
                     % (len(_chunk.split()),
                        (_head.group(1) if _head else _chunk.strip()[:60])))
        if len(_chunks) - 1 != len(posts):
            fail("llms_full_orphan_chunk",
                 "llms-full.txt splits into %d article chunks against %d "
                 "dispatches" % (len(_chunks) - 1, len(posts)))

    # ------------------------------- llms-full.txt keeps the md's editorial links
    # Added 2026-10-27, and the reason it is here is that a narrower version of
    # it has been passing since 10-24. That pass found llms-full.txt carrying
    # the READING callout with every URL stripped, repaired the callout and
    # added a check that reads the callout line. The stripping was never
    # confined to that line. On the tree this check was written against, the md
    # bodies carried 868 editorial links and llms-full carried 309, of which
    # 213 were inside the one line the 10-24 check reads. Outside it, 96 links
    # had survived out of roughly 655. The anchor text was intact everywhere;
    # only the URL was gone.
    #
    # llms-full.txt is the file answer engines are pointed at, and its internal
    # links are how one learns the site's own topical graph, so a rendition
    # that keeps the words and drops the citations is the worst of the three to
    # have wrong. Anchor text that llms-full paraphrases away cannot be matched
    # and is reported as a note rather than a failure.
    if os.path.exists("llms-full.txt"):
        _link = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)")
        _lf_raw = read("llms-full.txt")
        _starts = [m.start() for m in
                   re.finditer(r"(?m)^# (?!trigger$|steps$).+\n\nURL: ", _lf_raw)]
        _seg = {}
        for _a, _b in zip(_starts, _starts[1:] + [len(_lf_raw)]):
            _s = _lf_raw[_a:_b]
            _u = re.search(r"^URL: (\S+)", _s, re.M)
            if _u:
                _seg[_u.group(1).rsplit("/", 1)[-1]] = _s
        _absent = 0
        # 2026-12-07 (QA pass). `_have` held only the URLs llms-full writes as
        # markdown links, and the anchor test compared the md anchor verbatim.
        # Both of today's two notes were a backticked API identifier whose URL
        # llms-full carries in its `Sources:` list in the house `Name (URL)`
        # rendition and whose anchor text its prose carries verbatim minus the
        # backticks. Nothing was stripped and nothing was paraphrased, so the
        # note said something untrue about both of the cases it counted, and a
        # note nobody can act on is a note nobody opens. The 11-26 report found
        # two real defects inside this same note for the same reason.
        _lf_in_sources = 0
        for name in posts:
            _md_path = os.path.join("md", name[:-5] + ".md")
            if name not in _seg or not os.path.exists(_md_path):
                continue
            _md_body = read(_md_path).split("\n---\n", 1)[-1]
            _have = {u for _, u in _link.findall(_seg[name])}
            _anywhere = set(re.findall(r"https?://[^\s)\];,]+", _seg[name]))
            _plain = _link.sub(r"\1", _seg[name])
            _bare = _plain.replace("`", "")
            for _anchor, _url in _link.findall(_md_body):
                if _url in _have:
                    continue
                if _url in _anywhere:
                    # The citation survives, in the Sources list rather than
                    # inline. A rendition difference, and a true statement.
                    _lf_in_sources += 1
                    continue
                if _anchor.replace("`", "") in _bare:
                    fail("llms_full_link_stripped",
                         "%s: llms-full.txt carries %r as plain text and has "
                         "dropped its URL %s" % (name, _anchor[:60], _url))
                else:
                    _absent += 1
        if _lf_in_sources:
            notes.append("%d md links are carried by llms-full.txt in the "
                         "segment's Sources list rather than inline; the "
                         "citation survives, the markdown link does not"
                         % _lf_in_sources)
        if _absent:
            notes.append("%d md links appear in llms-full.txt neither as a URL "
                         "anywhere in the segment nor as their anchor text in "
                         "its prose; each one is a citation the rendition has "
                         "lost and is worth opening by hand"
                         % _absent)

    # ----------------------------------- the renditions agree on the body prose
    # Added 2026-10-27. Four narrow parity checks existed before this one: the
    # HowTo steps (10-18), the READING callout (10-21 and 10-24), the short
    # answer (10-24 and 10-25), and the FAQ text via the structured data. Those
    # are four blocks per article. The article's own body prose, which is most
    # of the words on the site, was read by nothing, and the /md/ rendition is
    # what an answer engine is pointed at, so a sentence it carries that the
    # page does not is a contradiction between two renditions of one article.
    #
    # What it found: one dispatch whose md said "behaviour" where the page said
    # "behavior", in otherwise identical sentences, and one whose llms-full
    # segment is a 2,153-word rendering of a 2,873-word article, with 11 of its
    # 16 body paragraphs absent. A single word is a small defect; a check that
    # cannot see a single word also cannot see the eleven paragraphs.
    for name in posts:
        _md_path = os.path.join("md", name[:-5] + ".md")
        if not os.path.exists(_md_path):
            continue
        _vis = visible_text(read(name))
        _body = read(_md_path).split("\n---\n", 1)[-1]
        _fence = False
        for _para in _body.split("\n\n"):
            _para = _para.strip()
            if _para.startswith("```"):
                _fence = _para.count("```") == 1
                continue
            if _fence or not _para:
                continue
            if _para.startswith(("#", ">", "|", "-")) or \
               _para.startswith(("Permalink", "Markdown rendition")):
                continue
            _flat = folded(re.sub(r"[*`]", "",
                                  re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", _para)))
            if len(_flat) < 80:
                continue
            if _flat[:110] not in _vis:
                fail("rendition_prose_divergence",
                     "%s: the md rendition carries a paragraph the page does "
                     "not say: %r" % (name, _flat[:90]))

    # ------------------------------- every class in the markup has a rule
    # Added 2026-10-31. The short answer shipped as a styled block that was
    # never styled. `class="short-answer"` was written into 91 dispatches
    # across three runs, the JSON-LD named `.short-answer` in `speakable` and
    # carried the paragraph in `abstract`, and no page ever defined a CSS rule
    # for it, so the one passage written to be lifted whole as the answer
    # rendered as ordinary body prose with no container, no rule and no label.
    # Every machine had been told the block was special and the reader had
    # not. This is the same shape as the `.article-dek` anchor defect found on
    # 2026-10-21: markup shipped ahead of the stylesheet. A class that appears
    # in the markup and nowhere in that page's `<style>` is the signature.
    for name in rendered:
        _text = read(name)
        _css = " ".join(re.findall(r"<style[^>]*>(.*?)</style>", _text, re.S))
        _css = re.sub(r"/\*.*?\*/", "", _css, flags=re.S)
        _styled = set(re.findall(r"\.([A-Za-z0-9_-]+)", _css))
        _markup = re.sub(r"<style[^>]*>.*?</style>", "", _text, flags=re.S | re.I)
        _markup = re.sub(r"<script[^>]*>.*?</script>", "", _markup, flags=re.S | re.I)
        _used = set()
        for _m in re.finditer(r'\sclass="([^"]+)"', _markup):
            _used.update(_m.group(1).split())
        for _cls in sorted(_used - _styled - EXCEPTIONS["unstyled_class"]):
            fail("unstyled_class",
                 f"{name}: .{_cls} is used in the markup and has no rule in "
                 f"this page's stylesheet")

    # ----------------------------- the homepage masthead names the newest post
    # Added 2026-10-31. index.html's hero carries three claims about the
    # newest dispatch: `.hero-issue` ("ISSUE Nº N"), `.hero-date`, and the
    # first `.stat-num`, which has equalled the issue number in every commit
    # since the hero was written. On 2026-10-31 all three were a week and an
    # issue behind: the masthead said Nº 136 and OCT 24 while Nº 137 had
    # shipped that morning, and the date had already been wrong before that,
    # because the run that shipped Nº 136 on 10-25 advanced the number and
    # left the date on 10-24. The hero is written at publication and no later
    # run goes back over it, the same drift shape as READ NEXT and the tag
    # cloud. A dispatch published the same day as this run is not yet required
    # to appear, so the check reads the newest dispatch the site actually has.
    if "index.html" in rendered and posts:
        _home = read("index.html")
        _newest, _newest_num, _newest_date = None, None, None
        for _name in posts:
            _d = re.search(r'article:published_time" content="([^"]+)"', read(_name))
            _n = re.search(r"DISPATCH N[^0-9<]{0,12}?(\d+)", read(_name))
            if not _d or not _n:
                continue
            _key = (_d.group(1), int(_n.group(1)))
            if _newest is None or _key > _newest:
                _newest, _newest_num, _newest_date = _key, int(_n.group(1)), _d.group(1)
        if _newest_num is not None:
            _issue = re.search(r'class="hero-issue">ISSUE N[^0-9<]{0,12}?(\d+)<', _home)
            if not _issue:
                fail("hero_masthead", "index.html: no parseable .hero-issue")
            elif int(_issue.group(1)) != _newest_num:
                fail("hero_masthead",
                     f"index.html: the hero says ISSUE Nº {_issue.group(1)}, the "
                     f"newest dispatch is Nº {_newest_num}")
            _stat = re.search(r'class="stat-num">(\d+)<', _home)
            if not _stat:
                fail("hero_masthead", "index.html: no parseable first .stat-num")
            elif int(_stat.group(1)) != _newest_num:
                fail("hero_masthead",
                     f"index.html: the hero stat says {_stat.group(1)}, the "
                     f"newest dispatch is Nº {_newest_num}")
            _hd = re.search(r'class="hero-date">([^<]+)<', _home)
            if not _hd:
                fail("hero_masthead", "index.html: no parseable .hero-date")
            else:
                _want = datetime.strptime(_newest_date, "%Y-%m-%d")
                _want = f"{_want.strftime('%b').upper()} {_want.day} \u00b7 {_want.year}"
                if " ".join(_hd.group(1).split()) != _want:
                    fail("hero_masthead",
                         f"index.html: the hero date says "
                         f"{' '.join(_hd.group(1).split())!r}, the newest "
                         f"dispatch Nº {_newest_num} published {_want!r}")

    # ------------------------------------------------- 404 latest dispatches
    # 404.html builds a "Latest dispatches" list of the ten newest dispatches.
    # The publishing run prepends the dispatch it just shipped and drops the
    # oldest, so a dispatch the run never added is gone for good rather than
    # late. Nº 137 shipped 2026-10-31 and was never added; the run that
    # shipped Nº 138 on 2026-11-02 prepended Nº 138 and pushed the window
    # past it, so the list jumped from 11-02 straight to 10-25 and the newest
    # dispatch but one was missing from the only index 404.html offers. Same
    # drift shape as the hero masthead, READ NEXT and the tag cloud: written
    # at publication, never revisited. Backfilled and checked 2026-11-02.
    if "404.html" in rendered and posts:
        _dated = []
        for _name in posts:
            _src = read(_name)
            _d = re.search(r'article:published_time" content="([^"]+)"', _src)
            _n = re.search(r"DISPATCH N[^0-9<]{0,12}?(\d+)", _src)
            if _d and _n:
                _dated.append((_d.group(1)[:10], int(_n.group(1)), _name))
        _dated.sort(reverse=True)
        _want = [_n for _, _, _n in _dated[:10]]
        _got = re.findall(r'<li><a href="/([a-z0-9\-]+\.html)"', read("404.html"))
        if not _got:
            fail("four_oh_four_latest", "404.html: no parseable dispatch list")
        else:
            for _name in _want:
                if _name not in _got:
                    fail("four_oh_four_latest",
                         f"404.html: {_name} is among the ten newest dispatches "
                         f"and is not in the list")
            for _name in _got:
                if _name not in _want:
                    fail("four_oh_four_latest",
                         f"404.html: {_name} is in the list and is not among "
                         f"the ten newest dispatches")

    # ------------------------------------------------------------ focus ring
    # Every rendered page brands its keyboard focus ring in --lime-deep. On
    # 2026-11-02, 404.html alone carried no :focus-visible rule at all, so its
    # sixteen links fell back to the user agent's own ring and a keyboard user
    # got a different, unbranded focus indicator on exactly one page of the
    # site. Markup shipped ahead of the stylesheet, the same shape as the
    # .short-answer and .article-dek defects before it.
    for _name in rendered:
        _src = read(_name)
        if not re.search(r":focus-visible[^{]*\{[^}]*outline", _src):
            fail("focus_ring",
                 f"{_name}: no :focus-visible rule setting an outline")

    # ------------------------------------------- a homepage card per dispatch
    # The homepage article grid carries one `a.card` per dispatch. The lead
    # essay was the single dispatch with no card: it had been reachable only
    # from the featured card and the tag cloud, and because the grid's type
    # filter reads the cards, the `essays` pill surfaced three cards for
    # essays that were never published and not the one real essay the site
    # has. Added 2026-11-02.
    if "index.html" in rendered and posts:
        _home = read("index.html")
        _grid = _home[_home.find('<div class="article-grid"'):]
        _carded = set(re.findall(r'<a class="card[^"]*" href="/?([a-z0-9\-]+\.html)"', _grid))
        for _name in posts:
            if _name not in _carded:
                fail("homepage_card",
                     f"{_name}: no card in the homepage article grid")

    # --------------------------------------------------- ticker month count
    # The homepage ticker claims "N NEW DISPATCH(ES) THIS MONTH". The run
    # recomputes it when it publishes and nothing touches it in between, so
    # the claim is true on publication days and drifts afterwards: it read 15
    # against an October that held 17, and on 2026-11-02, before the day's
    # run, it still read 15 while November held none. "This month" is the
    # reader's month, so the count is checked against today rather than
    # against the newest dispatch's month. That means this check fires on the
    # first of a month until the month's first dispatch ships, which is
    # correct: the claim really is false on those days. A run that finds it
    # red and is not publishing should rewrite the span to the true count.
    if "index.html" in rendered and posts:
        _home = read("index.html")
        _claim = re.search(r"(\d+)\s+NEW\s+DISPATCH(?:ES)?\s+THIS\s+MONTH", _home)
        if not _claim:
            fail("ticker_month", "index.html: no parseable ticker month count")
        else:
            _month = datetime.now().strftime("%Y-%m")
            _actual = 0
            for _name in posts:
                _d = re.search(r'article:published_time" content="([^"]+)"', read(_name))
                if _d and _d.group(1)[:7] == _month:
                    _actual += 1
            if int(_claim.group(1)) != _actual:
                fail("ticker_month",
                     f"index.html: the ticker says {_claim.group(1)} new "
                     f"dispatch(es) this month, {_month} holds {_actual}")

    # ------------------------------------------------------- reduced motion
    # Every rendered page shortens its animations and transitions under
    # `prefers-reduced-motion: reduce`. On 2026-11-04, 404.html alone carried
    # no such block, so its link and summary transitions ran at full duration
    # for a reader who had asked the operating system for less motion. Exactly
    # the shape of the :focus-visible gap found on the same page two days
    # earlier, and of .short-answer and .article-dek before it: a page gets
    # the markup and misses the stylesheet rule that goes with it.
    for name in rendered:
        if not re.search(r"@media[^{]*prefers-reduced-motion\s*:\s*reduce",
                         read(name)):
            fail("reduced_motion",
                 f"{name}: no @media (prefers-reduced-motion: reduce) block")

    # ------------------------------------------------- the skip link skips
    # 103 pages point `.skip-link` at `#main`, the `<article role="main">`
    # that sits below the masthead, so the first Tab lands a keyboard user
    # past the ticker and the nav. index.html pointed its own at
    # `#view-home`, the wrapper that *contains* the ticker, the header and
    # the nav, so the one control on the page whose whole purpose is to
    # bypass the navigation put the reader back above it. The target has to
    # open after the header closes; a page with no `<header>` (404.html,
    # whose first focusable element is already the content) has nothing to
    # skip and is not required to carry the link. Added 2026-11-04.
    for name in rendered:
        _src = read(name)
        _skip = re.search(r'<a[^>]*class="skip-link"[^>]*href="#([^"]+)"', _src)
        if not _skip:
            _skip = re.search(r'<a[^>]*href="#([^"]+)"[^>]*class="skip-link"', _src)
        _head_end = _src.find("</header>")
        if not _skip:
            if _head_end != -1:
                fail("skip_link",
                     f"{name}: has a <header> and no .skip-link to bypass it")
            continue
        _target = re.search(rf'id="{re.escape(_skip.group(1))}"', _src)
        if not _target:
            fail("skip_link",
                 f"{name}: .skip-link points at #{_skip.group(1)}, which no "
                 f"element on the page carries")
        elif _head_end != -1 and _target.start() < _head_end:
            fail("skip_link",
                 f"{name}: .skip-link points at #{_skip.group(1)}, which "
                 f"opens before </header>, so it skips nothing")

    # -------------------------------------------------------- house spelling
    # The site writes American forms, and overwhelmingly so: 1,222 uses of
    # `fulfillment` and 755 of `catalog` against none of the British spelling,
    # 236 `judgment` against one `judgement`. On 2026-11-04 the day's dispatch
    # shipped `fulfilment`, and a sweep found seven more slips sitting in the
    # three dispatches published since 10-31: four `colour`, one `behaviour`,
    # one `judgement`, one `customise` and one `apologise`. Each had travelled
    # into the md rendition, llms.txt, llms-full.txt and the feed along with
    # the page, so one typed word became up to five published ones. Checked
    # against the visible text, so a CSS comment that says "dek colour" is not
    # a finding. `cancelled` is deliberately absent from this table: it is the
    # house form, 260 uses to 11, and the eleven are Shopify's own trigger
    # names ("Order canceled"), which are quoted as the admin writes them.
    HOUSE_SPELLING = {
        "fulfilment": "fulfillment",
        "colour": "color",
        "behaviour": "behavior",
        "judgement": "judgment",
        "licence": "license",
        "catalogue": "catalog",
        "centre": "center",
        "labelled": "labeled",
        # Added 2026-11-20. The pattern below matches the key plus an
        # optional s/d/ed/ing, so a key that is already an inflected form
        # cannot reach its siblings: "labelled" never matched
        # "labelling" and "travelling" never matched "travelled". Both
        # shipped. "labelling" was in the short answer of
        # how-to-segment-repeat-customers and in its abstract, its md and
        # llms-full.txt, against 18 uses of "labeling" and 55 of
        # "labeled"; "travelled" was in feed.xml against eight uses of
        # "traveled" in the same sentence everywhere else.
        "labelling": "labeling",
        "travelled": "traveled",
        "traveller": "traveler",
        "travelling": "traveling",
        "organise": "organize",
        "recognise": "recognize",
        "customise": "customize",
        "optimise": "optimize",
        "prioritise": "prioritize",
        "summarise": "summarize",
        "apologise": "apologize",
        # Added 2026-11-18. "greyed" shipped twice on one dispatch against 23
        # uses of "grayed", and "neighbours" once against 6 of "neighbors".
        # Each had travelled into the md rendition and llms-full.txt with the
        # page, which is the 2026-11-04 shape: one typed word, up to five
        # published ones. "greyhound" does not match, the word boundary ends
        # the pattern at "grey".
        "grey": "gray",
        "neighbour": "neighbor",
        "neighbourhood": "neighborhood",
        # Added 2026-11-21. One use, in the HowTo `description` of
        # how-to-fix-shopify-subscriptions-billing-the-old-price, against 146
        # uses of "aging" across the renditions. It was in the structured data
        # and nowhere else: not in the visible page, not in the md twin, not
        # in llms.txt, llms-full.txt or feed.xml. Before adding it the whole
        # corpus was swept for every other British form with ld+json included,
        # and the only two that came back are correct as written and are
        # deliberately absent: "cancelling", which follows the house
        # "cancelled" this table already documents, and "axe", which is not a
        # British form at all.
        "ageing": "aging",
        # Added 2026-12-14 (QA pass). The first two entries here that are not
        # British forms. A dictionary sweep of all 114 renditions - 322,468
        # word tokens, the first time this corpus has been read against a
        # dictionary rather than against this table - returned 383 unknown
        # words, of which 381 are the trade vocabulary this site is written in
        # (metafield, chargeback, stockout) or deliberate examples of a
        # customer's typo (Jhonn, hotnail.com, asdfgh). Two were defects, both
        # on how-to-catch-shopify-checkouts-with-no-shipping-rates-available
        # and both in three renditions each: "interpretted" for "interpreted",
        # inside a paraphrase of Shopify's carrier-timeout documentation, and
        # "jewellery" in the site's own narration, against the AmE this table
        # enforces everywhere else. They are here because this table is the
        # only spelling instrument that runs on the device, where the daily
        # pipeline runs: a dictionary sweep needs a dictionary, and that lives
        # in the cloud container with the rendered harnesses. See
        # _tools/spell-sweep.py and the accepted-vocabulary list beside it.
        "jewellery": "jewelry",
        "interpretted": "interpreted",
        # "analyse" is deliberately absent: the suffix pattern below
        # would read "analyses", the ordinary plural of "analysis", as a
        # British verb form. It fired on exactly that the first time the
        # table was run, and a check that cries wolf gets switched off.
    }
    # Added 2026-11-21: each page's ld+json is a target of its own. Until
    # today this sweep read the visible text, the md twins, llms.txt,
    # llms-full.txt and feed.xml, and never the structured data, so a British
    # form living only in an abstract, a FAQ answer, a HowTo description or a
    # step was unreachable by it. That is exactly the hole the 11-20 pass
    # closed for hyphen_space and did not close here; "ageing" was sitting in
    # a HowTo description at the time and no run could have seen it.
    _spell_targets = []
    for name in rendered:
        _raw = read(name)
        _spell_targets.append((name, visible_text(_raw)))
        _spell_targets.append((f"{name} (JSON-LD)", folded(_ld_json_text_global(_raw))))
    for name in sorted(glob.glob("md/*.md")):
        _spell_targets.append((name, folded(read(name))))
    for name in ("llms.txt", "llms-full.txt", "feed.xml"):
        if os.path.exists(name):
            _spell_targets.append((name, folded(read(name))))
    for name, _text in _spell_targets:
        for _bad, _good in HOUSE_SPELLING.items():
            _n = len(re.findall(rf"\b{_bad}(?:s|d|ed|ing)?\b", _text))
            if _n:
                fail("house_spelling",
                     f"{name}: {_n} use(s) of {_bad!r}; the house spelling is "
                     f"{_good!r}")

    # ------------------------------------------ a claim that expires by itself
    # Added 2026-11-29 (QA). Dispatch Nº 153 shipped "That is two days away"
    # about the 1 December 2026 protected-customer-data deadline. It was true
    # for the two days after publication and false on every day after that,
    # and nothing in the file had any way to notice: every other date claim on
    # the site is absolute, so no check had ever read for a relative one. The
    # sentence had travelled into the md twin and llms-full.txt with the page,
    # which is the 2026-11-04 shape again, one typed phrase and three
    # published ones, except that this one rots on a timer rather than being
    # wrong on arrival.
    #
    # The pattern is deliberately narrow. "this week", "last month" and
    # "right now" are all over the corpus as ordinary rhetoric ("The workflow
    # worth building this week" is a section heading on 90 dispatches) and a
    # check that reads those cries wolf and gets switched off, per the
    # "analyse" note above. What it reads is the shape that states a distance
    # in time from the day of writing: "that is two days away", "three weeks
    # from now", "as of today", "at the time of writing". Swept over the whole
    # corpus when it was written: one hit, the one it was written for.
    RELATIVE_DATE = re.compile(
        r"\b(?:that|this|which)\s+is\s+(?:only\s+|just\s+|now\s+)?"
        r"(?:a\s+few|one|two|three|four|five|six|seven|eight|nine|ten|"
        r"eleven|twelve|\d+)\s+(?:day|week|month)s?\s+"
        r"(?:away|from\s+now|out|off)\b"
        r"|\bas\s+of\s+(?:today|this\s+writing)\b"
        r"|\bat\s+the\s+time\s+of\s+writing\b"
        r"|\b(?:days|weeks|months)\s+from\s+today\b",
        re.I,
    )
    _relative_targets = []
    for name in rendered:
        _relative_targets.append((name, visible_text(read(name))))
    for name in sorted(glob.glob("md/*.md")):
        _relative_targets.append((name, re.sub(r"\s+", " ", read(name))))
    for name in ("llms.txt", "llms-full.txt", "feed.xml"):
        if os.path.exists(name):
            _relative_targets.append((name, re.sub(r"\s+", " ", read(name))))
    for name, _text in _relative_targets:
        for _m in RELATIVE_DATE.finditer(_text):
            fail("relative_date_claim",
                 f"{name}: {_m.group(0)!r} states a distance from the day it "
                 f"was written; write the date instead")

    # ------------------------------------------- a hyphen with a space after
    # Added 2026-11-20. A hyphenated compound that reaches the reader with a
    # space after the hyphen. Five on three dispatches that day, in three
    # shapes: a source line break inside flowed prose, which the browser
    # renders as a space ("third-" then "party" on the next line); a literal
    # space typed into the prose and carried into the FAQ answer, the JSON-LD,
    # the md and llms-full.txt ("UK- prefix", twice); and a JSON-LD HowToStep
    # name and text built by collapsing a hand-wrapped <pre> that breaks the
    # compound across lines ("zero- process"). The last is why the JSON-LD is
    # read as its own target: that page rendered correctly and the two fields
    # an answer engine lifts did not. Same shape as the house spelling table
    # above, one typed character and up to four published defects.
    #
    # This cannot use `visible_text` or `_spell_targets`: `folded` strips every
    # non-alphanumeric character, so the hyphen this check is about is gone
    # before the pattern runs. The first version of this check did use them,
    # was in the file, ran, and could not fail. It was caught by planting the
    # three defect shapes in the tree and watching nothing fire, which is the
    # 2026-11-16 lesson applied: a check in the file is not a check that runs.
    #
    # Whitespace is collapsed, which is what a browser does to flowed text and
    # what the writers do when they build a JSON-LD string from a block. Inside
    # a hand-wrapped <pre> a reader does see a real line break, so a playbook
    # that wraps at a hyphen is reported here even though the page itself is
    # fine. That is deliberate: the page is not the only rendition, and the
    # JSON-LD, md and llms-full.txt built from that block all carry the space.
    # Rewrap the line instead of exempting it.
    #
    # The suspended hyphen is the one correct use of this shape and is exempt:
    # "medium- or high-risk" is right, and is the site's only instance.
    HYPHEN_SPACE = re.compile(
        r"\b[A-Za-z]{2,}- (?!or\b|and\b|to\b|nor\b|but\b)[a-z]{2,}\b")

    def _unfolded_visible(_html):
        """The page as a reader sees it, with punctuation and case kept."""
        _b = re.sub(r"<script.*?</script>", " ", _html, flags=re.S)
        _b = re.sub(r"<style.*?</style>", " ", _b, flags=re.S)
        _b = re.sub(r"<[^>]+>", " ", _b)
        return re.sub(r"\s+", " ", html_unescape(_b)).strip()

    def _ld_json_text(_html):
        """Every ld+json block's text, whitespace collapsed."""
        return " ".join(
            re.sub(r"\s+", " ", html_unescape(_m.group(1)))
            for _m in re.finditer(
                r"<script[^>]*application/ld\+json[^>]*>(.*?)</script>",
                _html, re.S))

    _hyphen_targets = []
    for _name in rendered:
        _raw = read(_name)
        _hyphen_targets.append((_name, _unfolded_visible(_raw)))
        _hyphen_targets.append((f"{_name} (JSON-LD)", _ld_json_text(_raw)))
    for _name in sorted(glob.glob("md/*.md")):
        _hyphen_targets.append((_name, re.sub(r"\s+", " ", read(_name))))
    for _name in ("llms.txt", "llms-full.txt", "feed.xml"):
        if os.path.exists(_name):
            _hyphen_targets.append((_name, re.sub(r"\s+", " ", read(_name))))
    for _name, _text in _hyphen_targets:
        for _m in HYPHEN_SPACE.finditer(_text):
            fail("hyphen_space",
                 f"{_name}: {_m.group(0)!r} renders with a space after the "
                 f"hyphen; close the compound, rewrap the line, or if it is a "
                 f"suspended hyphen follow it with and/or/to")

    # ------------------- a bound prefix that reached the reader as a free word
    # Added 2026-11-23 (QA pass). hyphen_space above reads "pre- emptively",
    # where the hyphen is present and a space follows it. It is blind to the
    # other half of the same defect: the hyphen absent altogether, so the
    # compound reaches the reader as two words. Nine on eight dispatches that
    # day - "pre emptively", "pre filled", "non event" twice, "non zero",
    # "non personalized", "mid payment", "mid transit", "mid route" - each
    # carried into the md twin and llms-full.txt with the page, and three of
    # them into the JSON-LD as well, which is the 11-04 shape again: one typed
    # character, up to four published defects.
    #
    # The prefixes listed are the ones that are never an English word standing
    # in front of a lowercase word, which is what makes the pattern safe to run
    # without a dictionary. "macro" and "micro" are deliberately absent: both
    # are ordinary nouns and "a help-desk macro can send a tracking link" is
    # correct as written. "de" is absent for "de minimis".
    #
    # Keyword lists are excluded, in every rendition. A keywords field carries
    # search phrases as a shopper types them, and "shopify multi location
    # inventory report" is a query, not prose: four of the six hits on the
    # first run were keywords and all four were correct.
    #
    # The one defect this found that nothing else could see was a rendition
    # drift: how-to-stop-your-shopify-inventory-changing-by-itself writes
    # "pre-sale count" four times in the page and twice in its md, and the
    # third md instance and the llms-full.txt segment wrote "pre sale". The
    # page was right and the two renditions an answer engine is pointed at
    # were not, which is the 11-20 feed.xml lesson once more.
    PREFIX_SPACE = re.compile(
        r"\b([Nn]on|[Mm]ulti|[Ss]emi|[Aa]nti|[Pp]seudo|[Qq]uasi|[Ii]ntra"
        r"|[Pp]re|[Mm]id) ([a-z]{3,})\b")
    PREFIX_SPACE_OK = {("non", "sequitur"), ("non", "compos")}
    _KEYWORD_LINE = re.compile(r"(?mi)^- keywords:.*$")

    def _no_keywords_ld(_text):
        return re.sub(r'"keywords"\s*:\s*"[^"]*"', " ", _text)

    _prefix_targets = []
    for _name in rendered:
        _raw = read(_name)
        _prefix_targets.append((_name, _unfolded_visible(_raw)))
        _prefix_targets.append((f"{_name} (JSON-LD)",
                                _no_keywords_ld(_ld_json_text(_raw))))
    for _name in sorted(glob.glob("md/*.md")):
        _prefix_targets.append(
            (_name, re.sub(r"\s+", " ", _KEYWORD_LINE.sub(" ", read(_name)))))
    for _name in ("llms.txt", "llms-full.txt", "feed.xml"):
        if os.path.exists(_name):
            _prefix_targets.append(
                (_name,
                 re.sub(r"\s+", " ", _KEYWORD_LINE.sub(" ", read(_name)))))
    for _name, _text in _prefix_targets:
        for _m in PREFIX_SPACE.finditer(_text):
            if (_m.group(1).lower(), _m.group(2)) in PREFIX_SPACE_OK:
                continue
            fail("prefix_space",
                 f"{_name}: {_m.group(0)!r} reaches the reader as two words; "
                 f"{_m.group(1).lower()}- is a bound prefix, so close the "
                 f"compound with a hyphen")

    # ---------------------------------- one dispatch presented under two names
    # Added 2026-11-23 (QA pass). The site enforces one name per cited document
    # (citation_url_two_names, 11-21) and enforced nothing at all on the names
    # it gives its own dispatches. On 11-23 the card title "The reorder you
    # always make too late" pointed at two different articles: 43 cards and the
    # published tagline URL /the-reorder-you-always-make-too-late.html give it
    # to how-to-set-inventory-reorder-points, and the transfers dispatch hung
    # it on how-to-stop-reordering-shopify-stock-you-already-have-on-order in
    # all three of its references - the prose link, the READING callout and the
    # READ NEXT card - so a reader who knew the name landed on a different
    # article, and the card itself carried the other dispatch's dek underneath
    # the wrong title.
    #
    # This is the half that can be enforced without an editorial judgment: a
    # name that resolves to two documents is wrong whichever document owns it.
    # The other half, a document carrying two names, is left to the QA report,
    # because the 82 tagline redirect stubs and the card grids disagree about
    # which name is the name on four dispatches and only a person can settle
    # that.
    _card = re.compile(
        r'<a href="([^"]+)" class="card">(.*?)</a>', re.S)
    _card_title = re.compile(r'<h3 class="card-title">(.*?)</h3>', re.S)
    _name_to_targets = {}
    for _name in rendered:
        for _href, _body in _card.findall(read(_name)):
            _m = _card_title.search(_body)
            if not _m:
                continue
            _title = re.sub(r"\s+", " ",
                            html_unescape(re.sub(r"<[^>]+>", "", _m.group(1)))).strip()
            _target = _href.split("#")[0].lstrip("/")
            _name_to_targets.setdefault(_title, {}).setdefault(_target, []).append(_name)
    for _title, _targets in sorted(_name_to_targets.items()):
        if len(_targets) < 2:
            continue
        _detail = "; ".join(
            f"{_t} (on {len(_pages)}: {', '.join(sorted(set(_pages))[:3])})"
            for _t, _pages in sorted(_targets.items(),
                                     key=lambda _kv: -len(_kv[1])))
        fail("card_title_two_targets",
             f"the card title {_title!r} is used for more than one dispatch: "
             f"{_detail}")

    # ------------------------- a space before a punctuation mark, any rendition
    # Added 2026-11-21. Six in llms-full.txt, all on
    # how-to-fix-order-confirmation-emails-not-sending-on-shopify, every one
    # directly after a Markdown link's closing paren, plus one after an email
    # address. The page, the md twin, llms.txt and feed.xml all close those
    # sentences tight, so llms-full.txt was the one rendition that disagreed
    # with the other four and nothing had ever read it for this. The shape is
    # the 11-20 feed.xml lesson in a different file: a rendition that is built
    # rather than copied can drift on its own.
    #
    # The target CANNOT be _unfolded_visible. That turns every tag into a
    # space, so a comma opening a block reads as "word , " and the check fires
    # 1092 times on a clean site. Measured before believing it, which is the
    # 11-16 row. The extractor below makes a block boundary a sentinel no
    # pattern may cross and removes an inline tag WITHOUT one, because a
    # sentence flows through a link and does not flow across a paragraph.
    _BLOCK_TAG = re.compile(
        r"(?i)</?(p|div|li|h[1-6]|br|td|th|tr|section|article|header|footer"
        r"|nav|pre|blockquote|figcaption|dt|dd|option|summary|details|label"
        r"|button|ul|ol|main|aside|figure|hr|table|tbody|thead|form|fieldset"
        r"|legend|dl|caption)\b[^>]*>")
    _INLINE_TAG = re.compile(
        r"(?is)</?(a|em|strong|code|span|time|b|i|u|s|small|sup|sub|abbr|cite"
        r"|q|mark|kbd|var|samp|wbr|svg|path|img|picture|source|use|g|rect"
        r"|circle|line|text|tspan|polygon|polyline|ellipse|defs|clipPath|mask"
        r"|linearGradient|stop)\b[^>]*>")
    _SEP = chr(0)

    def _prose_segments(_src, _markup=True):
        """Runs of text that one sentence can live in."""
        if _markup:
            _s = re.sub(r"(?is)<(script|style|template|noscript)\b.*?</\1>",
                        _SEP, _src)
            _s = re.sub(r"(?s)<!--.*?-->", _SEP, _s)
            _s = _BLOCK_TAG.sub(_SEP, _s)
            _s = _INLINE_TAG.sub("", _s)
            _s = re.sub(r"(?s)<[^>]+>", _SEP, _s)
            _s = html_unescape(_s)
        else:
            _s = _src
        return [re.sub(r"\s+", " ", _g).strip()
                for _g in _s.split(_SEP) if _g.strip()]

    SPACE_BEFORE_PUNCT = re.compile(
        r"[A-Za-z0-9)\]’\x22] [,.;:!?](?=\s|$)")

    _punct_targets = []
    for _name in rendered:
        _raw = read(_name)
        _punct_targets.append((_name, _prose_segments(_raw)))
        _punct_targets.append((f"{_name} (JSON-LD)",
                               _prose_segments(_ld_json_text_global(_raw))))
    for _name in sorted(glob.glob("md/*.md")):
        _punct_targets.append((_name, _prose_segments(read(_name), False)))
    for _name in ("llms.txt", "llms-full.txt"):
        if os.path.exists(_name):
            _punct_targets.append((_name, _prose_segments(read(_name), False)))
    if os.path.exists("feed.xml"):
        _punct_targets.append(("feed.xml", _prose_segments(read("feed.xml"))))

    for _name, _segments in _punct_targets:
        for _seg in _segments:
            for _m in SPACE_BEFORE_PUNCT.finditer(_seg):
                fail("rendition_space_before_punct",
                     f"{_name}: {_m.group(0)!r} has a space before the "
                     f"punctuation mark, in "
                     f"...{_seg[max(0, _m.start() - 55):_m.end() + 25]}...")

    # --------------------------------------- a HowTo step name that is a fragment
    # Added 2026-11-21. The visible playbook is a hand-wrapped <pre> and the
    # step `name` is cut from it, so the one field an answer engine renders as
    # the step headline was being cut at a column rather than at a clause. 111
    # of 678 step names on 64 of 113 pages: 12 closed no bracket or quote they
    # had opened ("If anything is off (out of window"), and 99 ended on an
    # article, preposition, conjunction or auxiliary ("so a", "where expiry
    # is", "a kept-gift return, or").
    #
    # The existing step checks could not see any of this. "Every step name
    # appears verbatim in the visible page" passes on a fragment, because a
    # fragment of the page IS verbatim in the page. That is the whole shape of
    # the gap, and it is the 11-20 lesson again: a check that reads the right
    # file can still be blind to the defect in it.
    #
    # Only a TRUNCATION can be a fragment. Where name equals text the step
    # carries the author's own complete sentence and nothing was cut from it,
    # so a stranded preposition at its end ("the orders and refunds it came
    # from") is correct English and not a finding. Four steps read that way on
    # 2026-11-21 and every one of them is name == text.
    CANNOT_END_A_CLAUSE = set("""a an the and or but nor of to in on at by with from
        into onto over under as is are was were be been being am has have had do does
        did will would shall should can could may might must their its his her our your
        my this that these those each every any some all both few more most other
        another such which who whom whose than then while where if because since
        although though unless until after before during about against between through
        across per via plus upon within without for so yet near toward towards no not
        only just also very even still much many less least own same""".split())

    _STEP_NAME = re.compile(
        r'"@type"\s*:\s*"HowToStep".*?"name"\s*:\s*"((?:[^"\\]|\\.)*)"', re.S)
    _STEP_TEXT = re.compile(r'"text"\s*:\s*"((?:[^"\\]|\\.)*)"', re.S)

    def _json_str(_raw_value):
        return html_unescape(_raw_value).replace('\\"', '"').strip()

    for name in rendered:
        _raw = read(name)
        for _m in _STEP_NAME.finditer(_raw):
            _nm = _json_str(_m.group(1))
            if not _nm:
                continue
            _tx_m = _STEP_TEXT.search(_raw, _m.end(), _m.end() + 4000)
            if _tx_m and _json_str(_tx_m.group(1)) == _nm:
                continue
            _why = None
            if (_nm.count("(") != _nm.count(")")
                    or _nm.count("[") != _nm.count("]")
                    or _nm.count('"') % 2
                    or _nm.count("“") != _nm.count("”")):
                _why = "closes no bracket or quote it opened"
            elif _nm[-1:] in ",;:-/&+":
                _why = "ends on a punctuation mark"
            else:
                _last = re.sub(r"[^A-Za-z’']", "", _nm.split()[-1]).lower()
                if _last in CANNOT_END_A_CLAUSE:
                    _why = f"ends on {_last!r}, which cannot end a clause"
            if _why:
                fail("howto_step_name_fragment",
                     f"{name}: step name {_nm!r} {_why}; it is the headline an "
                     f"answer engine renders, so it has to stand on its own")

    # ------------------------------- the questions carry their own addresses
    # Added 2026-11-04, found absent from this file on 2026-11-16 and written
    # again. _tools/README.md has documented these seven invariants since
    # 11-04 and the file did not implement one of them, so for twelve days the
    # README described a checker that did not exist. The site changes that pass
    # made all survived and were extended to dispatch No 140; only the checks
    # behind them were lost. Restored verbatim in behaviour, not in wording.
    #
    # Every FAQ answer sits in a .faq-item with id="faq-1".."faq-N" and its
    # paragraph at id="faq-N-answer". A Question node that names a question and
    # an answer and says nothing about where either one lives lets an engine
    # cite the page and nothing finer, on a page carrying up to seven others.
    for name in rendered:
        ids = page_ids.get(name, set())
        base = expected_url(name)
        for node in nodes(docs[name]):
            if node.get("@type") != "FAQPage":
                continue
            for index, question in enumerate(node.get("mainEntity") or [], 1):
                if not isinstance(question, dict):
                    continue
                want = f"{base}#faq-{index}"
                for field in ("@id", "url"):
                    got = question.get(field)
                    if got != want:
                        fail(
                            "question_without_anchor",
                            f"{name}: question {index} {field} is "
                            f"{'missing' if got is None else got}, want {want}",
                        )
                if f"faq-{index}" not in ids:
                    fail("question_anchor_not_in_page", f"{name}: #faq-{index}")
                answer = question.get("acceptedAnswer")
                if not isinstance(answer, dict):
                    continue
                want_a = f"{base}#faq-{index}-answer"
                for field in ("@id", "url"):
                    got = answer.get(field)
                    if got != want_a:
                        fail(
                            "answer_without_anchor",
                            f"{name}: answer {index} {field} is "
                            f"{'missing' if got is None else got}, want {want_a}",
                        )
                if f"faq-{index}-answer" not in ids:
                    fail("answer_anchor_not_in_page", f"{name}: #faq-{index}-answer")

    # ------------------------------- a list that names a URL must name a node
    # An index that lists a bare URL points at a document; the edge lands on a
    # page rather than on the node inside it. BreadcrumbList is excluded on
    # purpose: a breadcrumb's `item` is a bare URL by specification, and the
    # trail names positions rather than content.
    #
    # The resolver needs care. A dict holding nothing but an @id is a
    # reference, not a definition. The first version of this check collected
    # every @id it saw, which included the pointer under test, so a reference
    # vouched for itself and a ListItem pointing at a node that does not exist
    # passed.
    defined_ids = set()
    for name in rendered:
        for node in nodes(docs[name]):
            node_id = node.get("@id")
            if node_id and len(node) > 1:
                defined_ids.add(node_id)
            for value in node.values():
                for child in (value if isinstance(value, list) else [value]):
                    if isinstance(child, dict):
                        child_id = child.get("@id")
                        if child_id and len(child) > 1:
                            defined_ids.add(child_id)
                        for grand in child.values():
                            for leaf in (grand if isinstance(grand, list) else [grand]):
                                if isinstance(leaf, dict) and leaf.get("@id") and len(leaf) > 1:
                                    defined_ids.add(leaf["@id"])

    for name in rendered:
        for node in nodes(docs[name]):
            if node.get("@type") != "ItemList":
                continue
            for entry in node.get("itemListElement") or []:
                if not isinstance(entry, dict):
                    continue
                url = entry.get("url")
                if not url:
                    continue
                want = url if "#" in url else url + "#article"
                item = entry.get("item")
                got = item.get("@id") if isinstance(item, dict) else item
                label = (entry.get("name") or "")[:40]
                if got != want:
                    fail(
                        "listitem_without_item",
                        f"{name}: {label!r} -> {got or 'no item'}, want {want}",
                    )
                elif got not in defined_ids:
                    fail("listitem_item_unresolved", f"{name}: {got}")

    # ------------------------- a dispatch names the guide it belongs to
    # The guides assert membership downward through their ItemList; until
    # 2026-11-04 no dispatch asserted it upward. The breadcrumb names the
    # guide, but a breadcrumb is a navigation position, not membership, the
    # same way adjacency inside a @graph asserted nothing before 10-18.
    for name in rendered:
        page_nodes = list(nodes(docs[name]))
        article = next((n for n in page_nodes if n.get("@type") == "BlogPosting"), None)
        if article is None:
            continue
        crumb = next((n for n in page_nodes if n.get("@type") == "BreadcrumbList"), None)
        if crumb is None:
            continue
        guides = set()
        for entry in crumb.get("itemListElement") or []:
            target = entry.get("item")
            target = target.get("@id") if isinstance(target, dict) else target
            if not isinstance(target, str):
                continue
            leaf = target.split("#")[0].rsplit("/", 1)[-1]
            if leaf.startswith("shopify-") and leaf != name:
                guides.add(target.split("#")[0] + "#collection")
        parents = {
            p.get("@id")
            for p in (article.get("isPartOf") if isinstance(article.get("isPartOf"), list)
                      else [article.get("isPartOf")])
            if isinstance(p, dict)
        }
        for guide in sorted(guides - parents):
            fail("dispatch_not_in_guide", f"{name}: {guide}")

    # --------------------------- every page says what kind of page it is
    # Added 2026-11-16. Of the 107 rendered pages, the 2 author archives
    # declare a ProfilePage and the 9 guides declare a CollectionPage, each
    # referencing its own BreadcrumbList through `breadcrumb` and naming its
    # `mainEntity`. The 94 dispatches, which are the whole point of the site,
    # declared nothing: no page node, a BreadcrumbList referenced by nothing,
    # and a `mainEntityOfPage` holding a bare URL string, which names a
    # document rather than a node. Same defect the 11-04 pass fixed for 660
    # ListItem entries, one layer out.
    PAGE_TYPES = ("WebPage", "CollectionPage", "ProfilePage", "ItemPage", "AboutPage")
    for name in rendered:
        if name in EXCEPTIONS["page_node_exempt"]:
            continue
        page_nodes = list(nodes(docs[name]))
        if not page_nodes:
            continue
        base = expected_url(name)
        page = next((n for n in page_nodes if n.get("@type") in PAGE_TYPES), None)
        if page is None:
            fail("page_without_page_node", f"{name}: no {'/'.join(PAGE_TYPES[:3])} node")
            continue
        if page.get("url") != base:
            fail("page_node_url", f"{name}: url is {page.get('url')!r}, want {base}")

        # The breadcrumb has to be claimed, or it sits in the array asserting
        # nothing, which is what the FAQPage did before 10-18.
        crumb = next((n for n in page_nodes if n.get("@type") == "BreadcrumbList"), None)
        if crumb is not None:
            claimed = page.get("breadcrumb")
            claimed = claimed.get("@id") if isinstance(claimed, dict) else claimed
            if claimed != crumb.get("@id"):
                fail(
                    "breadcrumb_unreferenced",
                    f"{name}: page node claims {claimed or 'no breadcrumb'}, "
                    f"want {crumb.get('@id')}",
                )

        # mainEntity points at the one thing the page is about.
        subject = next(
            (n for n in page_nodes
             if n.get("@type") in ("BlogPosting", "ItemList", "Person")),
            None,
        )
        if subject is not None:
            got = page.get("mainEntity")
            got = got.get("@id") if isinstance(got, dict) else got
            if got not in defined_ids:
                fail(
                    "page_mainentity_unresolved",
                    f"{name}: mainEntity is {got or 'missing'}",
                )

        # A dispatch's page node has to agree with its article about dates, or
        # the site gains a second freshness claim that can drift from the
        # first, which is how every date defect in this file started.
        article = next((n for n in page_nodes if n.get("@type") == "BlogPosting"), None)
        if article is not None:
            for field in ("datePublished", "dateModified"):
                if page.get(field) != article.get(field):
                    fail(
                        "page_node_date_drift",
                        f"{name}: {field} {page.get(field)} on the page node, "
                        f"{article.get(field)} on the article",
                    )
            # A bare string names a document. It has to name the node.
            meop = article.get("mainEntityOfPage")
            got = meop.get("@id") if isinstance(meop, dict) else meop
            if got != page.get("@id"):
                fail(
                    "mainentityofpage_not_node",
                    f"{name}: mainEntityOfPage is "
                    f"{meop if isinstance(meop, str) else got!r}, want {page.get('@id')}",
                )

        primary = page.get("primaryImageOfPage")
        primary = primary.get("@id") if isinstance(primary, dict) else primary
        if primary is not None and primary not in defined_ids:
            fail("primaryimage_unresolved", f"{name}: {primary}")

    # ------------- the two liftable nodes carry an address and a provenance
    # Added 2026-11-18. Every dispatch carries a FAQPage and a HowTo, and
    # those are the two nodes on the page that an answer engine lifts on
    # their own. The article claimed both through `hasPart` since 10-18.
    # Neither claimed anything back: the FAQPage held `@id` and `mainEntity`
    # and nothing else, so 481 Question nodes with their own addresses hung
    # under a parent naming no page, no writer, no day and no topic, and the
    # HowTo held name, description, totalTime, step and inLanguage on 94 of
    # its 95. Same shape as the FAQPage before 10-18, the 660 `ListItem`
    # entries before 11-04, the 94 dispatches with no page node before 11-16
    # and the 398 anonymous entities before 11-17: the node exists, the edge
    # does not. Every value checked here is one the article on the same page
    # already asserts, or a reference to a node already defined in the same
    # graph, so a disagreement is a drift rather than a difference of
    # opinion. The anchors are checked against the markup because a `url`
    # naming a fragment that is not in the page is worse than no `url`.
    PART_ANCHOR = {"FAQPage": "faq-heading", "HowTo": "playbook"}
    PART_SHARED = ("inLanguage", "datePublished", "dateModified")
    for name in rendered:
        page_nodes = list(nodes(docs[name]))
        base = expected_url(name)
        article = next(
            (n for n in page_nodes if n.get("@id") == base + "#article"), None)
        if article is None:
            continue
        text = read(name)
        for part in page_nodes:
            anchor = PART_ANCHOR.get(part.get("@type"))
            if anchor is None or not part.get("@id"):
                continue
            kind = part["@type"]
            want_url = base + "#" + anchor
            if part.get("url") != want_url:
                fail(
                    "part_without_url",
                    f"{name}: {kind} url is {part.get('url') or 'absent'}, "
                    f"want {want_url}",
                )
            elif f'id="{anchor}"' not in text:
                fail(
                    "part_url_anchor_missing",
                    f"{name}: {kind} url names #{anchor}, which is not in the markup",
                )

            # The inverse of the hasPart the article has written since 10-18.
            claimed = part.get("isPartOf")
            claimed = claimed.get("@id") if isinstance(claimed, dict) else claimed
            if claimed != article.get("@id"):
                fail(
                    "part_isnotpartof_article",
                    f"{name}: {kind} isPartOf is {claimed or 'absent'}, "
                    f"want {article.get('@id')}",
                )

            # Provenance: present, and agreeing with the article it is part of.
            for field in PART_SHARED:
                if not part.get(field):
                    fail("part_without_provenance", f"{name}: {kind} has no {field}")
                elif part.get(field) != article.get(field):
                    fail(
                        "part_provenance_drift",
                        f"{name}: {kind} {field} is {part.get(field)!r}, "
                        f"{article.get(field)!r} on the article",
                    )
            for field in ("author", "publisher"):
                got = part.get(field)
                got = got.get("@id") if isinstance(got, dict) else got
                theirs = article.get(field)
                theirs = theirs[0] if isinstance(theirs, list) and theirs else theirs
                theirs = theirs.get("@id") if isinstance(theirs, dict) else theirs
                if not got:
                    fail("part_without_provenance", f"{name}: {kind} has no {field}")
                elif got != theirs:
                    fail(
                        "part_provenance_drift",
                        f"{name}: {kind} {field} is {got}, {theirs} on the article",
                    )
                elif got not in defined_ids:
                    fail("part_ref_unresolved", f"{name}: {kind} {field} -> {got}")

            # Google's HowTo documentation asks for an image; the page has one
            # and names it #primaryimage, so the reference costs nothing.
            if kind == "HowTo":
                got = part.get("image")
                got = got.get("@id") if isinstance(got, dict) else got
                if not got:
                    fail("part_without_provenance", f"{name}: HowTo has no image")
                elif got not in defined_ids:
                    fail("part_ref_unresolved", f"{name}: HowTo image -> {got}")

            # The topic, as the article states it, in the same order. A part
            # about something its own article is not about is a drift, and a
            # reference to an entity the site never defines is a dead edge.
            def ids_of(value):
                listed = value if isinstance(value, list) else [value]
                return [
                    e.get("@id") for e in listed
                    if isinstance(e, dict) and e.get("@id")
                ]
            mine = ids_of(part.get("about") or [])
            theirs = ids_of(article.get("about") or [])
            if not mine:
                fail("part_without_provenance", f"{name}: {kind} has no about")
            elif mine != theirs:
                fail(
                    "part_provenance_drift",
                    f"{name}: {kind} is about {len(mine)} entities against "
                    f"{len(theirs)} on the article"
                    + (f"; first difference at position "
                       f"{next(i + 1 for i, (a, b) in enumerate(zip(mine + [None] * len(theirs), theirs + [None] * len(mine))) if a != b)}"
                       if mine != theirs else ""),
                )
            else:
                for entity in mine:
                    if entity not in defined_ids:
                        fail("part_ref_unresolved", f"{name}: {kind} about -> {entity}")

    # ------------------- an index cannot predate the newest thing it lists
    # Added 2026-11-16. The existing date check asks whether a page's
    # dateModified agrees with its sitemap lastmod. Both can be stale
    # together, and on the homepage they were: `Blog.dateModified` and the
    # sitemap both read 2026-10-24 while the Blog node listed dispatches
    # published 11-02, 11-04 and 11-07 fourteen lines below. Three publishing
    # runs added a card, a hero masthead, a ticker count, a tag-cloud entry
    # and a `blogPost` entry to that page and none of them moved its date, so
    # the single most-crawled page on the site understated its own freshness
    # by two weeks. Agreement is not truth.
    #
    # Membership is written on publication day, which is what makes this
    # mechanical: a page cannot have listed a dispatch published on 11-07
    # while last changing on 10-24. The comparison is against `datePublished`
    # rather than `dateModified` for exactly that reason. A later edit to a
    # dispatch's own text does not oblige every index that lists it to move.
    for name in rendered:
        page_nodes = list(nodes(docs[name]))
        owner = next(
            (n for n in page_nodes
             if n.get("@type") in ("Blog", "ProfilePage", "CollectionPage")
             and n.get("dateModified")),
            None,
        )
        if owner is None:
            continue
        listed = set()
        for node in page_nodes:
            if node.get("@type") == "ItemList":
                for entry in node.get("itemListElement") or []:
                    if isinstance(entry, dict) and entry.get("url"):
                        listed.add(entry["url"].split("#")[0].rsplit("/", 1)[-1])
            if node.get("@type") == "Blog":
                for entry in node.get("blogPost") or []:
                    if isinstance(entry, dict):
                        ref = entry.get("url") or entry.get("@id") or ""
                        listed.add(ref.split("#")[0].rsplit("/", 1)[-1])
        newest, newest_name = "", ""
        for leaf in listed:
            when = published.get(leaf)
            if when and when > newest:
                newest, newest_name = when, leaf
        if newest and owner["dateModified"] < newest:
            fail(
                "index_date_before_newest_listed",
                f"{name}: {owner['@type']}.dateModified is "
                f"{owner['dateModified']} and it lists {newest_name} "
                f"published {newest}",
            )

    # ------------------- an anchor must not land underneath the sticky nav
    # Added 2026-11-16. Every rendered page except 404.html carries
    # `.nav { position: sticky; top: 0 }`, 66px tall above 820px and 89 to
    # 93px below it where the row wraps. No page declared scroll-padding-top,
    # so every fragment jump put the target's first ~92px behind that bar:
    # the `#main` skip link on 107 pages, the six `index.html#...` section
    # links in the footer of every page, and 470 `...#faq-N` links. Measured
    # before the fix, `#faq-1` and `#main` both settled with the target's top
    # edge at y=0 under a bar whose bottom edge was at y=92. WCAG 2.4.1.
    for name in rendered:
        text = read(name)
        if "position: sticky" not in text:
            continue
        if text.count("scroll-padding-top") < 2:
            fail(
                "no_scroll_padding_under_sticky_nav",
                f"{name}: sticky nav with "
                f"{text.count('scroll-padding-top')} scroll-padding-top rule(s), "
                "needs a base value and a >820px override",
            )

    # ------------------- the homepage's featured slot must be the newest post
    # Added 2026-11-16. `<section class="featured" id="latest">` is headed
    # "DISPATCH OF THE WEEK" and is where the "Latest" nav link on all 107
    # other pages points. It still linked Nº 47, published 2026-05-28, after
    # 47 later dispatches had shipped; the hero one screen above it read
    # "ISSUE Nº 141 / NOV 16". The publishing run writes a card, a ticker
    # count and a tag-cloud entry on publication day and has never touched
    # this block, so it can only go stale.
    if "index.html" in rendered:
        home = read("index.html")
        hit = re.search(r'<a href="([^"]+)" class="featured-card">', home)
        if not hit:
            fail("featured_card_missing", "index.html: no .featured-card link")
        else:
            newest_pages = sorted(n for n, d in published.items() if d == newest_pub)
            if hit.group(1) not in newest_pages:
                fail(
                    "featured_card_not_newest",
                    f"index.html: DISPATCH OF THE WEEK links {hit.group(1)} "
                    f"(published {published.get(hit.group(1), '?')}); newest is "
                    f"{', '.join(newest_pages)} ({newest_pub})",
                )

    # ------------------- every archive row must link a page that exists
    # Added 2026-11-16. The six rows under "FROM THE ARCHIVE", which is where
    # the "Archive" nav link on every page lands, were bare spans: numbers
    # 036 to 041 and titles ("A short history of if-this-then-that" and five
    # more) that appear nowhere else in the repository, in the feed, in
    # llms.txt or in /md/. Six dead rows describing six articles that were
    # never published, carrying no link for a reader to follow.
    if "index.html" in rendered:
        home = read("index.html")
        block = re.search(r'<ul class="archive-list">(.*?)</ul>', home, re.S)
        if not block:
            fail("archive_list_missing", "index.html: no .archive-list")
        else:
            rows = re.findall(r"<li\b.*?</li>", block.group(1), re.S)
            if not rows:
                fail("archive_list_empty", "index.html: .archive-list has no rows")
            for row in rows:
                label = re.search(r'class="arch-title"[^>]*>(.*?)</span>', row, re.S)
                label = re.sub(r"<[^>]+>", "", label.group(1)).strip() if label else "?"
                href = re.search(r'<a href="([^"#]+)', row)
                if not href:
                    fail("archive_row_without_link", f"index.html: '{label}'")
                elif not os.path.exists(href.group(1)):
                    fail(
                        "archive_row_dead_link",
                        f"index.html: '{label}' -> {href.group(1)} does not exist",
                    )


    # ------------------------------------------------- entity identity
    # 2026-11-17. The site grounded 398 entity references in Wikidata and
    # English Wikipedia and identified not one of them. Every `about` entry was
    # an anonymous `Thing` carrying a name string, so 'Shopify' on 104 pages
    # was 104 unrelated nodes and nothing in the graph said they were the same
    # company. The identifier was already inside each node, in its own
    # `sameAs`; it is now also its `@id`, which is the only property a consumer
    # merges on. Same shape as the FAQPage before 10-18, the 660 `ListItem`
    # entries before 11-04 and the 94 dispatches with no page node before
    # 11-16: the node exists, the identity does not.
    WIKIDATA = "https://www.wikidata.org/wiki/Q"
    ENWIKI = "en.wikipedia.org/wiki/"
    SITE_NODE = "https://blog.dugong.live/#"

    WD_BASE = "https://www.wikidata.org/wiki/"
    WP_BASE = "https://en.wikipedia.org/wiki/"

    # 2026-11-23. The 11-17 pass made each entity's Wikidata URI its own
    # `@id`, which makes that IRI the concept's identity in this graph, and
    # three reports in a row recorded that the claim could not be checked:
    # wikidata.org is refused by the egress proxy on every network path a run
    # has, and WebFetch cannot reach it either. It is reachable from the
    # Claude desktop browser pane, so on 2026-11-23 both APIs were asked
    # about all 111 items and all 110 Wikipedia targets the same question the
    # 11-22 pass asked of the 253 cited urls: is this your address?
    #
    # **Ten of the 111 said no**, which is one in eleven, almost exactly the
    # one in nine the citation sweep found the day before. Four Wikipedia URLs
    # were redirects. Two Wikidata ids were not the item's own identifier:
    # Q2516951 is a redirect to Q2108466, and Q1972241 is an empty item with
    # no label, no description and no sitelink in any language. Three were
    # grounded in a different thing altogether, and the worst of them was
    # wrong twice over: `Shipping label` carried Q7498793, which is
    # **'Shirley Manson discography'**, beside a Wikipedia URL for an article
    # that does not exist. Two more named a Wikimedia **disambiguation page**,
    # which the 11-17 pass already treats as not an entity, and one of those
    # two was linked from the running prose of its dispatch, so a reader
    # following it landed on the disambiguation page.
    #
    # Each row is `asserted -> what the API said`, so a later run cannot
    # reintroduce one by copying an old dispatch. Offline this table is the
    # whole of what can be enforced; finding the *next* one needs the browser
    # pane again.
    NON_CANONICAL_ENTITY = {
        # Wikidata ids that are not the item's own identifier.
        WD_BASE + "Q2516951": WD_BASE + "Q2108466",      # Pricing, a redirect
        WD_BASE + "Q1972241": WD_BASE + "Q322948",       # empty item
        # Grounded in the wrong thing.
        WD_BASE + "Q7498793": WD_BASE + "Q117208324",    # Shirley Manson discography
        WD_BASE + "Q2146483": WD_BASE + "Q4114630",      # disambiguation page
        WD_BASE + "Q92796261": WD_BASE + "Q4959368",     # disambiguation page
        # Wikipedia URLs the article does not use for itself.
        WP_BASE + "Product_launch": WP_BASE + "New_product_development",
        WP_BASE + "Natural-language_programming": WP_BASE + "Natural_language_programming",
        WP_BASE + "Workflow_automation": WP_BASE + "Workflow",
        WP_BASE + "Backorder": WP_BASE + "Stockout",
        WP_BASE + "Return_to_sender": WP_BASE + "Dead_letter_mail",
        WP_BASE + "Breakage": WP_BASE + "Breakage_(accounting)",
    }

    ent_names = defaultdict(set)   # wikidata uri -> {name}
    ent_ids = defaultdict(set)     # name -> {wikidata uri}
    ent_wiki = defaultdict(set)    # name -> {wikipedia url}
    page_entities = {}             # page -> [(name, wikidata uri)] in order

    for name in rendered:
        for node in nodes(docs[name]):
            if not isinstance(node, dict):
                continue
            is_post = node.get("@type") in ("BlogPosting", "Article")
            for key in ("about", "mentions", "knowsAbout"):
                value = node.get(key)
                if value is None:
                    continue
                listed = value if isinstance(value, list) else [value]
                seen_here = {}
                for ent in listed:
                    if not isinstance(ent, dict):
                        continue
                    label = ent.get("name", "?")
                    same = ent.get("sameAs")
                    if isinstance(same, str):
                        same = [same]
                    elif not isinstance(same, list):
                        same = []
                    wd = next(
                        (u for u in same
                         if isinstance(u, str) and u.startswith(WIKIDATA)),
                        None,
                    )
                    wp = next(
                        (u for u in same if isinstance(u, str) and ENWIKI in u),
                        None,
                    )
                    # An entity with no Wikidata URI is already a finding of
                    # entity_no_wikidata / entity_no_sameas above, and the
                    # eight topic-guide self-names are deliberately bare, so
                    # there is nothing for this check to say about either.
                    if wd is None:
                        continue
                    if ent.get("@id") != wd:
                        fail(
                            "entity_without_id",
                            f"{name}: '{label}' @id is "
                            f"{ent.get('@id') or 'absent'}, want {wd}",
                        )
                    for asserted in (wd, wp):
                        if asserted in NON_CANONICAL_ENTITY:
                            fail(
                                "entity_address_not_canonical",
                                f"{name}: '{label}' is grounded in "
                                f"{asserted}, which is not the address that "
                                f"concept has; the APIs said "
                                f"{NON_CANONICAL_ENTITY[asserted]} "
                                "(read 2026-11-23)",
                            )
                    ent_names[wd].add(label)
                    ent_ids[label].add(wd)
                    if wp:
                        ent_wiki[label].add(wp)
                    if wd in seen_here:
                        fail(
                            "entity_duplicated_in_list",
                            f"{name}: {wd} is named twice in one {key} list, "
                            f"'{seen_here[wd]}' and '{label}'",
                        )
                    seen_here[wd] = label
                    if is_post and key == "about":
                        page_entities.setdefault(name, []).append((label, wd))

    # The three contradictions this pass resolved, each of which the site could
    # have settled from its own evidence and never did. Two names resolved to
    # two Wikidata items while pointing at ONE Wikipedia article, so at most
    # one id could be right: 'Order fulfillment' read Q1473552 on 21 pages and
    # Q7100318 on one, 'Pricing' read Q2516951 on six and Q2334719 on one.
    # 'Wholesale' read /Wholesaling twice, including in its own topic guide,
    # and /Wholesale once. And three pages each declared one Wikidata entity
    # TWICE under two names, so one of the four or five entities each of those
    # pages claimed to be about was a repeat of another.
    for wd, labels in sorted(ent_names.items()):
        if len(labels) > 1:
            fail(
                "entity_id_two_names",
                f"{wd} is named {sorted(labels)} on different pages",
            )
    for label, ids in sorted(ent_ids.items()):
        if len(ids) > 1:
            fail(
                "entity_name_two_ids",
                f"'{label}' resolves to {sorted(ids)} on different pages",
            )
    for label, urls in sorted(ent_wiki.items()):
        if len(urls) > 1:
            fail(
                "entity_name_two_wikipedia",
                f"'{label}' resolves to {sorted(urls)} on different pages",
            )

    # 2026-11-23. `knowsAbout` sits on #organization, #priya-singh and
    # #aanya-rao, the three nodes an engine weighs authorship by. The 11-20
    # pass grounded 13 of its 29 entries and left the rest as plain strings,
    # and the entity loop above cannot see a plain string: it skips anything
    # that is not a dict and then anything with no Wikidata URI. So the half
    # of the property that is text was read by nothing, and it drifted in
    # exactly the way 11-20 had just finished fixing for the other half:
    # #organization said "E-commerce operations" and "Returns and refunds"
    # while #priya-singh said "e-commerce operations" and "returns and
    # refunds", both restated on index.html, and her lowercase spellings
    # reached llms.txt's `Expertise:` line, which is where a model reads what
    # she knows. Two rules, both read off the corpus: every entry leads with a
    # capital, which all 13 grounded entries do because they carry the site's
    # canonical label, and no two entries differ only by case, which is
    # entity_id_two_names for the text half.
    knowsabout_spellings = defaultdict(set)   # casefolded -> {spelling}
    for name in sorted(rendered):
        for node in nodes(docs[name]):
            if not isinstance(node, dict):
                continue
            value = node.get("knowsAbout")
            if value is None:
                continue
            for entry in value if isinstance(value, list) else [value]:
                if isinstance(entry, str):
                    label = entry
                elif isinstance(entry, dict):
                    label = entry.get("name") or ""
                else:
                    continue
                if not label:
                    continue
                if not label[0].isupper():
                    fail(
                        "knowsabout_entry_not_house_case",
                        f"{name}: {node.get('@id', '?')} knows about "
                        f"'{label}', which does not lead with a capital; "
                        "every other entry on the site does",
                    )
                knowsabout_spellings[label.casefold()].add(label)
    # `claim` rather than `folded`, because this file already has a
    # module-level folded() and the first version of this block shadowed it,
    # which raised UnboundLocalError 2,900 lines away in a check that had
    # been passing for weeks. Caught by running the checker after installing,
    # which is the 11-16 rule.
    for claim, spellings in sorted(knowsabout_spellings.items()):
        if len(spellings) > 1:
            fail(
                "knowsabout_entry_two_spellings",
                f"the expertise claim {claim!r} is written "
                f"{sorted(spellings)} on different nodes",
            )

    # The grounding has to reach the two renditions the site tells a model to
    # read INSTEAD of the page: /md/<slug>.md, named in every page's
    # `rel=alternate`, and the llms-full.txt segment. Both carried none of it
    # until this pass, so the one audience 398 grounded nodes were written for
    # was reading the rendition without them. The line is generated from the
    # page's own JSON-LD, so this check is what keeps the three in step.
    def entity_diff(where, listed, ents):
        """Name the first entity that disagrees, not the first 80 characters.
        Two lists that differ at entity four read as identical when the detail
        line is truncated, which is how a check earns the reputation of being
        noise."""
        have = listed.split("; ") if listed else []
        wanted = [f"{n} ({u})" for n, u in ents]
        at = next(
            (i for i, (a, b) in enumerate(zip(have, wanted)) if a != b),
            min(len(have), len(wanted)),
        )
        mine = have[at] if at < len(have) else "(nothing)"
        theirs = wanted[at] if at < len(wanted) else "(nothing)"
        return (
            f"{where}: {len(have)} entities listed against {len(wanted)} on "
            f"the page; first difference at position {at + 1}, "
            f"{mine!r} where the page says {theirs!r}"
        )

    for name, ents in sorted(page_entities.items()):
        md_path = os.path.join("md", name[:-5] + ".md")
        if not os.path.exists(md_path):
            continue
        want = "- Entities: " + "; ".join(f"{n} ({u})" for n, u in ents)
        found = re.search(r"^- Entities: .*$", read(md_path), re.M)
        if not found:
            fail("md_without_entities", f"{md_path}: no '- Entities:' line")
        elif found.group(0) != want:
            fail("md_entities_mismatch", entity_diff(md_path, found.group(0)[12:], ents))

    for name, ents in sorted(page_entities.items()):
        head = f"URL: https://blog.dugong.live/{name}\n"
        at = llms_full.find(head)
        if at < 0:
            continue  # absence is llms_full_missing, reported above
        header = llms_full[at:].split("\n\n", 1)[0]
        want = "Entities: " + "; ".join(f"{n} ({u})" for n, u in ents)
        got = [ln for ln in header.split("\n") if ln.startswith("Entities: ")]
        if not got:
            fail(
                "llms_full_without_entities",
                f"{name}: segment header carries no Entities line",
            )
        elif got[0] != want:
            fail("llms_full_entities_mismatch", entity_diff(name, got[0][10:], ents))

    # llms.txt is the file a model reads first, and it documents what the site
    # has made addressable: the section anchors since 11-02, the question and
    # answer anchors since 11-04. The entity identifiers are the same kind of
    # fact and belong in the same place, or a model has to discover them.
    if os.path.exists("llms.txt") and "Entity identifiers:" not in read("llms.txt"):
        fail("llms_without_entity_note", "llms.txt: no 'Entity identifiers:' line")

    # ----------------------------------------------- source citation identity
    # 2026-11-21. The site cites 359 external documents in
    # `BlogPosting.citation` across 99 dispatches and identified none of them.
    # Every entry was an anonymous `WebPage` holding a name string and a url,
    # so help.shopify.com/en/manual/shopify-flow, cited on 50 pages, was 50
    # unrelated nodes and nothing in the graph said any two were the same
    # document. `citation` was read by nothing in this file. Exactly the shape
    # of the 398 anonymous entity nodes before 11-17, the 660 `ListItem`
    # entries before 11-04 and the 94 dispatches with no page node before
    # 11-16: the node exists, the identity does not. The IRI was already
    # inside each node, in its own `url`, so no new address is published.
    #
    # Two contradictions had to be settled before an `@id` could be assigned,
    # the way `Order fulfillment` and `Pricing` had to be settled on 11-17:
    # nine urls were given two to four names each and one name was given two
    # urls. These were verified against the documents themselves rather than
    # resolved by majority, because the citation hosts answer from a run while
    # wikidata.org does not, and the majority was wrong twice.
    cite_names = defaultdict(set)   # url -> {name}
    cite_urls = defaultdict(set)    # name -> {url}
    page_citations = {}             # page -> [citation node] in order

    for name in rendered:
        for node in nodes(docs[name]):
            if not isinstance(node, dict):
                continue
            if node.get("@type") not in ("BlogPosting", "Article"):
                continue
            listed = node.get("citation")
            if listed is None:
                # Named exemption rather than a silent skip, 2026-12-05.
                if name not in EXCEPTIONS["citation_exempt"]:
                    fail("dispatch_without_citation",
                         f"{name}: the BlogPosting cites nothing, so none of "
                         f"the citation checks below read this page")
                continue
            if isinstance(listed, dict):
                listed = [listed]
            seen_here = {}
            for cite in listed:
                if not isinstance(cite, dict):
                    fail("citation_not_a_node",
                         f"{name}: a citation is {cite!r}, not a node")
                    continue
                url = cite.get("url")
                label = cite.get("name", "?")
                if not url:
                    fail("citation_without_url", f"{name}: '{label}' names no url")
                    continue
                if cite.get("@id") != url:
                    fail(
                        "citation_without_id",
                        f"{name}: '{label}' @id is "
                        f"{cite.get('@id') or 'absent'}, want {url}",
                    )
                cite_names[url].add(label)
                cite_urls[label].add(url)
                if url in seen_here:
                    fail(
                        "citation_duplicated_in_list",
                        f"{name}: {url} is cited twice, as "
                        f"'{seen_here[url]}' and '{label}'",
                    )
                seen_here[url] = label
                page_citations.setdefault(name, []).append(cite)

    # A url with two names and a name with two urls are the two ways this list
    # can contradict itself, and both were live before this pass. They are
    # reported separately because the repairs differ: one name is wrong, or
    # one url is.
    for url, labels in sorted(cite_names.items()):
        if len(labels) > 1:
            fail(
                "citation_url_two_names",
                f"{url} is cited as {sorted(labels)} on different pages",
            )
    for label, urls in sorted(cite_urls.items()):
        if len(urls) > 1:
            fail(
                "citation_name_two_urls",
                f"'{label}' cites {sorted(urls)} on different pages",
            )

    # And the grounding has to reach the two renditions the site tells a model
    # to read INSTEAD of the page, which is the 11-17 lesson for entities and
    # the 11-19 lesson for section anchors. Neither carried a structured
    # source list: no `- Sources:` line in any of the 100 md files and none in
    # llms-full.txt, while both have carried `Entities:` and `Section anchors:`
    # for days. 73 of the 359 cited urls, on 17 pages, appeared nowhere in
    # their own md at all, so for those dispatches the sources were not merely
    # unstructured in the rendition, they were absent. The line is generated
    # from the page's own JSON-LD by sources_line(), so this check is what
    # keeps the three in step.
    def source_diff(where, listed, cites):
        """Name the first source that disagrees, not the first 80 characters.
        The same reasoning as entity_diff above: two lists that differ at
        source nine read as identical when the detail line is truncated."""
        have = listed.split("; ") if listed else []
        wanted = sources_line(cites).split("; ")
        at = next(
            (i for i, (a, b) in enumerate(zip(have, wanted)) if a != b),
            min(len(have), len(wanted)),
        )
        mine = have[at] if at < len(have) else "(nothing)"
        theirs = wanted[at] if at < len(wanted) else "(nothing)"
        return (
            f"{where}: {len(have)} sources listed against {len(wanted)} on "
            f"the page; first difference at position {at + 1}, "
            f"{mine!r} where the page says {theirs!r}"
        )

    for name, cites in sorted(page_citations.items()):
        md_path = os.path.join("md", name[:-5] + ".md")
        if not os.path.exists(md_path):
            continue
        want = "- Sources: " + sources_line(cites)
        found = re.search(r"^- Sources: .*$", read(md_path), re.M)
        if not found:
            fail(
                "md_without_sources",
                f"{md_path}: no '- Sources:' line, so "
                f"{'the one document' if len(cites) == 1 else f'none of the {len(cites)} documents'}"
                f" the page cites is named in the rendition a model is "
                f"pointed at",
            )
        elif found.group(0) != want:
            fail("md_sources_mismatch", source_diff(md_path, found.group(0)[11:], cites))

    for name, cites in sorted(page_citations.items()):
        head = f"URL: https://blog.dugong.live/{name}\n"
        at = llms_full.find(head)
        if at < 0:
            continue  # absence is llms_full_missing, reported above
        header = llms_full[at:].split("\n\n", 1)[0]
        want = "Sources: " + sources_line(cites)
        got = [ln for ln in header.split("\n") if ln.startswith("Sources: ")]
        if not got:
            fail(
                "llms_full_without_sources",
                f"{name}: segment header carries no Sources line",
            )
        elif got[0] != want:
            fail("llms_full_sources_mismatch", source_diff(name, got[0][9:], cites))

    # llms.txt is the file a model reads first and it documents what the site
    # has made addressable: section anchors since 11-02, question and answer
    # anchors since 11-04, entity identifiers since 11-17. A cited document
    # that now carries its own `@id` is the same kind of fact and belongs in
    # the same place, or a model has to discover it.
    if os.path.exists("llms.txt") and "Source citations:" not in read("llms.txt"):
        fail("llms_without_source_note", "llms.txt: no 'Source citations:' line")


    # 2026-11-17. One `@id`, one value per property. `#aanya-rao` read jobTitle
    # 'Head of Research' on index.html against 'Head of Research, Dugong' on
    # her own page and on her essay, and carried no `worksFor` there while the
    # other two definitions did. `#organization`'s logo carried the caption
    # 'Dugong' on 100 pages and no caption on the eight topic guides. A shared
    # node is restated on every page that uses it, which makes it the one part
    # of the graph that can disagree with itself, and nothing was reading it.
    # Only site-level nodes are compared: a page-scoped `@id` is covered by
    # page_node_date_drift and the date checks above.
    scalar_defs = defaultdict(lambda: defaultdict(set))
    scalar_where = defaultdict(lambda: defaultdict(set))

    def collect_defs(obj, page):
        if isinstance(obj, dict):
            ident = obj.get("@id")
            if isinstance(ident, str) and ident.startswith(SITE_NODE) and len(obj) > 1:
                for prop, value in obj.items():
                    if prop in ("@id", "@type"):
                        continue
                    if isinstance(value, (str, int, float, bool)):
                        scalar_defs[ident][prop].add(value)
                        scalar_where[ident][prop].add(page)
            for value in obj.values():
                collect_defs(value, page)
        elif isinstance(obj, list):
            for value in obj:
                collect_defs(value, page)

    for name in rendered:
        collect_defs(docs[name], name)
    for ident in sorted(scalar_defs):
        for prop, values in sorted(scalar_defs[ident].items()):
            if len(values) > 1:
                fail(
                    "node_definition_conflict",
                    f"{ident}: {prop} is {sorted(values)!r} across "
                    f"{len(scalar_where[ident][prop])} pages",
                )


    # 2026-11-19. Since 11-02 every section heading inside an article carries
    # an `id`, so any passage of any dispatch can be cited rather than the
    # whole 2,500-word page. The two renditions the site tells a model to read
    # INSTEAD of the page - /md/<slug>.md, named in every page's
    # `rel=alternate`, and the llms-full.txt segment - carried **876 `## `
    # headings between them and not one anchor**. The only route from the
    # rendition to a section address was the construction rule llms.txt states
    # in prose, and that rule was wrong on 37 of the site's 766 section
    # anchors because it did not say that apostrophes are dropped. So the one
    # audience the addresses were made for either could not use them or, worse,
    # followed the published rule and built a dead link. Exactly the shape of
    # the entity grounding before 11-17: the site made something addressable
    # and said so nowhere a machine reads.
    #
    # Both renditions now carry a `Section anchors:` line in the `Name (URL)`
    # format and `; `-separated shape the `- Entities:` line has used since
    # 11-17, generated from the page's own markup so the three cannot drift.
    def anchor_diff(where, listed, wanted):
        """Name the first heading that disagrees and where it sits. Two lists
        of eleven long URLs read as identical when a detail line is truncated,
        which is the 11-17 lesson and the reason this is not a bare equality
        message."""
        have = listed.split("; ") if listed else []
        at = next(
            (i for i, (a, b) in enumerate(zip(have, wanted)) if a != b),
            min(len(have), len(wanted)),
        )
        mine = have[at] if at < len(have) else "(nothing)"
        theirs = wanted[at] if at < len(wanted) else "(nothing)"
        return (
            f"{where}: {len(have)} section anchors listed against "
            f"{len(wanted)} headings in the rendition; first difference at "
            f"position {at + 1}, {mine!r} where the page says {theirs!r}"
        )

    for name in posts:
        md_path = os.path.join("md", name[:-5] + ".md")
        if not os.path.exists(md_path):
            continue  # absence is md_missing, reported above
        md_text = read(md_path)
        pairs, ids = section_anchor_pairs(read(name), md_text)
        for heading, anchor in pairs:
            if anchor is None:
                fail(
                    "section_heading_without_anchor",
                    f"{name}: rendition heading {heading!r} resolves to no id "
                    f"on the page, so it cannot be addressed",
                )
            elif anchor not in ids:
                fail(
                    "section_anchor_not_in_page",
                    f"{name}: #{anchor} is listed for {heading!r} and is not "
                    f"an id in the markup",
                )
        wanted = [f"{h} ({BASE}{name}#{a})" for h, a in pairs if a]
        if not wanted:
            continue

        found = re.search(r"^- Section anchors: (.*)$", md_text, re.M)
        if not found:
            fail(
                "md_without_section_anchors",
                f"{md_path}: no '- Section anchors:' line, so none of its "
                f"{len(wanted)} headings carries the address the page has",
            )
        elif found.group(1) != "; ".join(wanted):
            fail("md_section_anchors_mismatch", anchor_diff(md_path, found.group(1), wanted))

        head = f"URL: {BASE}{name}\n"
        at = llms_full.find(head)
        if at < 0:
            continue  # absence is llms_full_missing, reported above
        header = llms_full[at:].split("\n\n", 1)[0]
        got = [ln for ln in header.split("\n") if ln.startswith("Section anchors: ")]
        if not got:
            fail(
                "llms_full_without_section_anchors",
                f"{name}: segment header carries no Section anchors line",
            )
        elif got[0][17:] != "; ".join(wanted):
            fail("llms_full_section_anchors_mismatch", anchor_diff(name, got[0][17:], wanted))

    # The rule llms.txt publishes has to be the rule the site applies. It is
    # prose, so what is made executable here is its worked examples: every
    # `"heading" is `#anchor`` pair in the Section anchors paragraph is checked
    # against heading_slug and against the markup. A documented rule nothing
    # reads is how the apostrophe clause came to be missing for seventeen days.
    if os.path.exists("llms.txt"):
        llms = read("llms.txt")
        para = next(
            (ln for ln in llms.split("\n") if ln.startswith("Section anchors:")),
            "",
        )
        if not para:
            fail("llms_without_section_anchor_note", "llms.txt: no 'Section anchors:' line")
        else:
            examples = re.findall(r'"([^"]+)" is `#(h-[a-z0-9-]+)`', para)
            if not examples:
                fail(
                    "llms_anchor_rule_unexampled",
                    "llms.txt: the section anchor rule states no worked example, "
                    "so nothing checks that the published rule is the real one",
                )
            headings = {}
            for page in rendered:
                for attr, inner in re.findall(r"<h2([^>]*)>(.*?)</h2>", read(page), re.S):
                    got = re.search(r'id="([^"]+)"', attr)
                    if got:
                        plain = html_unescape(re.sub(r"<[^>]+>", "", inner))
                        headings.setdefault(re.sub(r"\s+", " ", plain).strip(), set()).add(got.group(1))
            for heading, anchor in examples:
                if heading not in headings:
                    fail(
                        "llms_anchor_rule_example_absent",
                        f"llms.txt gives {heading!r} as an example heading and no "
                        f"page carries a section heading with that text",
                    )
                elif heading_slug(heading) != anchor:
                    fail(
                        "llms_anchor_rule_example_wrong",
                        f"llms.txt says {heading!r} is #{anchor}; the rule the "
                        f"site applies gives #{heading_slug(heading)}",
                    )
                elif anchor not in headings[heading]:
                    fail(
                        "llms_anchor_rule_example_wrong",
                        f"llms.txt says {heading!r} is #{anchor}; the markup "
                        f"gives it {sorted(headings[heading])!r}",
                    )

    # 2026-11-19. The nine `CollectionPage` nodes are the site's eight topic
    # guides and its question index. Eight carry `headline` and it is the
    # node's own `name`; the question index carried none, so the one index
    # whose whole job is to be lifted question by question was the one
    # collection with no headline. A property eight of nine siblings carry is
    # a convention, and a convention nothing reads is the drift this file
    # exists to catch.
    for name in rendered:
        for node in nodes(docs[name]):
            if node.get("@type") != "CollectionPage" or len(node) < 3:
                continue
            if "headline" not in node:
                fail(
                    "collectionpage_without_headline",
                    f"{name}: CollectionPage {node.get('@id')} carries no headline",
                )
            elif node["headline"] != node.get("name"):
                fail(
                    "collectionpage_headline_not_name",
                    f"{name}: CollectionPage headline {node['headline']!r} "
                    f"against name {node.get('name')!r}",
                )

    # 2026-11-19. A shared site node is restated on every page that uses it,
    # and most of those restatements are deliberately partial: a dispatch
    # names `#priya-singh` with a name, a url and a job title and that is
    # correct. A restatement that carries the person's biography is not
    # partial, it is a full copy, and a full copy that drops a property is a
    # thinner node for any consumer that reads only that page. `#priya-singh`
    # on index.html carried her description, her employer and her expertise
    # and **not `mainEntityOfPage`**, which her own page has always asserted.
    # node_definition_conflict, added 11-17, compares scalars and so reads a
    # missing reference as an absence rather than a disagreement; this is the
    # half of that check which was missing. Only Person nodes are read,
    # because a Person's `url` names a page in this repository and so there is
    # always an unarguable canonical definition to compare against.
    person_defs = defaultdict(dict)
    for name in rendered:
        for node in nodes(docs[name]):
            ident = node.get("@id")
            if node.get("@type") != "Person" or not isinstance(ident, str) or len(node) < 3:
                continue
            person_defs[ident][name] = node
    for ident in sorted(person_defs):
        where = person_defs[ident]
        home = next(
            (n for n, node in where.items()
             if isinstance(node.get("url"), str) and node["url"].rsplit("/", 1)[-1] == n),
            None,
        )
        if home is None:
            continue
        full = set(where[home]) - {"@id", "@type"}
        for name, node in sorted(where.items()):
            if name == home or "description" not in node:
                continue
            missing = sorted(full - set(node))
            if missing:
                fail(
                    "person_restatement_incomplete",
                    f"{name}: {ident} restates the full node and omits "
                    f"{missing!r}, which {home} asserts",
                )

    # 2026-11-20. The grounding passes of 11-17, 11-18 and 11-19 read `about`
    # and `mentions` and made 395 entity references resolvable, one name to
    # one Wikidata item. `knowsAbout` was read by nothing. It is the property
    # that carries the site's expertise claims, and it sits on exactly the
    # three nodes a search or answer engine weighs authorship by:
    # `#organization`, `#priya-singh` and `#aanya-rao`. **All 29 entries were
    # bare strings**, and 13 of them named a concept the site identifies by
    # IRI on another page, nine in a different case from the site's own
    # canonical label - 'inventory management' against `Inventory
    # management`, 'order fulfillment' against `Order fulfillment`. So the
    # one-to-one mapping the 11-17 pass established was broken by the three
    # pages that never took part in it: index.html, priya-singh.html and
    # aanya-rao.html ground no entity of their own and between them made 29
    # unresolvable topical claims. Same shape as the FAQPage before 10-18 and
    # the 660 `ListItem` entries before 11-04: the node exists, the edge does
    # not.
    #
    # `knowsAbout` is now read by the entity loop above, so entity_without_id,
    # entity_id_two_names, entity_name_two_ids and entity_duplicated_in_list
    # cover it as they cover `about`. These two are what that loop cannot say.
    # The site's own entity nodes, which live inside the `about` list of a
    # top-level node rather than at the top level itself. `nodes()` yields
    # only `@graph` members, so the first version of this map read zero
    # entities and reported all 13 grounded entries as unknown.
    canon_entity = {}
    canon_by_name = {}
    for name in rendered:
        for node in nodes(docs[name]):
            if not isinstance(node, dict):
                continue
            for key in ("about", "mentions"):
                value = node.get(key)
                listed = value if isinstance(value, list) else [value]
                for ent in listed:
                    if not isinstance(ent, dict) or ent.get("@type") != "Thing":
                        continue
                    ident, same = ent.get("@id"), ent.get("sameAs")
                    if not (isinstance(ident, str) and ident.startswith(WIKIDATA)):
                        continue
                    if not isinstance(same, list):
                        continue
                    canon_entity.setdefault(ident, ent)
                    canon_by_name.setdefault(ent.get("name", "").lower(), ident)

    for name in rendered:
        for node in nodes(docs[name]):
            if not isinstance(node, dict):
                continue
            listed = node.get("knowsAbout")
            if not isinstance(listed, list):
                continue
            owner = node.get("@id") or node.get("name", "?")
            for entry in listed:
                if isinstance(entry, str):
                    hit = canon_by_name.get(entry.lower())
                    if hit:
                        fail(
                            "knowsabout_ungrounded_known_entity",
                            f"{name}: {owner} knows about '{entry}' as a bare "
                            f"string, and the site grounds that name at {hit}",
                        )
                    continue
                if not isinstance(entry, dict):
                    continue
                ident = entry.get("@id")
                # entity_without_id already reports an entry with a Wikidata
                # sameAs and no matching @id. What is left to say is that a
                # grounded entry must be the site's own node for that IRI and
                # not a fresh assertion: an expertise claim is the one place
                # a run would be tempted to invent an identifier, and
                # wikidata.org is unreachable from a run to check one.
                if not isinstance(ident, str) or ident not in canon_entity:
                    fail(
                        "knowsabout_entity_unknown",
                        f"{name}: {owner} knows about "
                        f"{entry.get('name', '?')!r} at {ident or 'no @id'}, "
                        "which the site asserts nowhere else",
                    )
                    continue
                want = canon_entity[ident]
                for prop in ("@type", "name", "sameAs"):
                    if entry.get(prop) != want.get(prop):
                        fail(
                            "knowsabout_entity_not_canonical",
                            f"{name}: {owner} knows about {ident} with "
                            f"{prop}={entry.get(prop)!r}, against "
                            f"{want.get(prop)!r} where the site defines it",
                        )

    # 2026-11-20. node_definition_conflict, added 11-17, compares scalars, and
    # person_restatement_incomplete, added 11-19, compares which properties
    # are present. Neither reads a value that is a list, and that is where the
    # one real disagreement on the site was hiding: `#priya-singh.knowsAbout`
    # held five topics on index.html and seven on priya-singh.html, so the
    # same identified Person claimed two different fields of expertise
    # depending on which page you read. A list is compared whole and only
    # where two definitions both assert it, because a partial restatement
    # that omits the property is correct JSON-LD and is the 11-19 check's
    # business, not this one's.
    list_defs = defaultdict(lambda: defaultdict(dict))

    def collect_lists(obj, page):
        if isinstance(obj, dict):
            ident = obj.get("@id")
            if isinstance(ident, str) and ident.startswith(SITE_NODE) and len(obj) > 1:
                for prop, value in obj.items():
                    if isinstance(value, list):
                        list_defs[ident][prop][page] = json.dumps(
                            value, sort_keys=True, ensure_ascii=False)
            for value in obj.values():
                collect_lists(value, page)
        elif isinstance(obj, list):
            for value in obj:
                collect_lists(value, page)

    for name in rendered:
        collect_lists(docs[name], name)
    for ident in sorted(list_defs):
        for prop, per_page in sorted(list_defs[ident].items()):
            variants = defaultdict(list)
            for page, value in per_page.items():
                variants[value].append(page)
            if len(variants) > 1:
                worst = sorted(variants.items(), key=lambda kv: -len(kv[1]))
                fail(
                    "node_list_conflict",
                    f"{ident}: {prop} has {len(variants)} different values "
                    f"across {len(per_page)} definitions; "
                    + " vs ".join(
                        f"{sorted(pages)[0]} says {value[:120]}"
                        for value, pages in worst[:2]
                    ),
                )

    # 2026-11-20. llms.txt is the file a model reads first, and its `##
    # Authors` block is where it reads who stands behind the archive. The
    # block named both authors, their job titles and their beats and said
    # nothing about what either knows, while the HTML asserted it for both.
    # The same gap the 11-17 pass closed for entities and the 11-19 pass for
    # section anchors: the site makes an assertion and the rendition it tells
    # a model to read instead of the page does not carry it. Generated from
    # each author page's own JSON-LD through the shared `expertise_line`, so
    # the page and the file cannot drift.
    if os.path.exists("llms.txt"):
        llms_text = read("llms.txt")
        block = llms_text.split("## Authors", 1)
        block = block[1].split("\n## ", 1)[0] if len(block) > 1 else ""
        for name in rendered:
            who = [
                node for node in nodes(docs[name])
                if isinstance(node, dict)
                and node.get("@type") == "Person"
                and node.get("url") == SITE_NODE[:-1] + name
                and isinstance(node.get("knowsAbout"), list)
            ]
            if not who:
                continue
            want = expertise_line(who[0]["knowsAbout"])
            entry = re.search(
                r"^- \[[^\]]+\]\(%s\):[^\n]*\n(?:  Expertise: ([^\n]*)\n)?"
                % re.escape(SITE_NODE[:-1] + name),
                block,
                re.M,
            )
            if entry is None:
                fail(
                    "llms_author_unlisted",
                    f"llms.txt: no '## Authors' entry for {name}",
                )
            elif entry.group(1) is None:
                fail(
                    "llms_author_without_expertise",
                    f"llms.txt: the entry for {name} carries no 'Expertise:' "
                    f"line; the page asserts {len(who[0]['knowsAbout'])} topics",
                )
            elif entry.group(1) != want:
                have = entry.group(1).split("; ")
                mine = want.split("; ")
                at = next(
                    (i for i, (a, b) in enumerate(zip(have, mine)) if a != b),
                    min(len(have), len(mine)),
                )
                fail(
                    "llms_author_expertise_mismatch",
                    f"llms.txt: the entry for {name} lists {len(have)} topics "
                    f"against {len(mine)} in the page's knowsAbout; first "
                    f"difference at position {at + 1}, "
                    f"{(have[at] if at < len(have) else '(nothing)')!r} where "
                    f"the page says "
                    f"{(mine[at] if at < len(mine) else '(nothing)')!r}",
                )

    # ---- added 2026-12-19: the two counts in llms.txt that nothing read.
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
            r"Shopify is %s on all (\d+) pages that name it"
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
                r"\[[^\]]+\]\(%s\):[^\n]*?Author archive with all (\d+)"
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

    # ------------------------------------- citation address and publisher
    # 2026-11-22. The 11-21 pass gave every citation an `@id` equal to its own
    # url, which makes the url the document's identity in this graph. All 253
    # cited urls were then fetched and each document's own `rel=canonical`
    # read: every one answered 200, and **27 were not the address the document
    # gives for itself**. A non-canonical url is therefore a second identifier
    # for a document that already has one, which is the anonymous-node problem
    # of 11-17 and 11-21 one level up, and it cannot be seen from inside the
    # tree. The 26 corrected spellings are listed so a later run cannot
    # reintroduce one by copying an old dispatch or following a stale link.
    NON_CANONICAL_CITATION = {
        # help.shopify.com moved its inventory manual into
        # /manual/inventory-and-locations/ and 6 citations stayed behind.
        "https://help.shopify.com/en/manual/products/inventory/fundamentals/inventory-states",
        "https://help.shopify.com/en/manual/products/inventory/managing-inventory-quantities/inventory-states",
        "https://help.shopify.com/en/manual/products/inventory/setup/selling-when-out-of-stock",
        "https://help.shopify.com/en/manual/products/inventory/transfers/receive-inventory",
        "https://help.shopify.com/en/manual/products/inventory/transfers",
        "https://help.shopify.com/en/manual/fulfillment/setup/fulfillable-inventory",
        # Five more help-centre documents that moved.
        "https://help.shopify.com/en/manual/orders/deferred-payments",
        "https://help.shopify.com/en/manual/orders/self-serve-returns",
        "https://help.shopify.com/en/manual/shopify-flow/advanced-workflows",
        "https://help.shopify.com/en/manual/promoting-marketing/create-marketing/create-marketing-automations",
        "https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/profit-reports",
        # Four urls with no /en/ locale segment, against 83 that carry one.
        "https://help.shopify.com/manual/orders/self-serve-returns/managing-returns",
        "https://help.shopify.com/manual/promoting-marketing/customer-emails",
        "https://help.shopify.com/manual/b2b/catalogs/creating-catalogs",
        "https://help.shopify.com/manual/checkout-settings/checkout-form-options",
        # shopify.dev: /2026-10/ and /unstable/ reference pages canonicalize
        # to /latest/, the API index to /latest, one guide lost a segment.
        "https://shopify.dev/docs/api/admin-graphql/2026-10/enums/OrderDisplayFulfillmentStatus",
        "https://shopify.dev/docs/api/admin-graphql/2026-10/objects/Abandonment",
        "https://shopify.dev/docs/api/admin-graphql/unstable/connections/FulfillmentOrderConnection",
        "https://shopify.dev/docs/api/admin-graphql/unstable/enums/PriceListCompareAtMode",
        "https://shopify.dev/docs/apps/build/orders-fulfillment/inventory-management-apps/manage-quantities-states",
        "https://shopify.dev/docs/api/admin-graphql",
        # community.shopify.com: three pre-migration Khoros addresses and one
        # slug spelled `fulfill` where the thread's own slug says `fulfil`.
        "https://community.shopify.com/c/payments-shipping-and/no-products-under-the-general-shipping-profile/m-p/1310423",
        "https://community.shopify.com/c/payments-shipping-and/why-are-new-products-missing-from-my-general-shipping-profile/m-p/1675492",
        "https://community.shopify.com/c/shopify-discussions/newly-added-shipping-rates-not-showing-at-checkout/td-p/1648336",
        "https://community.shopify.com/t/cannot-de-stock-item-from-location-because-of-unfulfilled-order-and-cannot-fulfill-the-order/19018",
        # support.boldcommerce.com: the cited slug is truncated mid-word.
        "https://support.boldcommerce.com/boldsubscriptions/why-don-t-shopify-price-updates-automatically-affe",
    }

    # The site's own entity nodes, by IRI, built the way the 11-20 knowsAbout
    # loop builds them: a full definition carries a name and a sameAs list, and
    # a dict holding nothing but an `@id` is a reference that cannot vouch for
    # itself. Rebuilt here rather than shared, because the knowsAbout block
    # below runs after this one and the order should not be load-bearing.
    pub_canon = {}
    for name in rendered:
        for node in nodes(docs[name]):
            if not isinstance(node, dict):
                continue
            for key in ("about", "mentions"):
                value = node.get(key)
                for ent in (value if isinstance(value, list) else [value]):
                    if not isinstance(ent, dict) or ent.get("@type") != "Thing":
                        continue
                    ident = ent.get("@id")
                    if not (isinstance(ident, str) and ident.startswith(WIKIDATA)):
                        continue
                    if isinstance(ent.get("sameAs"), list):
                        pub_canon.setdefault(ident, ent)

    host_publisher = defaultdict(set)   # citation host -> {publisher name}
    publisher_ids = defaultdict(set)    # publisher name -> {@id or None}
    last_segment = defaultdict(set)     # (host, final path segment) -> {url}

    for name in sorted(page_citations):
        for cite in page_citations[name]:
            url = cite.get("url") or ""
            label = cite.get("name", "?")

            if url in NON_CANONICAL_CITATION:
                fail(
                    "citation_url_not_canonical",
                    f"{name}: '{label}' cites {url}, which the document's own "
                    "rel=canonical says is not its address (read 2026-11-22)",
                )

            parts = [p for p in url.split("/")[3:] if p]
            if len(url.split("/")) > 2 and parts:
                last_segment[(url.split("/")[2], parts[-1])].add(url)

            # The publisher is stated twice on a citation: in the `publisher`
            # node, and in the name's own `Publisher | Title` prefix, which is
            # the only one of the two the md rendition and llms-full.txt show.
            # 352 of 371 used the pipe; five used a colon and fifteen named no
            # publication at all, so for those fifteen the two renditions the
            # site tells a model to read instead of the page said who
            # published nothing.
            before, sep, after = label.partition(" | ")
            if not sep or not before.strip() or not after.strip():
                fail(
                    "citation_name_without_publication",
                    f"{name}: '{label}' does not name a publication; the "
                    "house form is `Publisher | Title`",
                )

            pub = cite.get("publisher")
            if pub is None:
                fail("citation_without_publisher",
                     f"{name}: '{label}' names no publisher")
                continue
            if not isinstance(pub, dict):
                fail("citation_publisher_not_a_node",
                     f"{name}: '{label}' publisher is {pub!r}, not a node")
                continue
            if pub.get("@type") != "Organization":
                fail(
                    "citation_publisher_not_an_org",
                    f"{name}: '{label}' publisher is a "
                    f"{pub.get('@type') or 'typeless node'}; schema.org's "
                    "range for publisher is Organization or Person",
                )
            pub_name = pub.get("name")
            if not pub_name:
                fail("citation_publisher_without_name",
                     f"{name}: '{label}' publisher names nothing")
                continue
            if url.split("/")[2:3]:
                host_publisher[url.split("/")[2]].add(pub_name)
            publisher_ids[pub_name].add(pub.get("@id"))

            ident = pub.get("@id")
            if ident is None:
                continue
            # A grounded publisher has to be the site's own node for that IRI
            # and not a fresh assertion. wikidata.org is still refused from a
            # run, so a publisher is the one place a pass would be tempted to
            # invent an identifier it cannot check: the 10 third-party
            # publishers are named and carry no `@id` on purpose.
            if ident not in pub_canon:
                fail(
                    "citation_publisher_unknown_id",
                    f"{name}: '{label}' is published by {pub_name!r} at "
                    f"{ident}, which the site asserts nowhere else",
                )
                continue
            want = pub_canon[ident]
            for prop in ("name", "sameAs"):
                if pub.get(prop) != want.get(prop):
                    fail(
                        "citation_publisher_not_canonical",
                        f"{name}: '{label}' is published by {ident} with "
                        f"{prop}={pub.get(prop)!r}, against "
                        f"{want.get(prop)!r} where the site defines it",
                    )

    # One host publishes one publication, so a host given two publisher names
    # is a drift rather than a distinction. Reported per host because the
    # repair is to pick one.
    for host, names_seen in sorted(host_publisher.items()):
        if len(names_seen) > 1:
            fail(
                "citation_publisher_host_two_publishers",
                f"{host} is published by {sorted(names_seen)} on different pages",
            )
    # And one publisher is one organization, grounded or not grounded, never
    # both: a name that carries an IRI on one page and nothing on another
    # leaves a consumer merging half the references.
    for pub_name, ids in sorted(publisher_ids.items()):
        if len(ids) > 1:
            shown = sorted("none" if i is None else i for i in ids)
            fail(
                "citation_publisher_name_two_ids",
                f"publisher {pub_name!r} is identified as {shown} "
                "on different pages",
            )

    # llms.txt is the file a model reads first, and the 11-17, 11-19 and
    # 11-21 rule is that whatever the site makes identifiable is said once
    # there. Two facts are new today: the citations name their publisher, and
    # every cited url has been checked against the document's own canonical.
    # The paragraph is compared whole against LLMS_SOURCE_NOTE rather than
    # searched for a phrase, because the 11-21 writer and the 11-22 writer
    # both wrote this line from their own copy of it and the one that ran
    # second reverted the other. Both now import the constant above, and this
    # is what proves the file on disk agrees with it.
    if os.path.exists("llms.txt"):
        note = read("llms.txt")
        want = llms_source_note(page_citations)
        got = re.search(r"^Source citations: .*$", note, re.M)
        if not got:
            fail("llms_without_source_note", "llms.txt: no 'Source citations:' line")
        elif got.group(0) != want:
            at = next((i for i, (a, b) in enumerate(
                zip(got.group(0), want)) if a != b),
                min(len(got.group(0)), len(want)))
            fail(
                "llms_source_note_mismatch",
                "llms.txt: the Source citations paragraph differs from the "
                "one the corpus says is true, from character %d: %r against "
                "%r" % (at, got.group(0)[at:at + 70], want[at:at + 70]),
            )

    # The canonical sweep is the one claim in that paragraph a run cannot
    # re-derive, so the count it was taken at is recorded and compared with
    # the corpus. A dispatch that ships a url nobody has fetched fires this
    # rather than quietly widening the word "All". The remedy is to fetch the
    # new urls through the browser pane or WebFetch, read each rel=canonical,
    # correct any that answer with a different address, and then bump
    # CITATION_SWEEP_URLS and CITATION_SWEEP_DATE together.
    cited = citation_urls(page_citations)
    if len(cited) != CITATION_SWEEP_URLS:
        fail(
            "citation_sweep_stale",
            "the corpus cites %d distinct urls against the %d checked "
            "against their own rel=canonical on %s"
            % (len(cited), CITATION_SWEEP_URLS, CITATION_SWEEP_DATE),
        )

    # The offline half of the canonical finding, and the check that would have
    # caught the inventory-states triple without a single fetch.
    for (host, segment), group in sorted(last_segment.items()):
        if len(group) > 1 and (host, segment) not in EXCEPTIONS["citation_shared_last_segment"]:
            fail(
                "citation_shared_last_segment",
                f"{host} is cited at {len(group)} urls ending /{segment}: "
                f"{sorted(group)}; one document under two addresses, or an "
                "intended pair that belongs in EXCEPTIONS",
            )

    # ------------------------------------------ the card data line can wrap
    # Added 2026-11-22 (QA pass). .art-coord is the data line under the lead
    # card's artwork. The publishing run writes it with a non-breaking space
    # between every word, so the string cannot wrap, and the card clips it:
    # on 11-21 the reader was shown "PRODUCTS 1,482 . IN NO COLLECTION" with
    # the number cut off at 320px. That pass relaxed one space in that one
    # label; the run that shipped No 147 on 11-22 wrote the next label the
    # same way and the defect came back the next morning. The invariant is
    # that the label can break somewhere, which is one ordinary space.
    for name in rendered:
        for label in re.findall(r'<span class="art-coord">(.*?)</span>',
                                read(name), re.S):
            if " " not in html_unescape(label):
                fail("art_coord_unbreakable",
                     f"{name}: the .art-coord label {html_unescape(label)!r} "
                     f"holds no ordinary space, so it cannot wrap and the "
                     f"card clips it at the narrow widths")

    # ------------------------------ one blank line before every "## " heading
    # Added 2026-11-22 (QA pass). short_answer_tail above guards the
    # zero-blank-line direction, which is the one that changes what pandoc
    # renders. This guards the other direction, which changes nothing a parser
    # sees and is still two scripts writing one block two ways: 12 of 101 md
    # files opened "## The short answer" on two blank lines where 89 used one,
    # and 5 llms-full.txt segments did the same for "## Common questions" and
    # "## Read next".
    def heading_gap(text, label):
        for match in re.finditer(r"\n{3,}(## .+)", text):
            blanks = len(match.group(0)) - len(match.group(1)) - 1
            fail("rendition_heading_gap",
                 f"{label}: {blanks} blank lines before {match.group(1)[:48]!r}, "
                 f"where every other heading in the renditions has one")

    for md_path in sorted(glob.glob(os.path.join("md", "*.md"))):
        heading_gap(read(md_path), md_path)
    if os.path.exists("llms-full.txt"):
        for part in re.split(r"\n---\n", read("llms-full.txt")):
            url = re.search(r"^URL: \S+/(\S+)$", part, re.M)
            heading_gap(part, "llms-full.txt:" + (url.group(1) if url else "?"))

    # -------------------------- the renditions carry the playbook verbatim
    # Added 2026-11-22 (QA pass). The page's <pre id="playbook"> is the
    # authority: the HowTo steps have been held to it since 10-18. Both
    # renditions copy it into a fenced code block, and on 11-22 one md file
    # and three llms-full.txt segments had lost the fence in three different
    # ways, one of them swallowing 43% of the md file into a code block that
    # never closed. A fence that does not close is invisible to every check
    # that reads the text and obvious to every parser that renders it.
    def _playbook_fence(text):
        match = re.search(r"(?m)^```[a-zA-Z0-9]*\n(.*?)\n^```\s*$", text, re.S)
        return match.group(1) if match else None

    _llms_full_segments = {}
    if os.path.exists("llms-full.txt"):
        _full = read("llms-full.txt")
        _marks = [(m.start(), m.group(1)) for m in
                  re.finditer(r"^URL: " + re.escape(BASE) + r"(\S+)$", _full, re.M)]
        for _i, (_pos, _slug) in enumerate(_marks):
            _end = _marks[_i + 1][0] if _i + 1 < len(_marks) else len(_full)
            _llms_full_segments[_slug] = _full[_pos:_end]

    for name in rendered:
        page = read(name)
        block = re.search(r'<pre id="playbook"[^>]*>(.*?)</pre>', page, re.S)
        if not block:
            # Named 2026-12-07, following the 12-05 precedent for the lead
            # essay's three skips: an exemption that lives in a `continue`
            # is indistinguishable from a defect nobody checked. Two of the
            # 111 dispatches carry no playbook on purpose; any third one is
            # a dispatch that lost its playbook block.
            if name in posts and name not in EXCEPTIONS["playbook_exempt"]:
                fail("dispatch_without_playbook",
                     f"{name}: a dispatch with no <pre id=\"playbook\">, so "
                     f"the step-text and step-count checks skip it")
            continue
        want = html_unescape(re.sub(r"<[^>]+>", "", block.group(1))).strip("\n")
        md_path = os.path.join("md", name[:-5] + ".md")
        targets = []
        if os.path.exists(md_path):
            targets.append((md_path, read(md_path)))
        if name in _llms_full_segments:
            targets.append(("llms-full.txt:" + name, _llms_full_segments[name]))
        for label, text in targets:
            got = _playbook_fence(text)
            if got is None:
                opens = len([ln for ln in text.split("\n")
                             if ln.strip().startswith("```")])
                fail("playbook_rendition_mismatch",
                     f"{label}: no closed ``` fence around the playbook "
                     f"({opens} fence line(s) in the segment), so the block "
                     f"the page shows as a playbook renders as prose or runs "
                     f"to the end of the file as code")
            elif got != want:
                fail("playbook_rendition_mismatch",
                     f"{label}: the fenced playbook is not the page's "
                     f"<pre id=\"playbook\"> verbatim "
                     f"({len(got.splitlines())} lines against "
                     f"{len(want.splitlines())})")

    # ------------------------ a page node names its document the way it does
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
        if got and got.endswith(TITLE_SUFFIX):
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
        want = html_unescape(re.sub(r"\s+", " ", article["headline"])).strip()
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
        _dispatches = len(set(re.findall(r'href="/?([a-z0-9\-]+)\.html#faq-', _page)))
        _questions = 0
        for node in nodes(docs[_qi]):
            if node.get("@type") == "ItemList":
                _questions = len(node.get("itemListElement", []))
        _body = re.sub(r"<script.*?</script>", " ", _page, flags=re.S)
        _body = re.sub(r"<style.*?</style>", " ", _body, flags=re.S)
        _prose = re.sub(r"\s+", " ", html_unescape(re.sub(r"<[^>]+>", " ", _body)))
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
            for _claim in re.findall(r"\b(\d[\d,]*)\s+(?:Dugong field )?dispatches\b",
                                     _text):
                if int(_claim.replace(",", "")) != _dispatches:
                    fail("question_index_count_claim",
                         f"{_qi} ({_label}): claims {_claim} dispatches, "
                         f"its own #faq-N links reach {_dispatches}")
            for _claim in re.findall(r"\ball (\d[\d,]*) of them\b", _text):
                if int(_claim.replace(",", "")) != _questions:
                    fail("question_index_count_claim",
                         f"{_qi} ({_label}): claims all {_claim} of them, "
                         f"its own ItemList holds {_questions}")


    # --------------------------------------- section, range and guide naming
    # A dispatch states its section in four renditions at once: the
    # <meta property="article:section">, the BlogPosting articleSection, the
    # <category> of its feed item and the "- Section:" line of its Markdown
    # twin. Nothing had ever read any of them. On 2026-11-25 all four were read
    # for the first time and 103 of 104 dispatches were right: "research" is
    # the site's content-type pill and 6,437 cards carry it, so a uniform
    # "Research" is the convention rather than drift. The exception was the one
    # page where it mattered. the-death-of-the-drag-and-drop-builder.html is
    # the site's lead essay, labelled "essay" by both cards that link to it and
    # by the homepage tag filter, and all four of its machine-readable
    # renditions filed it as Research. articleSection is what places a document
    # in a publication's taxonomy, so the only non-research piece on the site
    # was invisible as one to every engine that reads the field.
    #
    # The pill is the authority because it is the rendition a reader sees.
    # The window is 20,000 characters because the longest card body carrying a
    # pill on the site today is 2,780, and a 2,600 bound silently missed the
    # homepage featured card during this pass's own planted-defect run. The
    # match is still non-greedy to the first </a>, so a wider bound cannot
    # reach into the next card.
    _pill = {}
    for _name in rendered:
        _page = read(_name)
        for _m in re.finditer(r'<a[^>]+href="([a-z0-9\-]+\.html)"[^>]*>(.{0,20000}?)</a>',
                              _page, re.S):
            _target = _m.group(1)
            if _target not in posts:
                continue
            _tag = re.search(r'class="tag tag-([a-z]+)">([^<]+)<', _m.group(2))
            if _tag:
                _pill.setdefault(_target, {}).setdefault(_tag.group(2).strip(), set()).add(_name)
    for _name in posts:
        _labels = _pill.get(_name)
        if not _labels:
            fail("article_section_no_card_tag",
                 f"{_name}: no card anywhere links to it with a content-type pill, "
                 f"so its section field is grounded in nothing")
            continue
        if len(_labels) > 1:
            _shown = []
            for _k, _v in sorted(_labels.items()):
                _pages = sorted(_v)
                _where = ", ".join(_pages[:3]) + (
                    f" and {len(_pages) - 3} more" if len(_pages) > 3 else "")
                _shown.append(f"{_k!r} on {len(_pages)} card(s) ({_where})")
            fail("card_tag_two_labels",
                 f"{_name}: cards disagree about what it is: " + "; ".join(_shown))
            continue
        _label = next(iter(_labels))
        _page = read(_name)
        _said = {}
        _meta = re.search(r'property="article:section" content="([^"]*)"', _page)
        if _meta:
            _said["meta article:section"] = _meta.group(1)
        for _node in nodes(docs[_name]):
            if _node.get("@type") in ("BlogPosting", "Article") and _node.get("articleSection"):
                _said["articleSection"] = _node["articleSection"]
        _md = "md/" + _name.replace(".html", ".md")
        if os.path.exists(_md):
            _line = re.search(r"^- Section: (.+)$", read(_md), re.M)
            if _line:
                _said["md Section line"] = _line.group(1).strip()
        for _item in items:
            _link = _item.find("link")
            if _link is not None and (_link.text or "").endswith("/" + _name):
                _cat = _item.find("category")
                if _cat is not None:
                    _said["feed category"] = (_cat.text or "").strip()
        for _where, _value in sorted(_said.items()):
            if _value.lower() != _label.lower():
                fail("article_section_not_card_tag",
                     f"{_name} ({_where}): says {_value!r}, every card that links to it "
                     f"says {_label!r}")

    # Nine pages write a date range beside a list of dispatches they own: the
    # eight topic guides and the two author archives. On 2026-11-25 the ranges
    # were read against those lists for the first time. The eight guides agreed
    # exactly. priya-singh.html claimed MAY 28 2026 -> OCT 24 2026 while the
    # first card ten lines below it was dated NOV 25 and 12 of her dispatches
    # had shipped after the date the masthead named as her last. The publishing
    # run had rewritten that page the same morning and updated the count beside
    # the range without touching the range, which is the 2026-11-24 shape: a
    # number written twice on one page disagreeing with itself. The 2026-10-24
    # rule was "every count a page writes next to a list it owns agrees with
    # that list"; a date range is a count of a different kind and was outside
    # it.
    _months = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
    _published = {}
    for _name in posts:
        for _node in nodes(docs[_name]):
            if _node.get("@type") == "BlogPosting" and _node.get("datePublished"):
                _published[_name] = _node["datePublished"][:10]
    for _name in rendered:
        _page = read(_name)
        for _m in re.finditer(r"([A-Z]{3} \d\d(?: \d{4})?) " + glyph("\u2192") +
                              r" ([A-Z]{3} \d\d \d{4})",
                              _page):
            _linked = [_u for _u in set(re.findall(r'href="([a-z0-9\-]+\.html)"', _page))
                       if _u in _published]
            if not _linked:
                fail("archive_date_range_claim",
                     f"{_name}: writes the range {_m.group(1)} -> {_m.group(2)} "
                     f"and links no dated dispatch")
                continue
            _dates = sorted(_published[_u] for _u in _linked)
            def _stamp(_iso):
                _y, _mo, _d = _iso.split("-")
                return f"{_months[int(_mo) - 1]} {_d} {_y}"
            _want_start, _want_end = _stamp(_dates[0]), _stamp(_dates[-1])
            _have_start = _m.group(1)
            if len(_have_start) <= 6:
                _have_start = f"{_have_start} {_want_start[-4:]}"
            if _have_start != _want_start:
                fail("archive_date_range_claim",
                     f"{_name}: range starts {_have_start}, its own "
                     f"{len(_dates)} dated dispatches start {_want_start}")
            if _m.group(2) != _want_end:
                fail("archive_date_range_claim",
                     f"{_name}: range ends {_m.group(2)}, its own "
                     f"{len(_dates)} dated dispatches end {_want_end}")

    # A dispatch names its guide twice: the BlogPosting's isPartOf
    # CollectionPage and the middle crumb of its BreadcrumbList. Both carry a
    # name and a url. On 2026-11-25 all 103 filed dispatches agreed, and
    # renaming one crumb in a scratch tree changed nothing the checker noticed.
    # The 2026-11-24 pass found nine page nodes naming their document something
    # the document does not call itself; this is the same hole one level up,
    # where the thing being named is the guide rather than the article.
    for _name in posts:
        _art = None
        _crumbs = []
        for _node in nodes(docs[_name]):
            if _node.get("@type") == "BlogPosting":
                _art = _node
            if _node.get("@type") == "BreadcrumbList":
                _crumbs = _node.get("itemListElement", []) or []
        if _art is None:
            continue
        _part = _art.get("isPartOf") or []
        if isinstance(_part, dict):
            _part = [_part]
        _cols = [_p for _p in _part if isinstance(_p, dict)
                 and _p.get("@type") == "CollectionPage"]
        if not _cols:
            # Named exemption rather than a silent skip, 2026-12-05.
            if _name not in EXCEPTIONS["guide_membership_exempt"]:
                fail("dispatch_without_guide",
                     f"{_name}: isPartOf names no CollectionPage, so this "
                     f"dispatch declares membership of no topic guide and the "
                     f"breadcrumb-against-guide check does not read it")
            continue
        if len(_cols) > 1:
            fail("breadcrumb_guide_not_collection",
                 f"{_name}: isPartOf names {len(_cols)} CollectionPages")
            continue
        _col = _cols[0]
        _col_url = (_col.get("url") or "").rstrip("/")
        _hit = []
        for _c in _crumbs:
            _it = _c.get("item")
            _url = _it if isinstance(_it, str) else (_it or {}).get("@id") or ""
            if _url.rstrip("/") == _col_url:
                _hit.append(_c)
        if not _hit:
            fail("breadcrumb_guide_not_collection",
                 f"{_name}: isPartOf names the guide {_col.get('name')!r} at "
                 f"{_col_url}, and no breadcrumb crumb points there")
            continue
        if _hit[0].get("name") != _col.get("name"):
            fail("breadcrumb_guide_not_collection",
                 f"{_name}: breadcrumb calls its guide {_hit[0].get('name')!r}, "
                 f"isPartOf calls the same url {_col.get('name')!r}")


    # ----------------------------------------------- 2026-11-25 QA pass
    # Four invariants, one per defect that pass found, each of which the
    # checker was blind to on the morning it ran.

    # A FAQPage Question node is addressed at #faq-N. On 2026-11-25 the last
    # two nodes on how-to-make-shopify-wholesale-customers-tax-exempt carried
    # each other's anchors: #faq-4 named the AI-verification question and
    # carried its answer while #faq-4 on the page is the tax-charging one, so
    # an engine lifting the node landed on a different question than it
    # quoted. The question index, the md twin and llms-full.txt all followed
    # the page, which is why nothing else caught it. Both halves are checked
    # because the name and the answer moved together.
    _FAQ_ITEM = re.compile(
        r'<div class="faq-item" id="(faq-\d+)">\s*<h2 class="faq-q"[^>]*>(.*?)'
        r'</h2>\s*<p class="faq-a" id="([^"]+)">(.*?)</p>', re.S)

    def _flat(chunk):
        return re.sub(r"\s+", " ", html_unescape(re.sub(r"<[^>]+>", "", chunk))).strip()

    for name in posts:
        text = read(name)
        on_page = {}
        for anchor, question, answer_id, answer in _FAQ_ITEM.findall(text):
            on_page[anchor] = (_flat(question), _flat(answer), answer_id)
        if not on_page:
            # Named exemption rather than a silent skip, 2026-12-05. A page
            # with FAQPage JSON-LD and no visible questions is the defect this
            # check exists for, so the exemption only excuses having neither.
            if name not in EXCEPTIONS["faq_exempt"]:
                fail("faq_not_on_page",
                     f"{name}: no visible .faq-item this check can read, so "
                     f"its FAQ JSON-LD is compared against nothing")
            continue
        for block in re.findall(
                r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', text, re.S):
            try:
                data = json.loads(block)
            except Exception:
                continue  # jsonld_parse owns this

            def _questions(node, out):
                if isinstance(node, dict):
                    if node.get("@type") == "Question":
                        out.append(node)
                    for value in node.values():
                        _questions(value, out)
                elif isinstance(node, list):
                    for value in node:
                        _questions(value, out)

            found = []
            _questions(data, found)
            for node in found:
                anchor = (node.get("@id") or "").split("#")[-1]
                if anchor not in on_page:
                    continue
                want_q, want_a, answer_id = on_page[anchor]
                got_q = re.sub(r"\s+", " ", node.get("name", "")).strip()
                if got_q != want_q:
                    fail("faqpage_anchor_text_mismatch",
                         f"{name}: the Question addressed #{anchor} is named "
                         f"{got_q!r} and #{anchor} on the page asks {want_q!r}")
                answer = node.get("acceptedAnswer") or {}
                got_a = re.sub(r"\s+", " ", answer.get("text", "")).strip()
                if got_a and got_a != want_a:
                    fail("faqpage_anchor_text_mismatch",
                         f"{name}: the answer under #{anchor} is not the "
                         f"<p class=\"faq-a\"> the page shows at #{answer_id}")

    # llms-full.txt is the rendition answer engines are pointed at, and on
    # 2026-11-25 it headed the FAQ three ways: 75 segments wrote
    # "## Frequently asked questions", 8 wrote "## FAQ" and 20 wrote the
    # "## Common questions" that the page, all 103 md twins and this file's
    # own SECTION_BY_LABEL agree on. Every one of those segments advertised
    # "Common questions (...#faq-heading)" in its own `Section anchors:`
    # header line, so 83 headers named a section their body did not contain.
    # The existing check reads that header line against the md and never
    # reads the body, which is how four spellings survived. Nine of them also
    # wrote each question as a bold run inside a paragraph instead of the
    # `### ` heading the other 94 use, so the question stopped being a unit
    # anything could address or lift.
    _SEG = re.compile(r"(?m)(?=^URL: %s)" % re.escape(BASE))

    def _unfenced(chunk):
        out, fenced = [], False
        for line in chunk.split("\n"):
            if line.lstrip().startswith("```"):
                fenced = not fenced
                continue
            if not fenced:
                out.append(line)
        return "\n".join(out)

    if llms_full:
        for segment in _SEG.split(llms_full):
            if not segment.startswith("URL: "):
                continue
            seg_name = segment.split("\n", 1)[0][len(BASE) + 5:].strip()
            header = segment.split("\n\n", 1)[0]
            anchors = [ln for ln in header.split("\n")
                       if ln.startswith("Section anchors: ")]
            if not anchors or "Common questions (" not in anchors[0]:
                continue
            plain = _unfenced(segment)
            heads = re.findall(r"(?m)^## (.+)$", plain)
            if "Common questions" not in [h.strip() for h in heads]:
                other = [h.strip() for h in heads
                         if re.search(r"(?i)question|faq", h)]
                fail("llms_full_faq_label",
                     f"{seg_name}: the segment header advertises "
                     f"'Common questions' and the body heads that section "
                     f"{(other[0] if other else 'nothing')!r}")
                continue
            after = plain.split("\n## Common questions", 1)[1]
            stop = re.search(r"(?m)^(## |---$)", after)
            block = after[:stop.start()] if stop else after
            if not re.search(r"(?m)^### ", block):
                n_bold = len(re.findall(r"(?m)^\*\*[^*]+\?\*\*", block))
                fail("llms_full_faq_question_level",
                     f"{seg_name}: its {n_bold} questions are bold runs "
                     f"inside a paragraph, not the '### ' headings the md "
                     f"twin and the other segments give them")

    # A dispatch's section structure is one thing said in three places. On
    # 2026-11-25 four segments of llms-full.txt headed sections the page does
    # not carry, and one md twin dropped one the page does. Both directions
    # matter: section_anchor_pairs builds the advertised anchor list from the
    # md, so a heading the md drops is a section of the page that no
    # rendition gives an address to, and a heading llms-full adds is one an
    # engine can cite and a reader cannot find. Furniture is excluded because
    # the FAQ and Read next blocks are sections of the page without being
    # <h2>s inside the article.
    _FURNITURE = set(SECTION_BY_LABEL)
    for name in posts:
        if name in EXCEPTIONS["rendition_section_structure"]:
            continue
        md_path = os.path.join("md", name[:-5] + ".md")
        if not os.path.exists(md_path):
            continue
        text = read(name)
        start = re.search(r"<article\b", text)
        if not start:
            continue
        article = text[start.start(): text.find("</article>", start.start())]
        page_heads = [
            _flat(inner) for attr, inner in
            re.findall(r"<h2([^>]*)>(.*?)</h2>", article, re.S)
            if not any(cls in attr for cls in NON_SECTION_H2)
        ]
        md_heads = [h.strip() for h in re.findall(
            r"(?m)^## (.+)$", _unfenced(read(md_path)))
            if h.strip() not in _FURNITURE]
        if md_heads != page_heads:
            missing = [h for h in page_heads if h not in md_heads]
            extra = [h for h in md_heads if h not in page_heads]
            fail("rendition_section_headings",
                 f"{md_path}: md heads {len(md_heads)} sections and the page "
                 f"carries {len(page_heads)}; missing from md {missing[:2]}, "
                 f"not on the page {extra[:2]}")
        if llms_full:
            at = llms_full.find("URL: %s%s" % (BASE, name))
            if at >= 0:
                end = llms_full.find("\nURL: %s" % BASE, at + 10)
                chunk = llms_full[at: end if end > 0 else len(llms_full)]
                lf_heads = [h.strip() for h in re.findall(
                    r"(?m)^## (.+)$", _unfenced(chunk))
                    if h.strip() not in _FURNITURE]
                if lf_heads != page_heads:
                    missing = [h for h in page_heads if h not in lf_heads]
                    extra = [h for h in lf_heads if h not in page_heads]
                    fail("rendition_section_headings",
                         f"{name}: its llms-full.txt segment heads "
                         f"{len(lf_heads)} sections and the page carries "
                         f"{len(page_heads)}; missing {missing[:2]}, "
                         f"not on the page {extra[:2]}")

    # The site quotes with straight marks: 1,125 quoted phrases in running
    # prose and, before this pass, exactly one of 541 FAQ questions with
    # curly ones, which travelled into the page, its JSON-LD, the question
    # index twice, the md twin and llms-full.txt. The brand tagline is the
    # one deliberate exception and is written with &ldquo;/&rdquo; entities
    # on 98 pages, so a literal curly mark anywhere is the defect shape.
    for name in sorted(glob.glob("*.html")) + sorted(glob.glob("md/*.md")) + [
            "llms.txt", "llms-full.txt", "feed.xml"]:
        if not os.path.exists(name):
            continue
        body = read(name)
        hits = len(re.findall(r"[“”]", body))
        if hits:
            spot = re.search(r".{0,45}[“”].{0,45}", body, re.S)
            fail("curly_double_quote",
                 f"{name}: {hits} literal curly double quote(s) where the "
                 f"site writes straight ones: "
                 f"{re.sub(chr(10), ' ', spot.group(0)) if spot else ''!r}")

    # The 11-25 pass added curly_double_quote and read the double glyph only.
    # The single glyph is the same defect and nothing had read it, which is
    # how four apostrophes on two dispatches reached three renditions each
    # on 2026-12-09: `&rsquo;` three times in Nº 159 and once in
    # how-to-generate-shopify-product-descriptions-with-ai, each one carried
    # into that dispatch's md twin and into llms-full.txt, so a plain-text
    # reader was served the literal string `aren&rsquo;t` on one page and the
    # literal U+2019 glyph on the other. The site writes 3,502 straight
    # apostrophes inside words across 125 of its 126 rendered pages, so the
    # majority is not in doubt. Both spellings are read, in both directions:
    # the literal glyph anywhere, and the three entity forms anywhere,
    # because an HTML entity in a .md, .txt or .xml rendition is not markup,
    # it is four to eight characters of noise in the middle of a word. The
    # deliberate curly string on this site is the brand tagline, which is
    # written &ldquo;/&rdquo; and is a double quote, so the single glyph has
    # no sanctioned use here at all.
    for name in sorted(glob.glob("*.html")) + sorted(glob.glob("md/*.md")) + [
            "llms.txt", "llms-full.txt", "feed.xml"]:
        if not os.path.exists(name):
            continue
        body = read(name)
        literal = len(re.findall(r"\u2018|\u2019", body))
        entity = len(re.findall(r"&rsquo;|&lsquo;|&#8216;|&#8217;|&#x2018;|&#x2019;",
                                body, re.I))
        if literal or entity:
            spot = re.search(
                r".{0,45}(?:\u2018|\u2019|&rsquo;|&lsquo;|&#8216;|&#8217;"
                r"|&#x2018;|&#x2019;).{0,45}", body, re.S | re.I)
            fail("curly_apostrophe",
                 f"{name}: {literal} literal curly single quote(s) and "
                 f"{entity} entity form(s) where the site writes straight "
                 f"apostrophes: "
                 f"{re.sub(chr(10), ' ', spot.group(0)) if spot else ''!r}")

    # A segment's `Section anchors:` header is its own table of contents, and
    # until 2026-11-26 nothing read it against the body it describes. The
    # 11-25 pass added llms_full_faq_label for the FAQ heading alone, which
    # is one row of that table; this is the whole table, both directions.
    # It is the check the 11-25 report's closing lesson asks for: a check
    # that compares one file's index against another file has verified two
    # summaries and zero content. On 2026-11-26 three segments advertised
    # "Read next (...#related-heading)" and carried no "## Read next" body,
    # while their md twins carried it, and nothing saw them: the FAQ check
    # only reads the FAQ row, and rendition_section_headings excludes the
    # FAQ and Read next blocks as furniture, which is exactly where the gap
    # was. The one dispatch whose section structure is a live editorial
    # question is exempt through the same set rendition_section_headings
    # uses.
    _ADVERTISED_EXEMPT = {"how-to-make-shopify-wholesale-customers-tax-exempt.html"}
    if llms_full:
        for segment in _SEG.split(llms_full):
            if not segment.startswith("URL: "):
                continue
            seg_name = segment.split("\n", 1)[0][len(BASE) + 5:].strip()
            header = segment.split("\n\n", 1)[0]
            line = [ln for ln in header.split("\n")
                    if ln.startswith("Section anchors: ")]
            if not line:
                continue
            advertised = [
                re.sub(r"\s*\(https?://[^)]*\)\s*$", "", part).strip()
                for part in line[0][len("Section anchors: "):].split("; ")
                if part.strip()
            ]
            body = [h.strip() for h in
                    re.findall(r"(?m)^## (.+)$", _unfenced(segment))]
            # The two directions do not share an exception set. A header
            # that advertises a section the body does not contain is a
            # defect on every dispatch but one: on
            # how-to-make-shopify-wholesale-customers-tax-exempt.html the
            # three names in question are the editorial renames the 11-25
            # report left for a writer, and the sections themselves are
            # present under other names. A body heading the header does not
            # list is the other half of that same editorial question, so
            # there the wider set applies.
            if seg_name not in _ADVERTISED_EXEMPT:
                for label in advertised:
                    if label not in body:
                        fail("llms_full_section_advertised_absent",
                             f"{seg_name}: its header advertises the section "
                             f"{label!r} and the body has no '## {label}'")
            if seg_name not in EXCEPTIONS["rendition_section_structure"]:
                for head in body:
                    if head not in advertised:
                        fail("llms_full_section_unadvertised",
                             f"{seg_name}: the body heads {head!r} and its "
                             f"own 'Section anchors:' line does not list it")

    # Rendered prose writes "&" as "&amp;": 474 of them against, on
    # 2026-11-26, two bare ones. Dispatch No 151 shipped "Google & YouTube"
    # into two visible <p class="faq-a"> answers the morning this check was
    # written. A bare ampersand in a text node is invalid HTML, html-validate
    # flags it, and it is one following character away from being parsed as
    # an entity reference. Script blocks are skipped because JSON-LD is not
    # HTML text and writes the character raw and correctly.
    _ENTITY = re.compile(r"&(?![a-zA-Z][a-zA-Z0-9]{1,8};|#[0-9]+;|#x[0-9a-fA-F]+;)")
    for name in sorted(rendered):
        body = read(name)
        body = re.sub(r"(?s)<script\b.*?</script>", "", body)
        body = re.sub(r"(?s)<style\b.*?</style>", "", body)
        body = re.sub(r"(?s)<!--.*?-->", "", body)
        text = re.sub(r"<[^>]+>", " ", body)
        for hit in _ENTITY.finditer(text):
            fail("raw_ampersand",
                 f"{name}: a bare '&' in rendered prose where the site "
                 f"writes '&amp;': "
                 f"{re.sub(chr(10), ' ', text[max(0, hit.start() - 35):hit.start() + 35]).strip()!r}")
        # Attribute values are text too, and a meta description or an href
        # query string is the other half of the same defect. None today;
        # the check is here so the half that is clean stays clean.
        for tag in re.finditer(r"(?s)<[a-zA-Z][^>]*>", body):
            for attr in re.finditer(r'([a-zA-Z-]+)="([^"]*)"', tag.group(0)):
                if _ENTITY.search(attr.group(2)):
                    fail("raw_ampersand",
                         f"{name}: a bare '&' in the {attr.group(1)} "
                         f"attribute: {attr.group(2)[:70]!r}")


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
        if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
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
        _hit = re.search(r'"datePublished":\s*"([^"]+)"', read(_name))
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
                if not re.fullmatch(r"\.[A-Za-z][-\w]*", selector or ""):
                    fail("speakable_selector_unsupported",
                         f"{name}: speakable names {selector!r}, which is not a "
                         f"single class selector; this check reads those only, "
                         f"so it must not be left to pass in silence")
                    continue
                token = selector[1:]
                if not re.search(r'class="[^"]*\b' + re.escape(token) + r'\b[^"]*"', text):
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


    # ------------------------------------------- head fields nothing read
    # Added 2026-11-29 (second pass). Eight fields stated on every page that
    # none of the then 148 categories opened. Each was measured before its
    # check was written and each held, so none of this is a repair; it is the
    # 11-25 lesson applied, that an unread field is unverified however
    # uniform it looks, and the 11-29 one, that a claim checked only against
    # copies of itself is unverified in a worse way. Every comparison below
    # therefore terminates somewhere outside the field's own renditions: the
    # PNG on disk, the <html lang> attribute, the sitemap, or the graph.
    _FONT_HOST = "fonts.googleapis.com"
    _FONT_MARK = "onload=\"this.media='all'\""
    for name in rendered:
        page = read(name)
        # ---- the font stylesheet must not block first paint
        # Measured 2026-11-29 in the container with the font response delayed
        # 2s: blocking first contentful paint 2172ms on index.html against
        # 172ms for the non-blocking triple, and the sheet applies either way.
        # It is the site's only external resource, so this one link is the
        # whole of its render-blocking cost. The pattern is pinned here rather
        # than in a template because each publishing run types the <head> as a
        # literal inside its own throwaway builder.
        # The noscript fallback is a stylesheet link with no media="print",
        # and that is correct: it is what a reader with JavaScript off gets.
        # It has to come out of the page before the blocking scan, or the
        # pattern this check exists to require is what it reports. The first
        # version of this check did exactly that and fired on all 120 pages.
        _outside_ns = re.sub(r"<noscript>.*?</noscript>", " ", page, flags=re.S)
        _font_links = re.findall(r'<link[^>]*%s[^>]*>' % re.escape(_FONT_HOST),
                                 _outside_ns)
        _sheets = [l for l in _font_links if 'rel="stylesheet"' in l]
        _blocking = [l for l in _sheets if 'media="print"' not in l]
        if not re.search(r'<link[^>]*%s' % re.escape(_FONT_HOST), page):
            pass
        elif _blocking:
            fail("font_css_blocking",
                 f"{name}: the Google Fonts stylesheet blocks first paint: "
                 f"{_blocking[0][:120]}")
        else:
            _preload = [l for l in _font_links
                        if 'rel="preload"' in l and 'as="style"' in l]
            _async = [l for l in _sheets if _FONT_MARK in l]
            _noscript = re.findall(
                r'<noscript><link rel="stylesheet" href="[^"]*%s[^"]*" /></noscript>'
                % re.escape(_FONT_HOST), page)
            if not (len(_preload) == 1 and len(_async) == 1 and len(_noscript) == 1):
                fail("font_css_pattern",
                     f"{name}: expected one preload, one non-blocking "
                     f"stylesheet and one noscript fallback for the font CSS, "
                     f"found {len(_preload)}, {len(_async)} and {len(_noscript)}")
            else:
                _urls = set(re.findall(
                    r'href="(https://%s/css2\?[^"]+)"' % re.escape(_FONT_HOST), page))
                if len(_urls) != 1:
                    fail("font_css_pattern",
                         f"{name}: the font links name {len(_urls)} different "
                         f"URLs; a reader would fetch each of them")
        # ---- the rest need a page node and a graph, which 404.html has not
        if name in EXCEPTIONS["noindex_allowed"]:
            continue
        # list(), not the bare generator: `_post` below drains it, and the
        # author-@id loop and the inLanguage set both read it afterwards. As a
        # generator they read an exhausted iterator and silently saw nothing.
        _graph = list(nodes(docs[name]))
        _post = [n for n in _graph
                 if n.get("@type") in ("BlogPosting", "Article")]

        def _meta_of(_key, _attr="property", _page=page):
            _m = re.search(r'<meta %s="%s" content="([^"]*)"'
                           % (_attr, re.escape(_key)), _page)
            return _m.group(1) if _m else None

        # ---- article:published_time / article:modified_time
        _pairs = (("article:published_time", "datePublished"),
                  ("article:modified_time", "dateModified"))
        for _key, _field in _pairs:
            _said = _meta_of(_key)
            if _said is None:
                continue
            _held = [n[_field][:10] for n in _post if n.get(_field)]
            if _held and _said[:10] != _held[0]:
                fail("article_time_claim",
                     f"{name}: <meta {_key}> says {_said} and its "
                     f"{_field} says {_held[0]}")
            if _key == "article:modified_time":
                _lm = lastmod.get(expected_url(name))
                if _lm and _said[:10] != _lm[:10]:
                    fail("article_time_claim",
                         f"{name}: <meta {_key}> says {_said} and its "
                         f"sitemap lastmod says {_lm}")
        # ---- article:author / meta name=author
        _author_names = []
        for _node in _post:
            _a = _node.get("author")
            for _one in (_a if isinstance(_a, list) else [_a]):
                if isinstance(_one, dict) and _one.get("name"):
                    _author_names.append(_one["name"])
                elif isinstance(_one, dict) and _one.get("@id"):
                    for _cand in _graph:
                        if _cand.get("@id") == _one["@id"] and _cand.get("name"):
                            _author_names.append(_cand["name"])
        _channels = {"meta name=author": _meta_of("author", "name"),
                     "meta article:author": _meta_of("article:author")}
        for _where, _value in sorted(_channels.items()):
            if _value is None:
                continue
            if _author_names and _value != _author_names[0]:
                fail("article_author_claim",
                     f"{name}: {_where} says {_value!r} and the "
                     f"BlogPosting author is {_author_names[0]!r}")
        if (_channels["meta name=author"] and _channels["meta article:author"]
                and _channels["meta name=author"] != _channels["meta article:author"]):
            fail("article_author_claim",
                 f"{name}: the two author meta tags disagree: "
                 f"{_channels['meta name=author']!r} and "
                 f"{_channels['meta article:author']!r}")
        # ---- og:locale against <html lang> and every inLanguage
        _locale = _meta_of("og:locale")
        _lang = re.search(r'<html lang="([^"]+)"', page)
        if _locale is None:
            fail("og_locale_claim",
                 f"{name}: no og:locale, so a share card has no language")
        else:
            _base = _locale.split("_")[0]
            if _lang and _base != _lang.group(1).split("-")[0]:
                fail("og_locale_claim",
                     f"{name}: og:locale says {_locale} and <html lang> says "
                     f"{_lang.group(1)}")
            _in = sorted({n["inLanguage"] for n in _graph
                          if isinstance(n.get("inLanguage"), str)})
            for _value in _in:
                if _value.split("-")[0] != _base:
                    fail("og_locale_claim",
                         f"{name}: og:locale says {_locale} and an inLanguage "
                         f"on the same page says {_value}")
            if len(_in) > 1:
                fail("og_locale_claim",
                     f"{name}: the graph states {len(_in)} different "
                     f"inLanguage values: {', '.join(_in)}")
        # ---- og:image:width / height against the PNG on disk
        _w, _h = _meta_of("og:image:width"), _meta_of("og:image:height")
        if _w or _h:
            _src = _meta_of("og:image") or ""
            _local = _src.rsplit("/", 1)[-1].split("#")[0].split("?")[0]
            if not _local or not os.path.exists(_local):
                fail("og_image_meta_dims",
                     f"{name}: og:image names {_src!r}, which is not a file "
                     f"in this tree, so its stated size is unverifiable")
            else:
                _size = _png_size(_local)
                if _size is None:
                    fail("og_image_meta_dims",
                         f"{name}: og:image:width/height state {_w}x{_h} for "
                         f"{_local}, whose dimensions this check cannot read")
                elif (_w, _h) != (str(_size[0]), str(_size[1])):
                    fail("og_image_meta_dims",
                         f"{name}: og:image:width/height state {_w}x{_h} for "
                         f"{_local}, which is {_size[0]}x{_size[1]}")
        # ---- the two image alt channels
        _oga, _twa = _meta_of("og:image:alt"), _meta_of("twitter:image:alt", "name")
        if (_oga is None) != (_twa is None):
            fail("image_alt_channel_mismatch",
                 f"{name}: one of og:image:alt and twitter:image:alt is "
                 f"present and the other is not")
        elif _oga is not None and _oga != _twa:
            fail("image_alt_channel_mismatch",
                 f"{name}: og:image:alt and twitter:image:alt differ")

    # ---- keywords, in the renditions that are one writer's output
    # The md line and the JSON-LD field agree on all 107 dispatches, so they
    # are locked to each other. The meta tag is a different list on 86 pages
    # and is deliberately NOT locked: see the 11-29-2 report, open item on
    # which list is authoritative. What holds regardless of that answer is
    # that a list exists, says something, and is this page's own.
    _kw_meta, _kw_ld, _kw_md = {}, {}, {}

    def _split_kw(_value):
        if isinstance(_value, list):
            return [str(_x).strip() for _x in _value]
        return [_x.strip() for _x in str(_value).split(",")]

    for name in rendered:
        page = read(name)
        _m = re.search(r'<meta name="keywords" content="([^"]*)"', page)
        if _m:
            _kw_meta[name] = _split_kw(_m.group(1))
        elif name not in EXCEPTIONS["noindex_allowed"]:
            fail("keywords_missing",
                 f"{name}: no <meta name=\"keywords\">, which every other "
                 f"rendered page carries")
        for _node in nodes(docs[name]):
            if _node.get("@type") in ("BlogPosting", "Article") and _node.get("keywords"):
                _kw_ld[name] = _split_kw(_node["keywords"])
    for name in posts:
        _md = "md/" + name.replace(".html", ".md")
        if not os.path.exists(_md):
            continue
        _line = re.search(r"(?mi)^- keywords:\s*(.*)$", read(_md))
        if _line:
            _kw_md[name] = _split_kw(_line.group(1))
        if name not in _kw_ld:
            fail("keywords_missing",
                 f"{name}: a dispatch with no keywords in its BlogPosting")
        if name not in _kw_md:
            fail("keywords_missing",
                 f"{name}: a dispatch whose md twin states no keywords")
    for name in sorted(set(_kw_ld) & set(_kw_md)):
        if _kw_ld[name] != _kw_md[name]:
            _only_ld = [k for k in _kw_ld[name] if k not in _kw_md[name]]
            _only_md = [k for k in _kw_md[name] if k not in _kw_ld[name]]
            fail("keywords_rendition_divergence",
                 f"{name}: the BlogPosting keywords and the md twin's "
                 f"keywords line differ: "
                 f"{len(_only_ld)} only in the JSON-LD ({', '.join(_only_ld[:3])}), "
                 f"{len(_only_md)} only in the md ({', '.join(_only_md[:3])})"
                 if (_only_ld or _only_md) else
                 f"{name}: the BlogPosting keywords and the md twin's "
                 f"keywords line hold the same phrases in a different order")
    _seen = {}
    for _where, _lists in (("meta", _kw_meta), ("JSON-LD", _kw_ld)):
        for name, _list in sorted(_lists.items()):
            _clean = [k for k in _list if k]
            if not _clean:
                fail("keywords_missing",
                     f"{name}: its {_where} keywords list is empty")
                continue
            # A stray or trailing comma leaves an empty phrase in the list.
            # Found by a planted defect that this check's first version let
            # through: it dropped empty entries before counting, so a list
            # reading ", scheduled price change, ..." passed in silence.
            # 0 of the 333 lists on the site carry one today.
            if len(_clean) != len(_list):
                fail("keywords_empty_entry",
                     f"{name}: its {_where} keywords list holds "
                     f"{len(_list) - len(_clean)} empty phrase(s), so a comma "
                     f"is stray or trailing")
            _dupes = sorted({k for k in _clean if _clean.count(k) > 1})
            if _dupes:
                fail("keywords_duplicate_within_page",
                     f"{name}: its {_where} keywords list repeats "
                     f"{', '.join(repr(d) for d in _dupes)}")
            _key = (_where, tuple(sorted(_clean)))
            if _key in _seen:
                fail("keywords_shared_between_pages",
                     f"{name}: its {_where} keywords list is identical to "
                     f"{_seen[_key]}'s, so neither page's topic is its own")
            else:
                _seen[_key] = name

    # A frosted panel is a legibility device only while the blur applies.
    # `.nav` is rgba(246,246,241,.72) over whatever article text happens to be
    # scrolling beneath it, and nothing else holds that text back. Rendered at
    # 390px on 2026-11-29 with backdrop-filter disabled, the text ran straight
    # through the wordmark and all three nav links. The site carried no
    # @supports block of any kind at the time, on any page. This check is the
    # pairing rule: a selector that leans on backdrop-filter for contrast must
    # ship a fallback for the browsers that do not apply it.
    for name in sorted(rendered):
        body = read(name)
        if "backdrop-filter" not in body:
            continue
        if "@supports not ((backdrop-filter" not in body:
            fail("backdrop_filter_without_fallback",
                 f"{name}: uses backdrop-filter for a translucent panel and "
                 f"carries no '@supports not ((backdrop-filter ...' fallback, "
                 f"so the content behind it is legible wherever the blur is not")

    # Decorative glyphs the site paints as typography are furniture, not
    # content, and every one of them is aria-hidden so a screen reader does
    # not read it out: the byline and hero dividers, the author avatar. On
    # 2026-11-29 one was not. index.html carried
    # <span class="quote-mark">"</span>, a 52px lime quote glyph above a
    # pull-quote heading, exposed to assistive technology while its four
    # siblings on the same page were hidden. The exposed one is the one
    # nobody reads, which is the shape this site keeps producing.
    _DECORATIVE = ("quote-mark", "hero-divider", "byline-divider",
                   "author-ava", "card-rule", "dot")
    for name in sorted(rendered):
        body = read(name)
        # The predicate is a glyph, not a class: an empty <span class="dot">
        # is a CSS circle with no text node and a screen reader reads nothing
        # from it. The class stays on the list so the day someone puts a
        # character inside one, this fires.
        for tag in re.finditer(r'<span\b([^>]*)>([^<]*)</span>', body):
            attrs, inner = tag.group(1), tag.group(2)
            if not inner.strip():
                continue
            cls = re.search(r'class="([^"]*)"', attrs)
            if not cls:
                continue
            classes = cls.group(1).split()
            if not any(c in _DECORATIVE for c in classes):
                continue
            if 'aria-hidden="true"' not in attrs:
                fail("decorative_glyph_not_hidden",
                     f"{name}: <span class={cls.group(1)!r}> is decorative "
                     f"typography and is not aria-hidden=\"true\", so a screen "
                     f"reader reads the glyph out as content")


    # ------------------------------------------------- claims that rot on a
    # ------------------------------------------------- calendar boundary
    # Added 2026-12-04. `ticker_month` above was the only member of this
    # class the checker held, and it was the pass's one red invariant on
    # arrival: November held 16 dispatches, the span said 16, and it had been
    # false since 00:00 on 2026-12-01 because the month turned rather than
    # because anything broke. These two are the rest of the class. Both are
    # true today and both are false on 2027-01-01, on every page at once, and
    # no publishing run goes back over a footer or a masthead.
    #
    # The predicate is "behind the current year", not "not equal to", because
    # a page published in June legitimately keeps saying 2026 for the rest of
    # 2026, and because a range adopted later ("(c) 2024-2026") should pass on
    # its last year. Years ahead of the current one are left alone: that is a
    # different defect and this check has never seen one.
    _this_year = datetime.now().year
    # Two spellings on the site, 46 literal and 73 as the entity, both
    # rendering identically; the numeric forms are read too so a later run
    # cannot reintroduce the blind spot in a third spelling.
    _YEAR_CLAIM = re.compile(
        glyph("\u00a9") + r"\s*"
        r"(?:(\d{4})\s*[-\u2013\u2014]\s*)?(\d{4})")
    _year_targets = sorted(rendered) + sorted(stubs)
    for _extra in ("feed.xml",):
        if os.path.exists(_extra):
            _year_targets.append(_extra)
    for _name in _year_targets:
        for _m in _YEAR_CLAIM.finditer(read(_name)):
            _stated = int(_m.group(2))
            if _stated < _this_year:
                fail("copyright_year_stale",
                     f"{_name}: the copyright notice says {_m.group(0).strip()!r} "
                     f"and the year is {_this_year}; one sed over the tree "
                     f"moves every notice at once")

    # The masthead's volume label carries the year beside the volume number.
    # Only the year is read here: the volume number is an editorial series
    # label and nothing on the site says what increments it.
    if "index.html" in rendered:
        _home = read("index.html")
        # `\S{0,4}?` read the literal separator and could not have read
        # `&middot;`, which is eight characters: the label would have gone to
        # "no parseable VOL. label" rather than being read. Widened 2026-12-05.
        _vol = re.findall(r"VOL\.\s*(\d+)\s*(?:" + glyph("\u00b7") +
                          r"|[-\u2013\u2014/])?\s*(\d{4})", _home)
        if not _vol:
            fail("masthead_year_stale", "index.html: no parseable VOL. label")
        else:
            for _num, _year in _vol:
                if int(_year) < _this_year:
                    fail("masthead_year_stale",
                         f"index.html: the masthead says VOL. {_num} "
                         f"· {_year} and the year is {_this_year}; the "
                         f"label appears twice because the ticker duplicates "
                         f"its track")
    # ------------------------------------------- publisher identity
    # 2026-12-15. Two absences on the single canonical #organization
    # definition, which lives on index.html; the other 127 pages carry
    # deliberately partial restatements and that is the 11-19 rule.
    #
    # legalName: the node named the publisher "Dugong" while 127 of this
    # site's own footers read "Dugong AI Inc." and so does dugong.live's. The
    # one node an answer engine attributes a citation to carried a brand name
    # and no legal entity, with the string sitting in the visible page the
    # whole time. The second check ties the graph to the page, which is the
    # house rule that a structured value is one the page already asserts, and
    # is what stops a later run editing this to something no footer says.
    #
    # employee: both Person nodes have named #organization through worksFor
    # since they were written - 116 restatements for #priya-singh and 3 for
    # #aanya-rao - and the Organization named neither back. Adjacency in a
    # @graph asserts no relationship, which this file has enforced for
    # hasPart since 10-18, for the guides since 11-04, for the part nodes
    # since 11-18 and for the Blog since 12-14. A crawler could reach the
    # publisher from any of 119 author references and could not get from the
    # publisher to one author.
    # The canonical definition is the one carrying knowsAbout. Measured on
    # 2026-12-15 across all 128 pages: 463 bare @id references, 126 partial
    # restatements holding exactly (logo, name, url), and one node holding
    # (description, knowsAbout, logo, name, sameAs, url), on index.html. The
    # first version of this check keyed on `logo` and read the LAST of the
    # 127 nodes that carry one, which is a partial restatement, and so
    # reported the defect it had just fixed - the 12-08 lesson that a count
    # taken after the wrong discriminator is a subset, not coverage.
    ORG_LEGAL_NAME = "Dugong AI Inc."
    _org_id = BASE + "#organization"
    _org_canon = []
    _persons_defined, _worksfor = set(), {}
    for _name in sorted(rendered):
        _stack = list(nodes(docs[_name]))
        while _stack:
            _o = _stack.pop()
            if isinstance(_o, dict):
                if _o.get("@id") == _org_id and "knowsAbout" in _o:
                    _org_canon.append((_name, _o))
                if _o.get("@type") == "Person" and "@id" in _o:
                    # A dict holding nothing but an @id is a reference, not a
                    # definition; counting it would let a reference vouch for
                    # itself, which is the 11-04 ListItem lesson.
                    if len(_o) > 2:
                        _persons_defined.add(_o["@id"])
                    _w = _o.get("worksFor")
                    if isinstance(_w, dict) and _w.get("@id") == _org_id:
                        _worksfor.setdefault(_o["@id"], _name)
                _stack.extend(list(_o.values()))
            elif isinstance(_o, list):
                _stack.extend(list(_o))

    if len(_org_canon) != 1:
        # Unparseable rather than absent is still a failure, which is the
        # 12-07 rule: a check that reports nothing because it found nothing
        # to read is the same as no check at all.
        fail("organization_without_legalname",
             "expected exactly 1 canonical %s definition (the one carrying "
             "knowsAbout) across the %d rendered pages and found %d, so the "
             "publisher identity was NOT checked"
             % (_org_id, len(rendered), len(_org_canon)))
    else:
        _org_page, _org = _org_canon[0]
        _legal = _org.get("legalName")
        if not _legal:
            fail("organization_without_legalname",
                 "%s: %s carries no legalName, while the footer says %r on "
                 "the pages that have one" % (_org_page, _org_id,
                                              ORG_LEGAL_NAME))
        elif _legal != ORG_LEGAL_NAME:
            fail("organization_without_legalname",
                 "%s: %s says legalName %r against %r in the footer"
                 % (_org_page, _org_id, _legal, ORG_LEGAL_NAME))
        else:
            # The string has to be one a reader is shown, not only one the
            # graph asserts, so this reads visible_text and not the raw file.
            # The first version read the raw file and could not fail: the
            # JSON-LD block it was checking is itself in those bytes, so the
            # graph vouched for its own visibility. Planted by stripping the
            # footer string from all 127 pages and watching nothing fire,
            # which is the 11-04 self-vouching lesson in a new place.
            #
            # The boundary matters as much as the source. folded() drops the
            # period, so a plain substring test for "dugong ai inc" also
            # matches "Dugong AI Incorporated". The bound is written as a
            # pair of lookarounds over the only characters folded() can emit
            # rather than as a word-boundary escape, because the first
            # version of this writer put a literal backspace byte in the
            # pattern: the escape did not survive being written through a
            # generator, the check then matched nothing, and it fired on a
            # clean tree. A pattern with no backslash in it cannot do that.
            # 404.html carries no footer and is exempt by the count being
            # over pages that say it rather than over all of them.
            _legal_pat = re.compile(
                "(?<![a-z0-9])" + re.escape(folded(ORG_LEGAL_NAME))
                + "(?![a-z0-9])")
            _seen_in_page = sum(
                1 for _n in sorted(rendered)
                if _legal_pat.search(visible_text(read(_n))))
            if _seen_in_page == 0:
                fail("organization_legalname_not_visible",
                     "%s declares legalName %r and not one of the %d "
                     "rendered pages says it anywhere a reader can see"
                     % (_org_id, ORG_LEGAL_NAME, len(rendered)))
            else:
                notes.append(
                    "publisher identity: %s carries legalName %r, visible on "
                    "%d of %d rendered pages"
                    % (_org_id, ORG_LEGAL_NAME, _seen_in_page, len(rendered)))

        _employee = _org.get("employee")
        _employee = _employee if isinstance(_employee, list) else (
            [_employee] if isinstance(_employee, dict) else [])
        _employee_ids = {e.get("@id") for e in _employee
                         if isinstance(e, dict) and e.get("@id")}
        for _pid, _where in sorted(_worksfor.items()):
            if _pid not in _employee_ids:
                fail("worksfor_not_reciprocated",
                     "%s says it worksFor %s (on %s among others) and %s "
                     "does not name it in employee"
                     % (_pid, _org_id, _where, _org_id))
        for _eid in sorted(_employee_ids):
            if _eid not in _persons_defined:
                fail("organization_employee_unresolved",
                     "%s: employee names %s, which no page on this site "
                     "defines as a Person" % (_org_page, _eid))

    # ------------------------------------------ page node, publisher + about
    # 2026-12-16. Measured by dumping each page's own canonical page node
    # rather than counting node instances, which is the 12-15 rule: the first
    # measurement keyed on @type, read the restatements, and reported 115 of
    # 116, because WebPage is restated on every page that references one.
    #
    # Against each page's own node, the one whose url is the page's own
    # canonical url: all 9 CollectionPage and both ProfilePage nodes have
    # carried publisher and description since they were written, and not one
    # of the 116 dispatch WebPage nodes carried either. The 11-16 pass gave
    # the dispatches this node and set url, name, inLanguage, isPartOf,
    # primaryImageOfPage, mainEntity, breadcrumb and both dates; nothing has
    # read it since against the convention its own siblings keep. A property
    # 11 of 11 siblings carry is a convention, and a convention nothing reads
    # is the drift this file exists to catch, which is the 11-19 headline
    # rule in the node type that has the most siblings.
    #
    # This is the node mainEntityOfPage points at, so it is what a consumer
    # resolving "what page is this" lands on, and on 116 of 127 it declared
    # the page type and its dates and said nothing about who published it or
    # what it is about.
    #
    # Neither value is new. description is the page's own meta description
    # verbatim, which is what the 11 siblings carry and is already this
    # page's og:description and twitter:description; it is deliberately NOT
    # BlogPosting.description, which on a dispatch is the article's opening
    # paragraph and a different string. publisher is a bare @id reference,
    # the 12-14 and 12-15 precedent, because every one of these pages already
    # defines #organization in the same graph through BlogPosting.publisher
    # and a restatement is one more thing that can drift.
    _PAGE_NODE_TYPES = ("WebPage", "CollectionPage", "ProfilePage")
    _orgs_defined = set()
    _own_page_nodes = {}
    for _name in sorted(rendered):
        _want = expected_url(_name)
        for _o in nodes(docs[_name]):
            _t = _o.get("@type")
            # A dict holding nothing but @type and @id is a reference, not a
            # definition; counting one would let a reference vouch for
            # itself, which is the 11-04 ListItem lesson. The writer for this
            # edit learned the same thing the hard way: its first version
            # keyed the node span on the @id alone, matched this page node
            # AND the mainEntityOfPage reference to it, and so found nothing
            # to edit on all 116 pages.
            if _t == "Organization" and _o.get("@id") and len(_o) > 2:
                _orgs_defined.add(_o["@id"])
            if _t in _PAGE_NODE_TYPES and _o.get("url") == _want and len(_o) > 2:
                _own_page_nodes[_name] = _o

    if len(_own_page_nodes) == 0:
        # Unparseable rather than absent is still a failure, the 12-07 rule.
        fail("pagenode_without_publisher",
             "found no page node of any of %s whose url is its own page, "
             "across the %d rendered pages, so the page nodes were NOT "
             "checked" % (", ".join(_PAGE_NODE_TYPES), len(rendered)))
    _pagenode_seen = 0
    for _name in sorted(_own_page_nodes):
        _o = _own_page_nodes[_name]
        _pagenode_seen += 1
        _pub = _o.get("publisher")
        if not _pub:
            fail("pagenode_without_publisher",
                 "%s: %s carries no publisher, while all %d CollectionPage "
                 "and ProfilePage nodes on this site carry one"
                 % (_name, _o.get("@id"), 11))
        else:
            _pid = _pub.get("@id") if isinstance(_pub, dict) else None
            if not _pid:
                fail("pagenode_publisher_unresolved",
                     "%s: %s names a publisher that is not a node with an "
                     "@id: %r" % (_name, _o.get("@id"), _pub))
            elif _pid not in _orgs_defined:
                fail("pagenode_publisher_unresolved",
                     "%s: %s names publisher %s, which no page on this site "
                     "defines as an Organization" % (_name, _o.get("@id"),
                                                     _pid))
        _desc = _o.get("description")
        _meta = re.search(r'<meta name="description" content="([^"]*)"',
                          read(_name))
        if not _desc:
            fail("pagenode_without_description",
                 "%s: %s carries no description, while all %d CollectionPage "
                 "and ProfilePage nodes on this site carry one and it is "
                 "their own meta description" % (_name, _o.get("@id"), 11))
        elif _meta and _desc != _meta.group(1):
            # The house rule is that a structured value is one the page
            # already asserts. This is what stops a later run writing a
            # description into the graph that the page itself does not say,
            # which is the 10-18 defect shape.
            fail("pagenode_description_not_page_desc",
                 "%s: %s says description %r against the page's own meta "
                 "description %r" % (_name, _o.get("@id"), _desc[:60],
                                     _meta.group(1)[:60]))
    if _pagenode_seen:
        notes.append(
            "page nodes: %d of %d rendered pages define their own page node, "
            "every one carrying a publisher and its own meta description"
            % (_pagenode_seen, len(rendered)))

    # ----------------------------------------------- md twin lead summary
    # 2026-12-16. See 05-add-md-lead-check.py's docstring for the measurement.
    # The md twin's lead blockquote is its only one-line summary and the dek
    # is nowhere else in the file, so on the 86 twins whose lead is the meta
    # description the page's visible subtitle is absent from the rendition
    # entirely, while llms-full.txt opens 113 of 116 segments with it.
    # Which of the two the lead should be is editorial and is in the report;
    # what is held here is that it is one of them, which is true whatever
    # that call turns out to be - the 11-29 keywords precedent.
    _lead_kinds = {"meta": 0, "dek": 0}
    _lead_read = 0
    for _name in sorted(posts):
        _md = os.path.join("md", _name[:-5] + ".md")
        if not os.path.exists(_md):
            continue
        _body = read(_md)
        _text = read(_name)
        # The lead is the first blockquote AND it has to come before the
        # metadata list: the READING callout later in the file is also a
        # blockquote, so taking the first is not enough on its own. A twin
        # that had lost its lead would otherwise hand this check the callout
        # and pass, which is the 12-07 unparseable lesson.
        _m = re.search("^> (.+)$", _body, re.M)
        _canon = _body.find("\n- Canonical:")
        if _m is None or (_canon != -1 and _m.start() > _canon):
            fail("md_lead_unparseable",
                 "%s: no lead blockquote before the metadata list, so its "
                 "one-line summary was NOT checked" % _md)
            continue
        _lead_read += 1
        _lead = _m.group(1).strip()
        _meta = re.search('<meta name="description" content="([^"]*)"', _text)
        _meta = _meta.group(1).strip() if _meta else None
        _dk = re.search('class="article-dek"[^>]*>(.*?)</p>', _text, re.S)
        _dek = re.sub(r"\s+", " ", re.sub("<[^>]+>", "", _dk.group(1))).strip() \
            if _dk else None
        if _meta is not None and _lead == _meta:
            _lead_kinds["meta"] += 1
        elif _dek is not None and _lead == _dek:
            _lead_kinds["dek"] += 1
        else:
            fail("md_lead_not_on_page",
                 "%s: the lead summary is neither this page's meta "
                 "description nor its visible dek, so it is a sentence the "
                 "page never says: %r" % (_md, _lead[:90]))
    if _lead_read:
        notes.append(
            "md twin lead summaries: %d read, %d carry the page's meta "
            "description and %d its visible dek; llms-full.txt opens its "
            "segments with the dek, so the two renditions disagree on the "
            "%d where the twin carries the meta description (editorial, see "
            "the 12-16 report)"
            % (_lead_read, _lead_kinds["meta"], _lead_kinds["dek"],
               _lead_kinds["meta"]))

    # Coverage, counted rather than inferred. The 12-05 lesson is that a
    # widened check that reads everything and a check that still reads nothing
    # print the same line, so the two checks repaired on 12-07 say how many
    # pages they actually read.
    if _readnext_seen[1] < _readnext_seen[0] and _readnext_seen[1] == 0:
        fail("readnext_section_unparseable",
             "the READ NEXT check parsed 0 of %d candidate pages"
             % _readnext_seen[0])
    if _md_seen[0] != len(posts):
        fail("markdown_alternate_coverage",
             "the Markdown alternate check read %d of %d dispatches"
             % (_md_seen[0], len(posts)))
    if _shortans_seen[1] == 0:
        fail("short_answer_heading_unparseable",
             "the short-answer check parsed 0 of %d pages"
             % _shortans_seen[0])

    # Added 2026-12-08: the tree these invariants certified may not be the
    # tree a reader is served. See publish_state's docstring.
    publish_state()

    # Added 2026-12-25: and whether anything else is served alongside it.
    served_junk(robots)

    # --------------------------------------------------------------- report
    print(f"seo-check: {len(rendered)} rendered pages, {len(stubs)} redirect stubs, "
          f"{len(posts)} dispatches, {len(locs)} sitemap URLs, {len(items)} feed items")
    for note in notes:
        print("  note:", note)
    if not fails:
        print("seo-check: PASS - every invariant holds")
        return 0
    total = sum(len(v) for v in fails.values())
    print(f"seo-check: FAIL - {total} problem(s) in {len(fails)} category(ies)")
    for key in sorted(fails):
        entries = fails[key]
        print(f"\n  {key} ({len(entries)}):")
        for entry in entries if not quiet else entries[:10]:
            print(f"    - {entry}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
