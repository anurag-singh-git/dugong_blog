# SEO/GEO pass, 2026-12-09

`seo-check.py` was green on arrival and green on exit:

```
arrival 10:38   126 rendered pages, 82 redirect stubs, 113 dispatches, 125 sitemap URLs, 113 feed items
                PASS - every invariant holds
exit    10:58   126 rendered pages, 82 redirect stubs, 113 dispatches, 125 sitemap URLs, 113 feed items
                PASS - every invariant holds
```

No reader-facing page was written this pass. One word of the checker was, and
the argument for spending the hour there rather than on the page tree is in
Part 3 item 1: **the live domain is serving a tree from 12-05 and nothing any
recent pass has built is reaching a crawler.** Until that ships, another
uncommitted page edit is worth nothing and a checker that cannot be trusted
costs every future run.

The 12-08 report closed by asking for one thing: read the 92 skip sites that
have never fired. That is done. **None of the 92 is a dead check.** The finding
is somewhere the `continue` audit could not have reached.

## Part 1 - What this pass found

### 1. A generator read twice, and two checks that had never read anything

`_graph = nodes(docs[name])` binds a **generator**. The statement immediately
after it, `_post = [n for n in _graph ...]`, drains it. Two later reads of
`_graph` in the same loop body therefore iterated an exhausted iterator:

| line | what it exists to do | what it read |
|---|---|---|
| 5446 | resolve an author given as a bare `@id` | nothing, on all 126 pages |
| 5476 | compare `og:locale` against every `inLanguage` in the graph | nothing, on all 126 pages |

**125 of 126 rendered pages carry `inLanguage` on a top-level graph node**, on
`BlogPosting` (226), `WebPage` (113), `FAQPage` (112), `HowTo` (111),
`CollectionPage` (9), `ProfilePage` (2), `WebSite` and `Blog`. The check whose
job is to compare that against `og:locale` had never once read one of them, and
neither had the `len(_in) > 1` branch beside it that catches a page claiming
two languages at the same time. Both were green because both were blind.

Nothing on the site is actually wrong: `og:locale` is `en_US`, `<html lang>` is
`en`, every `inLanguage` is `en`, and `feed.xml` says `en-us`. The defect is
that **no check had established that**, on any page, ever. A language change,
a translated section, or a single page shipped with the wrong `inLanguage`
would have passed every run since the check was written.

The idiom is already understood in this file. `nodes(docs[name])` is called at
27 sites: 20 are `for node in nodes(...)`, a single pass that cannot be read
twice, and **6 are `page_nodes = list(nodes(...))`**, the correct spelling for
a value read more than once. Line 5411 was the one lapse, and it is the only
one of the 27 that binds a bare generator to a name and then reads it three
times.

An AST scan for the whole class found **one such site in 5,750 lines**: the
checker's own `yield`-bearing functions are discoverable, so a variable bound
to a bare call of one and read more than once in the same scope is mechanically
findable. One hit is the argument for having looked, not against it.

This is the same finding as the last four, in a fifth register. A glyph the
check could not match (12-04), a tag it could not parse (12-07), a declaration
flag it could not read (12-08), and now **an iterator it had already
consumed**. Each time, a green check had read less than its note claimed.
**The unit to audit is not the skip. It is the read.**

### 2. The 92 cold skip sites were the wrong thing to audit

The 12-08 report asked for them to be read, and reading them settles very
little. A `continue` is cold for two reasons that look identical from outside:

```
for name in rendered:                        # 126 - the candidate set
    for bad in re.findall(BAD, read(name)):  #   0 - nothing matched
        fail("site_name_in_link_text", ...)
```

That loop is cold because the site is clean. A loop cold because its candidate
set is empty is the `readnext_section_unparseable` defect of 12-07. The
`continue` count cannot tell them apart, so the audit it was asked for cannot
conclude anything on its own.

What distinguishes them is the **chain of loop counts above the `fail()`**, and
that is now an instrument: `_tools/reach-probe.py`. Its answer for today is
**319 `fail()` sites and 0 unreachable** - every check in this file reads at
least one input - and **11 checks that read their full candidate set and have
never matched**, each of which is a clean site rather than a broken check:

```
1113  text_truncated_by_ellipsis      1 -> 126 -> 0
1213  duplicate_id                    1 -> 126 -> 0
2208  site_name_in_link_text          1 -> 126 -> 0
2378  unstyled_class                  1 -> 126 -> 0
2700  relative_date_claim             1 -> 242 -> 0
2764  hyphen_space                    1 -> 368 -> 0
2824  prefix_space                    1 -> 368 -> 0
2935  rendition_space_before_punct    1 -> 368 -> 38546 -> 0
3128  dispatch_not_in_guide           1 -> 126 -> 0
4555  rendition_heading_gap           1 -> 227 -> 0
5161  raw_ampersand                   1 -> 126 -> 0
```

