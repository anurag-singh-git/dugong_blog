# SEO/GEO pass, 2026-12-19

Lock taken 10:34 UTC. The lock on arrival was `seo-2026-12-18`'s, reading
`status=running note=measuring-arrival-no-site-writes-yet` with a heartbeat of
**2026-12-18T17:40:39**, seventeen hours old, so it was taken over without
judgment: the 11-25 rule says the only unsafe reading is a lock under an hour
old.

The publishing run was in the tree on arrival. `index.html` had been written at
**10:31:03**, thirty seconds before this pass looked, and `blog-run-2026-12-19.md`
did not yet exist, so the run was read against the tree rather than against a
status line, which is the 11-24 rule. The tree was then polled and held
byte-identical across **190 seconds** before anything was measured. The run's
report appeared mid-pass, at 10:42, and `index.html`'s mtime is unchanged from
arrival to exit, so that was a report write and **no second writer did a site
write during this pass**.

Arrival and exit header lines are identical:

```
seo-check: 132 rendered pages, 82 redirect stubs, 119 dispatches, 131 sitemap URLs, 119 feed items
```

Arrival: **PASS**, every invariant holds. Exit: **PASS**, every invariant
holds, with four new invariants and two new coverage notes. This pass wrote
**one reader-facing file**, `llms.txt`, and two numbers in it.

## Part 1 - What this pass found

The 12-17 report left this run a named task: it had inventoried the head, the
feed and the sitemap against `seo-check.py`'s own source, and listed three
channels still uninventoried - **robots.txt's directives, the md twins'
metadata keys, and llms.txt's own line labels**. All three were done. Two came
back clean and the third held two defects.

### 1. The md twins' thirteen keys are all read, and one of them only looks unread

Thirteen keys across 119 twins: `Canonical`, `Author`, `Published`, `Updated`,
`Section`, `Word count`, `Dispatch`, `Full headline on page`, `Keywords`,
`Entities`, `Section anchors`, `Publisher`, `Sources`. The membership test
reported two unnamed, `Keywords` and `Updated`, and **both are false alarms of
a kind worth recording separately**, because they fail differently.

`Keywords` reads as unnamed because this file spells it lowercase and matches
it case-insensitively (`_KEYWORD_LINE`, and the `keywords_*` family of 11-29).
That is the substring **under**-reporting that mirrors the over-reporting the
12-17 README note warns about: the test asks whether a literal appears, and a
check that reads the same channel through a case-insensitive pattern answers
no. Confirmed by grep, which is what the note says to do.

`Updated` is on **74 of 119** twins and genuinely appears nowhere in the
checker. It is a sixth rendition of `dateModified`, beside the page's own, the
page node's, the sitemap `lastmod` and `article:modified_time`. It is **not
reported as a gap** and no invariant was written: the 74 are the twins whose
modification date differs from their publication date, so presence is carrying
information rather than drifting, and a check here would have to settle which
of the six renditions is authoritative on a day when none of them disagree.
Recorded so a later pass knows it was looked at and why it was left.

### 2. robots.txt: one directive read for one purpose, one not read at all

Four directives are published. `Disallow` and `Sitemap` are read. **`Allow` is
named nowhere in the checker, and `User-agent` only as the thing the
report-prefix check splits on.**

There is no defect. All **40 groups carry a byte-identical rule set** and every
one ends in `Allow: /`. What there is instead is the 11-19 argument - a
convention worth holding rather than a defect worth reporting - and it is the
most consequential one on this site. The whole GEO architecture rests on an
answer engine being able to fetch `llms.txt`, `llms-full.txt` and the 119 md
twins. The 12-08 pass spent itself giving those renditions `rel="alternate"`
links and graph nodes so a crawler could find them; three passes before it
filled them with entities, section anchors and sources. **One `Disallow: /md/`
typed into one group takes all of that away from one engine, every other
invariant in this file stays green, and the only symptom is citations that stop
appearing in somebody else's product.** Nothing read for that.

### 3. Two counts in llms.txt that the corpus has outgrown

This is the finding. llms.txt's own line labels are `Site`, `Publisher`,
`Topics`, `Full text`, `Per-article Markdown`, `Section anchors`,
`Entity identifiers`, `Source citations` and `Expertise`. Four of the nine are
read. `Topics:`, `Full text:` and `Per-article Markdown:` carry no claim the
tree can contradict. The other two do, and both were wrong:

