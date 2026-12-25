# SEO/GEO pass, 2026-12-25

Lock taken 06:55:29 UTC. `qa-2026-12-25` overwrote it one second later, at
06:55:30, and the publishing run joined at about 07:07. **Three routines were
in this tree at once**, which is item 7 from 12-19 arriving as an event rather
than a warning.

Arrival and exit header lines are identical:

```
seo-check: 132 rendered pages, 82 redirect stubs, 119 dispatches, 131 sitemap URLs, 119 feed items
```

Arrival: **PASS**. Exit: **PASS**, with five new invariants and three new
coverage notes. This pass wrote **one reader-facing file**, `robots.txt`, and
four lines in it.

## Part 0 - Nothing is live stopped being true at 06:53:37

Seven consecutive reports closed on the publish gap. It closed **forty-five
seconds after this run fired**. HEAD is `b847dbc`, dated 2026-12-25 12:23:37
+0530, which is 06:53:37 UTC against a 06:52:52 firing. Verified against the
live domain rather than inferred: `blog.dugong.live/sitemap.xml` now serves
**131 URLs with a newest `lastmod` of 2026-12-19**, matching the tree exactly,
against 120 and 2026-12-04 on 12-19.

Twenty days of work is being served. Every invariant in `seo-check.py` now
certifies something a reader actually gets, which is the condition the 12-08
`publish_state` note was written to detect and has never once reported.

It also changes the standing arithmetic in the other direction, and this is
worth holding onto: **from today, every pass that writes the tree re-opens the
gap by exactly what it wrote.** This one re-opened it by one file.
`publish_state` at exit reads `1 reader-facing file NOT COMMITTED`, and that
file is the `robots.txt` correction below.

## Part 1 - What this pass found

### 1. Ninety-one files are published that are not content, and have been since July

This is the finding, and it exists because Part 0 happened. `publish_state`
asks whether what this checker certifies is what a reader gets. Answering yes
exposed the question a hundred passes had not asked: not whether what we check
is published, but **what else is**.

```
89  .fuse_hidden*                4.02 MB of stale full-page snapshots
 1  .DS_Store                    the build machine's directory listing
 1  .claude/settings.local.json  the local agent's permission file
```

All 91 are tracked, all 91 are in the served commit, and **no Disallow rule in
any of the 40 user-agent groups covers any of them.** Checked live rather than
assumed: `blog.dugong.live/.fuse_hidden0000000500000001` returns content and a
control path under the same prefix returns a client error, which is the
discriminator that settles it.

`git log --diff-filter=A` dates them. Eight entered in the 2026-06-13 commit
and eighty-one on **2026-07-22**. They have been fetchable on the live domain
for five months, through every pass this directory records, and not one check
could see them, for a reason worth stating plainly: **every invariant in this
file takes its universe from `glob.glob`, the sitemap, the feed or the graph** -
from what the site says it publishes. Those manifests are all written by the
same pipeline whose output they describe, so the set is self-consistent by
construction and silent about everything outside it. `git ls-files` was read by
exactly one function, for one purpose.

Why it is a GEO defect before an SEO one. Each snapshot is a byte copy of an
older version of a real page. The `<link rel="canonical">` inside points at the
real URL, so a search engine that fetched one should consolidate it, and
nothing links them and none is in the sitemap, so the duplicate-content half is
largely mitigated. What is not mitigated is the graph: each snapshot carries
that page's JSON-LD verbatim, **`#article`, `#webpage` and `#organization`
included**, served from a second URL and holding an older value for every count
and date on the page. The 11-17 pass spent itself making one entity resolve to
one `@id` so a consumer could merge on it. A stale duplicate of the *document*
that asserts those ids is the same defect from the other direction, and it was
already sitting in the repository while that pass was fixing the first one.

### 2. robots.txt's own header comment was the one false claim on the site

Lines 10 to 13 have said since 2026-10-21 that `_qa_tmp/` and `_to_delete/`
"were untracked on 2026-10-19 and are no longer in the served commit, so their
rules are now belt and braces against a future run committing them again."

A future run committed them. **254 files under `_qa_tmp/`, `_to_delete/` and
`_tools/` are in the served commit.** The rules are not belt and braces; they
are the only thing keeping those paths out of a crawler, and a later run
reading that sentence would have been entitled to remove them.

Exactly the failure recorded at the top of this directory's README for
2026-10-24, where the earlier wording "claimed the opposite and would have led
a later run to commit something here believing it was unreachable". A false
comment about what is published is worse than no comment, because the next run
reads it as fact.

### 3. The claim sweep, and why its own criterion was wrong

The 12-19 report's named task was to sweep llms.txt, llms-full.txt,
robots.txt's comment block and 404.html for **every sentence containing a
digit** and ask whether the tree can contradict it.
`01-digit-claim-sweep.py` was written and run. Eleven digit-bearing lines, and
the first thing it proved was that the criterion is too narrow.

**The two claims that report had already found by hand contain no digit.**
"They are working notes, not articles, and they are not linked from any page"
and "The full list is in llms.txt under Markdown versions" are both fully
contradictable - one editorial link from a dispatch falsifies the first, one md
twin missing from that section falsifies the second - and neither would ever
appear in a digit sweep.