### 3. The probe produced two false findings before it produced a true one

Worth recording in full, because both are the 12-08 caution recurring inside
the instrument written to answer it, in the same week, twice in one afternoon.

**The first version printed the innermost loop count** and reported 12
unreachable checks. Three were opened before the pattern was obvious: all 12
were loops over *matches of a defect*, zero matches meaning a clean site, with
a perfectly warm page loop above them. Classifying on the innermost count
inverts the question.

**The second version walked AST ancestors** and reported exactly one
unreachable check, `rendition_heading_gap`. That check is inside the nested
helper `heading_gap`, and the loop that drives it is the
`for md_path in glob(...)` **outside the `def`**, at the call site. No ancestor
walk will ever find it. The check reads all 227 renditions. The fix is to count
**function entries** as blocks alongside loop iterations, which measures the
call-site loop without having to locate it; this file has fourteen such
helpers, and any probe that stops at a `def` mis-reads every one.

Neither version found item 1. The function-aware probe reports **0
unreachable**, because the exhausted-generator loops look clean by the chain
rule - a warm page loop with a cold loop under it. Item 1 came out of
`--blocks`, the list of blocks never entered, and then only because the
probe's claim was checked against the tree: the probe said `for _value in _in`
never ran, a `grep` said 125 pages carry `inLanguage`, and **the contradiction
was the finding**. The probe did not find the defect. It narrowed the tree to
21 places worth disbelieving.

## Part 2 - What was changed

No page. Four files, all in `_tools/`, plus one scratch artefact.

**`_tools/seo-check.py`**, by `_tools/seo-2026-12-09/01-fix-graph-generator.py`:
`_graph = list(nodes(docs[name]))`, with three lines of comment saying why the
`list()` is load-bearing. Written as an anchored idempotent patch rather than a
rewritten file, for the 11-16 reason: a pass that replaces this file loses what
another pass wrote to it that morning. Re-running the script reports
`already applied` and changes nothing.

**`_tools/reach-probe.py`** is new, and is the pass's main artefact. It asks of
every `fail()` site whether control can reach it, by instrumenting every loop
and function body in the checker's AST in memory and printing the iteration
count of every block enclosing each site, outermost first. It writes nothing
and changes nothing on disk. `--blocks` and `--clean` are the two modes worth
running; `--blocks` is where item 1 came from.

**`_tools/seo-2026-12-09/02-plant-tests.py`** is new: four plants, each
restored in a `finally` with the restore asserted, with a `--checker` argument
so the same plant runs against both today's checker and yesterday's.

**`_tools/README.md`** carries `## reach-probe.py` and three new lessons: audit
the chain and not the innermost count, a check written as a helper is driven
from its call site, and a generator read twice is a check that reads nothing.
The `skip-probe.py` section no longer ends by calling the 92 sites unexamined.

**`_qa_tmp/seo-check-prefix-2026-12-09.py`** is the pre-fix checker, kept only
for the table below.

### Planted both ways, with a control

| plant | pre-fix checker | today's |
|---|---|---|
| **[control]** a 70-character `<title>` | `title_too_long` | `title_too_long` |
| every `inLanguage` says `fr`, `og:locale` says `en_US` | **silent** | `og_locale_claim` |
| two different `inLanguage` values in one graph | **silent** | `og_locale_claim` |
| author by bare `@id` resolving to the wrong name | **silent** | `article_author_claim` |

The control is the part the 12-08 lesson earned. Without an ordinary defect
that both checkers must catch, a pre-fix run that failed to start for any
reason would report all three plants as silent and look exactly like proof.

The third plant also settles what the fix did for line 5446, which is still
cold: **every author on this site carries `name` inline beside its `@id`**, so
the bare-reference branch has no input, and that is a sound exemption rather
than a blind spot. It could not be called sound yesterday, because yesterday
the loop was unreachable whether or not it had input. It is reachable now and
the plant proves it.

One thing the harness should do and does not: **record an external checksum of
the page before planting and verify it after.** Restoration is currently
asserted against the string the same process read a moment earlier, which is
sound but self-referential, and the only outside evidence that this pass left
the tree as it found it is that `git diff` shows the author region unchanged,
three residue greps are empty, and the checker is green. The QA pass's
`arrival.md5` is the right pattern and costs one line.

**The harness tried to report a false SILENT and was caught by an assertion.**
The first version of the author plant matched a single-line spelling of the
author object. This site's JSON-LD is pretty-printed one property per line, so
that half of the plant changed nothing, the author kept its inline name, and
the plant reported SILENT against the fixed checker. It was only visible
because the *other* half of the plant did land, so the harness saw a changed
file and did not warn. Both halves now assert their anchor. A plant that
half-applies is worse than one that does not apply at all: it reports a
finding.

## Part 3 - For you