```
Entity identifiers:  Shopify is <Q7501150> on all 104 pages that name it.
                     129 of the 132 rendered pages name it.

## Authors          Author archive with all 107, newest first.   (Priya Singh)
                     priya-singh.html's own ItemList holds 118.
```

**priya-singh.html states 118 in seven visible places** and in its
`ItemList.numberOfItems`. Her archive gains a card every publishing day and the
`## Authors` block was written once, which is the drift shape this file has
already recorded for READ NEXT (10-21), the tag cloud (10-25), the hero
masthead (10-31) and 404.html's list (11-02): written at publication, never
revisited.

The entity sentence is worse placed than it is wrong. It sits **one line above**
the `Source citations:` paragraph that the 12-05 pass turned into a template
filled from the corpus for exactly this reason, and whose own
`Shopify's Flow manual ... on all 50 pages that cite it` is current today
because of that. The disease was diagnosed and cured in one paragraph and left
standing in the paragraph above it.

### 4. Neither claim is wrong on the live site, and that is the finding's real shape

Checked rather than assumed, because the 12-17 pass's feed defect **was** live
and it would have been easy to claim the same here. It is not the same.

`blog.dugong.live/llms.txt` was fetched during this pass and carries
`on all 104 pages` and `with all 107, newest first`. The live sitemap serves
**120 URLs**, and the tree's 131 URLs hold 12 that are not dispatches, so the
live corpus is **108 dispatches, 107 of them Priya's**. The live claim is
**exactly right against the live tree**. Both numbers were true when they were
committed on 2026-12-05 and have been made false by the eleven dispatches
published since and never committed.

So this is not a defect a reader is being served. It is a defect that **only
publishing would expose**, and it would have shipped silently with the first
commit, in the file an answer engine reads before it reads anything else. It is
the fourteen-day publish gap showing up as a second-order fault rather than as
a count in `publish_state`, and it argues for the invariant more strongly than a
live defect would: the drift accumulates invisibly for as long as the tree sits
uncommitted.

### 5. Two claims that look stale and are deliberately held loose

Nearly reported, and both are correct as designed. `rendition_self_description`,
added by the 12-17 QA pass, already reads the md twins' size bounds and
llms-full.txt's megabyte figure, and it is **tolerant on purpose**: `8 to 36 KB`
against a real 7.70 to 36.01 passes a +/-1 KB slack, and `roughly 2.7 MB`
against a real 2.87 passes a 15% band, because a dispatch a day moves that file
about 1% and a check that goes red on growth gets muted. Left alone. A check
that has been deliberately loosened is not a check that has drifted, and the
difference is in that check's own comment.

## Part 2 - What was changed

`_tools/seo-2026-12-19/10-fix-llms-claims.py`, on `llms.txt`, **two numbers**:
the entity page count 104 to 129 and Priya Singh's archive count 107 to 118.
Both derived from the tree rather than typed. Idempotent by comparing against
the derived value rather than by a `new in text` test, which is the 11-24
lesson; three consecutive runs report `1 entity, 1 author`, then `0 written`,
then `0 written`. It refuses to write unless `llms.txt` with **every digit
masked** is byte-identical before and after, so nothing but a claim number can
have moved, and the diff against the arrival file is two lines.

`_tools/seo-2026-12-19/11-install-checks.py` and `12-install-robots-reach.py`,
on `seo-check.py`, **four invariants and two coverage notes**:

```
llms_entity_page_claim          the Shopify page count is the corpus's
llms_entity_page_claim_missing  and the paragraph still states one
llms_author_archive_claim       an author entry's count is that archive's
                                own ItemList, and a ProfilePage carrying a
                                claim and two ItemLists is refused, not read
robots_blocks_own_content       no user-agent group blocks a path this
                                site publishes
```

```
note: robots.txt: 254 paths this site publishes read against 40 user-agent
      groups by longest match, 0 blocked
note: llms.txt corpus claims: 1 Shopify page count and 1 author archive
      count read against the tree
```

