import io, re, sys

P = "_tools/seo-check.py"
src = open(P, encoding="utf-8").read()
orig = src
edits = []

def sub(old, new, label):
    global src
    n = src.count(old)
    if n != 1:
        print(f"REFUSED {label}: search text occurs {n} times, not once")
        sys.exit(1)
    src = src.replace(old, new)
    edits.append(label)

# ---- 1. the helper -------------------------------------------------------
old_helper_anchor = '''def folded(value):
    return re.sub(r"\\s+", " ", re.sub(r"[^a-z0-9 ]", " ", value.lower())).strip()
'''
new_helper = '''def folded(value):
    return re.sub(r"\\s+", " ", re.sub(r"[^a-z0-9 ]", " ", value.lower())).strip()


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
'''
sub(old_helper_anchor, new_helper, "glyph() helper")

# ---- 2. import -----------------------------------------------------------
m = re.search(r"^import .*$", src, re.M)
old_imports = src[m.start():src.index("\n\n", m.start())]
if "codepoint2name" not in old_imports:
    sub(old_imports, old_imports + "\nfrom html.entities import codepoint2name",
        "codepoint2name import")

# ---- 3. READING callout: read both spellings, and never go quiet ---------
sub('''        callout = re.search(
            r'<span class="callout-mark">&#9670; READING</span>\\s*<span>(.*?)</span>',
            text, re.S,
        )
        md_path = os.path.join("md", name[:-5] + ".md")
        if not callout or not os.path.exists(md_path):
            continue''',
    '''        # Widened 2026-12-05 from `&#9670;` alone, which read 75 of the 109
        # dispatches: the other 34 write the mark as a literal diamond and
        # this check walked past every one of them without a word. An
        # unparseable callout is a failure now, for the reason the ticker
        # gives above: a check that reports nothing because it found nothing
        # to read is the same as no check at all, and this one guards the
        # rendition an answer engine is pointed at.
        callout = re.search(
            r'<span class="callout-mark">' + glyph("\\u25c6") +
            r' READING</span>\\s*<span>(.*?)</span>',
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
            continue''',
    "reading_callout both spellings + loud on unparseable")

# ---- 4. guide heading ----------------------------------------------------
sub('''        head = re.search(r"&#9670; (\\d+) DISPATCHES IN THIS GUIDE", text)''',
    '''        head = re.search(glyph("\\u25c6") + r" (\\d+) DISPATCHES IN THIS GUIDE", text)''',
    "guide heading both spellings")

# ---- 5. ticker -----------------------------------------------------------
sub('''    TICKER = re.compile(r"(?:&#9670;|\\u25c6) (\\d+) MIN READ "
                        r"(?:&middot;|\\u00b7) ([\\d,]+) WORDS")''',
    '''    # Hand-rolled alternation replaced 2026-12-05 by the shared helper, which
    # adds the numeric spellings the hand-rolled pair did not read.
    TICKER = re.compile(glyph("\\u25c6") + r" (\\d+) MIN READ " +
                        glyph("\\u00b7") + r" ([\\d,]+) WORDS")''',
    "ticker via helper")

# ---- 6. date-range arrow -------------------------------------------------
sub('''        for _m in re.finditer(r"([A-Z]{3} \\d\\d(?: \\d{4})?) &rarr; ([A-Z]{3} \\d\\d \\d{4})",
                              _page):''',
    '''        for _m in re.finditer(r"([A-Z]{3} \\d\\d(?: \\d{4})?) " + glyph("\\u2192") +
                              r" ([A-Z]{3} \\d\\d \\d{4})",
                              _page):''',
    "date-range arrow both spellings")

# ---- 7. copyright claim via helper --------------------------------------
sub('''    _YEAR_CLAIM = re.compile(
        r"(?:©|&copy;|&#169;|&#x0*a9;)\\s*"
        r"(?:(\\d{4})\\s*[-–—]\\s*)?(\\d{4})", re.I)''',
    '''    _YEAR_CLAIM = re.compile(
        glyph("\\u00a9") + r"\\s*"
        r"(?:(\\d{4})\\s*[-\\u2013\\u2014]\\s*)?(\\d{4})")''',
    "copyright claim via helper")

# ---- 8. VOL separator ----------------------------------------------------
sub('''        _vol = re.findall(r"VOL\\.\\s*(\\d+)\\s*\\S{0,4}?\\s*(\\d{4})", _home)''',
    '''        # `\\S{0,4}?` read the literal separator and could not have read
        # `&middot;`, which is eight characters: the label would have gone to
        # "no parseable VOL. label" rather than being read. Widened 2026-12-05.
        _vol = re.findall(r"VOL\\.\\s*(\\d+)\\s*(?:" + glyph("\\u00b7") +
                          r"|[-\\u2013\\u2014/])?\\s*(\\d{4})", _home)''',
    "VOL separator both spellings")

open(P, "w", encoding="utf-8").write(src)
print("applied:", len(edits), "edits")
for e in edits:
    print("  -", e)