**0. Two passes overlapped again and the protocol worked, in both
directions.** This pass took the lock at 10:36 against one released by
`seo-2026-12-08`, and moved the `note=` field through
`measuring-no-site-writes-yet`, `writing-checker-only-no-page-writes` and
`report-write-only-site-writes-complete`. Today's publishing run had finished
at 10:31, five minutes earlier.

A QA pass then opened at 10:47, mid-pass, and `_tools/qa-2026-12-09/arrival.txt`
records what it did with the lock:

```
LOCK HELD BY ANOTHER PASS: pass=seo-2026-12-09 status=running
  note=writing-checker-only-no-page-writes
heartbeat moving (mtime 10:48:26), so seo-2026-12-09 is live; this pass takes
  no lock, writes nothing to the tree, measures on a container copy
```

That is the whole 11-25, 11-29 and 12-08 protocol working at once: it read the
`pass=` field rather than the age, it read the **mtime** as the liveness signal
rather than the start time, it read the `note=` field to learn that the tree
was safe to measure and only the checker was moving, and it then waited without
taking anything. It took the lock at 11:04, one minute after this pass released
it at 11:03, and is now running with
`note=applying-apostrophe-normalisation-and-one-invariant`. **Four passes in a
row with no collision, and this is the first one where the waiting pass could
keep working the whole time because the holder's note told it what was safe.**
Write the field; read the field.

**1. Nothing is live, and this is the largest SEO/GEO problem on the site by a
wide margin.** `publish_state` reads **140 reader-facing files not committed,
10 of them never tracked**, against HEAD `7fd1f48` of **2026-12-05**. Four
days. What is sitting uncommitted includes every improvement of the last four
passes: the two `rel="alternate"` links and the `encoding` block that are the
only thing in this site's markup naming `llms.txt` and `llms-full.txt`, the 222
internal links of 12-07, and the **four dispatches published since**, on
12-06, 12-07, 12-08 and 12-09, the newest being Nº 159. Not one of the four is
in HEAD. A crawler visiting blog.dugong.live today sees none of it.

No autonomous run has ever committed or pushed here, by deliberate precedent,
and this one did not either: it would publish 140 files to a live domain in one
irreversible step, which wants a person. **This is the decision to make before
the next pass runs**, because every pass that adds to the backlog makes it
harder to review rather than more valuable.

**2. The `#website` node is still absent from 12 of the 126 rendered pages**,
unchanged from the 12-08 report: `404.html`, both author archives, the question
index and all eight topic guides. The 11 indexable ones assert no membership of
the site as a `WebSite` at all, and they are the pages a crawler reaches first
from the sitemap. Still the largest structural gap in the graph, still wants a
pass of its own, and worth less than nothing until item 1 is resolved.

**3. `inLanguage` is `en` where `og:locale` is `en_US` and `feed.xml` is
`en-us`.** All three agree at the base subtag, which is what the newly-sighted
check compares, so this is a consistency question and not a defect. If a pass
ever wants to make the three identical, `en-US` on 125 pages is the edit, and
it is now guarded by a check that would actually see a mistake in it.

**4. Items 1 to 13 of 12-04, 1 to 6 of 12-05, 0 to 7 of 12-07 and 1 to 3 of
12-08.** By exception, what moved: nothing but the checker. `Organization.sameAs`
resolves nothing, the newsletter form still claims a subscription that never
happened, and the homepage still says 154-plus dispatches published where 113
are. Fifteenth pass for all three. The two New Year failures,
`copyright_year_stale` and `masthead_year_stale`, are **23 days out**, and the
masthead still needs the decision nothing on the site records: whether
`VOL. 04 · 2026` becomes Vol. 05 or Vol. 01 in January. The ticker month
question recurs on 2027-01-01.

## Note for the next run

**The instrument answered its question and the question was slightly wrong.**
"Read the 92 cold skip sites" could not have concluded anything, because a cold
`continue` is ambiguous by construction. The question that works is **what did
this check read**, and for every `fail()` in the file that now has a one-command
answer. Run `reach-probe.py --blocks` and disbelieve each of the 21 entries
against the tree; that is the step that produced today's finding, and it is
cheap now that the list is 21 long instead of 173.

**What is left in the checker is thinner than it was.** Five audits in six days
have closed the glyph, the tag, the skipped page, the declaration flag and the
consumed iterator. The remaining instrument-level question worth an hour is the
one `--clean` raises: 11 checks have read their full candidate set every day
and never matched. Each is either guarding a defect that was fixed, in which
case it is earning its 32 seconds, or no longer matching the markup this site
ships, in which case it is `readnext_section_unparseable` waiting to happen.
A plant against each would say which, and that is eleven plants, not a day.

**But the honest recommendation is that the next pass should not be a checker
pass.** The checker is in good order and guards a tree no reader can see. Item
1 of Part 3 is four days old and growing; everything else in this report is
worth less than resolving it.