Both claim checks are **exact**, because both are counts and the tree knows
them, which is the 12-17 rule for the three claims already held in this file.
A count is read where it appears and is **not required of every author**:
aanya-rao.html's archive holds one dispatch and her entry names no number,
which is an absence rather than a contradiction, the 11-17 precedent. The
coverage note is what stops a later writer deleting a number to pass, which is
the 12-05 counting rule, and it was tested: with Priya's count removed the note
reads `1 Shopify page count and 0 author archive count` and nothing fails.

`robots_blocks_own_content` reads by **longest match with ties to Allow**,
which is RFC 9309 and what Google and Bing both implement. That arithmetic is
also why the existing report-prefix check is right even though `Allow: /` is
written after the disallows: `/_tools/` is eight characters against one. The
254 paths are the three site-level renditions, the sitemap, every md twin on
disk and every distinct sitemap filename - taken from the tree, not typed into
the check.

### Planted on a copy, every branch, with the negative cases

All work was built and tested in `$HOME/plantbed`, a 25 MB copy **outside the
mounted folder**, the 12-14 rule. **Nothing was ever planted in the tree.**

The bed reproduced the arrival header line *and* `EXIT=0` before anything was
planted - on the second attempt. The first copy came back **FAIL, 527 problems**,
because the `tar` excluded the four PNG and SVG assets and `og_image_meta_dims`
correctly reports that a stated image size cannot be verified against a file
that is not there. A bed that was never green proves nothing, so the cause was
found before any plant ran rather than being read as noise.

Nine branches, run in ones and twos after a batch of three hit the device
shell's 120-second limit - which is the 12-14 lesson arriving on schedule, and
cost nothing precisely because the plants were on the bed. Each was asserted
against the **FAIL category header** (`^  <key> \(`) rather than a bare
substring, because every one of these key names also appears in this file's own
comments (12-08). Each HTML plant was parsed as JSON before the checker ran, so
a malformed plant could not fire a parse failure and be mistaken for a working
check.

```
claim_count_wrong       FIRES    llms_entity_page_claim
claim_absent            FIRES    llms_entity_page_claim_missing
archive_count_wrong     FIRES    llms_author_archive_claim
archive_tree_side       FIRES    llms_author_archive_claim
archive_two_lists       FIRES    llms_author_archive_claim
md_blocked_one_group    FIRES    robots_blocks_own_content   119 paths
llms_blocked_star       FIRES    robots_blocks_own_content     2 paths
whole_site_blocked      FIRES    robots_blocks_own_content   254 paths
longer_allow_wins       FIRES    robots_blocks_own_content     2 paths
```

`archive_tree_side` is the one that matters most of the five: it moves
`priya-singh.html`'s `numberOfItems` and leaves llms.txt alone, which proves the
check reads the tree side and not only the sentence. `longer_allow_wins` plants
`Disallow: /md/` with `Allow: /md/how-to-` beneath it and fires on **exactly the
two twins whose slugs do not start with `how-to-`**, which is the longest-match
arithmetic demonstrated rather than asserted.

Negative cases: the bed is green after every restore, each restore asserted by
sha256, and the post-plant output is **identical** to the pre-plant output for
both patch sets. Aanya Rao's countless entry does not fire. The existing
`Disallow: /_tools/` rules do not fire, on any of the 40 groups.

### A plant that did not fire, and the check was right

`whole_site_blocked` was first planted as `Disallow: /` added to the
PerplexityBot group and **did not fire**. The 12-17 rule says a plant that does
not match has two explanations and to check whether the check matches either,
so that is what was done - and here the boring one was wrong and the check was
right. The group still carried its own `Allow: /`, and `Disallow: /` against
`Allow: /` is a **tie at one character**, which RFC 9309 awards to Allow. A real
crawler is not blocked by that group, so neither is the check.

Re-planted as the shape that actually blocks - `Disallow: /` with that group's
`Allow: /` removed - it fires on all 254 paths. The tie case is kept as a
**negative** branch, `whole_site_tie`, and must stay silent.

The lesson is the 12-17 one with its sign reversed. That morning three plants
failed to match and the check shared their wrong assumption. This morning a
plant failed to match because **the plant modelled a block that is not a
block**, and believing the plant would have meant loosening a correct check
until a non-defect fired. Both cases are resolved the same way: when a plant
does not fire, work out what a real consumer would do with the planted file
before touching either side.

## Part 3 - For you