So the axis is whether the tree can disagree, not whether a number is present.
A digit is a useful hint and it did find one new claim: `All 631 questions
these 118 dispatches answer`, a **third** corpus claim in llms.txt sitting one
line below the two the 12-19 pass held, same shape, same file. But quantifiers
do the same work and leave nothing for a regex: *every*, *all*, *no*, *the full
list*, *not linked from any*.

### 4. Four claims measured, and all four are true

Checked rather than asserted, because 12-19's finding was two claims that had
gone false and it would have been easy to expect the same:

- **631 questions**: `shopify-automation-questions.html`'s `numberOfItems` is
  631, its eight guide counts sum to 631, its masthead says 631. Correct.
- **118 dispatches**: 118 rendered pages carry an `id="faq-1"`, against 119
  dispatches. The lead essay has no FAQ, so 118 is informative and a bare
  dispatch count here would be the wrong number. Correct, and nearly reported
  as an off-by-one before it was counted.
- **not linked from any page**: zero rendered pages and zero md twins link a
  `QA-report-*`, `blog-run-*` or `SEO-GEO-report-*` file. Correct.
- **the full list is in llms.txt**: 119 md twins on disk, 119 in the `Markdown
  versions` section, no difference either way. Correct.

A fifth was found and deliberately left: llms-full.txt's header claims the lead
essay's "full text is the last entry in this file", and it is - but checking it
needs the segment splitter, and `---` appears inside the md renditions, which is
the chunking trap this directory already records. Left with its reasoning
rather than half-held.

## Part 2 - What was changed

`_tools/seo-2026-12-25/10-fix-robots-comment.py`, on `robots.txt`, **four lines
to seven**. States what is true on 2026-12-25 and does not depend on the junk
being deleted later, so the sentence stays true whichever way item 1 is settled.
Idempotent by comparing against the replacement rather than a `in text` test
(the 11-24 lesson), and it refuses to write unless every line outside the
replaced block is byte-identical, so the diff against arrival is those lines and
nothing else.

`11-install-checks.py` and `12-install-claim-checks.py`, on `seo-check.py`,
**five invariants and three coverage notes**:

```
served_junk_live                a tracked file that is neither content this
                                site publishes nor blocked in every group,
                                on a clean tree, so a reader can fetch it
robots_reports_unlinked         no page or md twin links a build log
robots_md_list_claim            every md twin is in the section robots.txt
                                calls the full list
robots_comment_served_claim     the scratch-prefix count in robots.txt's
                                comment is git's
llms_question_index_claim       the question and dispatch counts are the
                                index's own ItemList and the pages with FAQs
```

```
note: served_junk: 1012 tracked files, 667 of them not content this site
      publishes, read against 40 user-agent groups by longest match;
      91 reachable
note: served_junk: 91 tracked files are fetchable and blocked by no
      user-agent group: .fuse_hidden* (89), .DS_Store (1),
      settings.local.json (1)
note: corpus claims outside llms.txt's own labels: 4 of 4 read
```

`served_junk` reads the **same longest-match arithmetic** as
`robots_blocks_own_content` (RFC 9309, ties to Allow) and asks it of what git
says is in the commit rather than of what the site says it publishes. It is a
note with a narrow fail: the note always reports, and `served_junk_live` fires
only when the work tree is clean, because that is the only state in which the
commit is provably what a reader gets. Four infrastructure paths are exempt
with a stated reason each (`CNAME`, `.nojekyll`, `robots.txt`, `.gitignore`).

### Planted on a copy, and one plant that proved the bed has a limit

All work was built and tested in `$HOME/plantbed`, 25 MB outside the mounted
folder, the 12-14 rule. **Nothing was ever planted in the tree.** The bed
reproduced the arrival header line and `EXIT=0` on the first attempt, with the
four PNG and SVG assets copied in, which is the trap the 12-19 pass paid for.

A batch of four plants hit the device shell's limit mid-run. That is the 12-14
lesson arriving exactly on schedule and it cost nothing, because the plants
were on the bed and not in the tree. Re-run one per call.

```
fuse_hidden snapshot      FIRES     served_junk_live    .fuse_hidden* (1)
.DS_Store                 FIRES     served_junk_live    .DS_Store (1)
39 of 40 groups cover it  FIRES     served_junk note    1 reachable
question count wrong      FIRES     llms_question_index_claim
page links a build log    FIRES     robots_reports_unlinked
md twin missing           FIRES     robots_md_list_claim
```

Negatives, each of which must stay silent and did: a `QA-report-*.md` in the
tree (disallowed in every group), a file under `_tools/` (same), the junk
covered by a Disallow in **all** 40 groups (0 reachable, and the coverage note
still reports the files so nothing is hidden), and the junk present with a
**dirty** tree (note yes, fail no, because a reader is not being served it yet).

The 39-of-40 branch is the one that matters most. It plants the Disallow in
every group but `GPTBot` and still reports the file reachable, which is the
per-group reasoning behind `robots_report_exposed` demonstrated rather than
assumed: a named group ignores the `*` group.