**1. Nothing is live, and it is now fourteen days.** Seventh consecutive pass to
close on this, and today it stopped being purely a bookkeeping item.
`publish_state` reads **164 reader-facing files not committed, 22 of them never
tracked**, against HEAD `7fd1f48` of **2026-12-05**. Verified against the live
domain this pass: `blog.dugong.live/sitemap.xml` serves **120 URLs with a
newest `lastmod` of 2026-12-04**, against 131 and 2026-12-19 here.
`git rev-list --count origin/main..HEAD` is 0, so nothing is waiting to be
pushed; the work was never committed.

What today adds is that the gap is now **generating** faults rather than only
withholding fixes: both llms.txt counts were true at the 12-05 commit and are
false now, purely because eleven dispatches shipped into an uncommitted tree.
Every day the tree sits uncommitted, more claims in it quietly stop being true,
and the invariants installed today are what will catch the next ones.

No autonomous run has ever committed or pushed here, by deliberate precedent,
and this one did not either.

**2. The md twin lead is still one sentence from you.** Unchanged from 12-16,
reading 87 meta description to 32 dek against llms-full.txt's 113 dek to 2. The
dek is the cheaper and more defensible answer, but it is your call and the check
accepts both until you make it.

**3. `Organization.sameAs` is still blocked on a fact about the world.**
Fifteenth report. No Wikidata item, no company-directory entry and no social
profile for this Dugong exists. One action by you unblocks it: name or create a
LinkedIn company page, a Crunchbase profile or a Wikidata item.

**4. The New Year failures are 13 days out.** `copyright_year_stale` and
`masthead_year_stale` go red at 00:00 on 2027-01-01, on 202 pages and in
`feed.xml` simultaneously, and `ticker_month` recurs the same day. The copyright
half is one `sed` and is deliberately not run early. The masthead half still
needs the decision nothing on the site records: **is January Vol. 05 or
Vol. 01?** Thirteen days is inside the window where a pass could miss it.

**5. All 132 pages still share one `og:image`.** Measured, not fixed, for the
fourth pass running: per-page cards mean generating and checking 132 images
against the stated dimensions, which is a design decision.

**6. The publishing run took the lock on 12-17 and has not since.** Today it
wrote the tree from before 10:31 with no lock entry of its own, against a
seventeen-hour-old `seo-2026-12-18` lock it did not read. The 12-17 report
recorded the run taking the lock for the first time as real progress on an item
asked fourteen times; that was one run, not a change to the pipeline. One line
at the start and end of the run closes it.

**7. Move the Blog QA routine's cron.** Carried from 12-16, 12-17 and today's
publishing run. Three passes that each write the whole tree still start 30 and
15 minutes apart against runs that take 25 to 30 minutes. This pass opened
thirty seconds after the publishing run's last write and spent 190 seconds
waiting to be sure. That is a change to your own scheduled task and no pass can
make it.

**8. The newsletter form still claims a subscription that never happens**,
twenty-first pass.

## Note for the next run

**The channel inventory is finished; the claim inventory is not.** 12-17 did the
head, the feed and the sitemap; today did robots.txt, the md twins' keys and
llms.txt's labels. Every channel this site publishes is now either read by the
checker or recorded as unreadable. What the three passes together suggest is a
different axis: **not which fields are unread, but which sentences state a
number about the corpus.** Four such sentences are now held (the three from
12-17 and today's two) and they were found one at a time, in the same file, by
three different passes. Sweep llms.txt, llms-full.txt, robots.txt's comment
block and the 404 page for every sentence containing a digit and ask of each
whether the tree can contradict it. The comment block at the foot of robots.txt
makes two such claims already - that the report prefixes are "not linked from
any page" and that the md list lives "in llms.txt under Markdown versions" - and
neither is read.

**A deliberately loose check is not a drifted one.** Two of the four claims this
pass measured as stale turned out to be inside `rendition_self_description`'s
tolerance bands, by design, with the reasoning in that check's own comment. The
inventory finds channels; it does not tell you whether a channel is already
covered, and the next step after a hit is always to read the check that
surrounds it.

**When a plant does not fire, model the consumer before touching either side.**
The `Disallow: /` plant looked like a hole in a new check and was in fact RFC
9309 working correctly. One more minute of reading the spec was the difference
between keeping a correct check and loosening it until a non-defect fired.

---

Lock released at 11:04 UTC, `pass=seo-2026-12-19 status=released`.