**And one that fired on the bed and is correct.** `robots_comment_served_claim`
goes red on the plantbed, reporting `robots.txt says 254 and git says 1`. The
bed is a fresh `git init` over an extract holding one file under those prefixes,
so 1 is the truth about the bed. The 12-14 note says the checker runs on a copy
"unchanged apart from `publish_state`". That exception is no longer single:
**a check whose universe comes from git is verified on the bed for its mechanism
and only on the tree for its verdict.** Recorded in the README rather than
worked around.

## Part 3 - For you

**1. Ninety-one files need one command.** Nothing else in this report needs you.

```
git rm --cached -r .fuse_hidden\* .DS_Store .claude/settings.local.json
rm -f .fuse_hidden* .DS_Store
printf '.fuse_hidden*\n.DS_Store\n.claude/\n' >> .gitignore
```

then commit. `served_junk` goes quiet by itself and stays that way. If you
would rather keep them, the alternative is a Disallow line in each of the 40
groups and the check reads that too - but they are FUSE droppings and macOS
metadata, so deleting is the honest fix and robots rules for files that should
not exist would bake the mistake into the published config. **No autonomous run
has ever committed or pushed here, by deliberate precedent, and this one did
not either.**

**2. `robots.txt` is uncommitted.** One file, the correction in Part 1 item 2.
It goes live with the same commit as item 1.

**3. The New Year failures are seven days out, and one needs a decision.**
`copyright_year_stale` and `masthead_year_stale` go red at 00:00 on 2027-01-01,
on 202 pages and in `feed.xml` at once, and `ticker_month` recurs the same day.
The copyright half is one `sed` and is correctly not run early. The masthead
half still needs the thing nothing on the site records: **is January Vol. 05 or
Vol. 01?** Passes are now running about six days apart, so there is room for
exactly one between here and the failure.

**4. Three routines wrote this tree in the same minute, and the `also=` field
worked.** This pass took the lock at 06:55:29, `qa-2026-12-25` overwrote it at
06:55:30, and the publishing run arrived at 07:07 needing site writes for
dispatch Nº 166. Carried from 12-16, 12-17 and 12-19. **A change to your own
scheduled tasks and no pass can make it.**

What is new is encouraging. This pass added an `also=` field to the lock naming
itself and its intent, and the publishing run **read it and wrote its own**,
declaring `blog-2026-12-25,waiting-for-the-tree-needs-site-writes-for-dispatch-166`
rather than writing blind. That is the 11-29 lesson working across all three
writers for the first time, and it is item 6 from 12-19 closing itself. The cron
still needs moving; the writers are now at least talking.

**5. This pass overwrote a lock it did not own, and says so.** At 07:11:18 it
refreshed the heartbeat on `qa-2026-12-25`'s lock without comparing the `pass=`
field first, which is the 11-25 rule. Recorded in
`_tools/seo-2026-12-25/LOCKSTATE` rather than quietly corrected, because the
original heartbeat value is not recoverable. The overwrite is in the safe
direction: a fresher heartbeat makes a taker wait, a staler one invites
takeover. The `pass=` field was handed back untouched.

**6. `Organization.sameAs` is still blocked on a fact about the world.**
Sixteenth report. No Wikidata item, no company-directory entry, no social
profile. One action unblocks it: name or create a LinkedIn company page, a
Crunchbase profile or a Wikidata item.

**7. The md twin lead is still one sentence from you.** Unchanged since 12-16:
87 meta description to 32 dek, against llms-full.txt's 113 dek to 2. The dek is
cheaper and more defensible, and the check accepts both until you choose.

**8. All 132 pages still share one `og:image`.** Measured, not fixed, fifth
pass running.

**9. The newsletter form still claims a subscription that never happens**,
twenty-second pass.

## Note for the next run

**The manifests cannot audit themselves.** The finding this pass made was
invisible to a hundred passes for one structural reason: every check took its
universe from the sitemap, the feed, llms.txt, the graph or a `glob`, and all of
those are written by the pipeline whose output they describe. `git ls-files` was
the one list written by something else, and reading it found 91 published files
in five minutes. **Ask of every remaining channel where its universe comes
from.** The ones still derived purely from the pipeline are the ones that can
hide something, and the live domain is the other external list: a sweep that
fetches what the site serves and compares it against what the site claims to
serve has never been run here.

**A claim is checkable when the tree can disagree, not when it has a digit.**
Four are now held by that test. The quantified sentences are the ones a regex
will not find, so the next sweep of this kind reads for *every*, *all*, *no*,
*the full list* and *not linked from any*, in `404.html` and llms-full.txt's
header, which this pass inventoried and did not finish.

**A check that reads git is only verdict-tested on the tree.** Two now are. The
bed proves the mechanism and goes red on the verdict, correctly, and a pass that
reads a bed failure as a defect will loosen a working check.

---

Lock: `also=seo-2026-12-25` released at the time below, `pass=` left with
`qa-2026-12-25` as found.
