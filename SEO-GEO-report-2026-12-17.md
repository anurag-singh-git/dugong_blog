# SEO/GEO pass, 2026-12-17

Lock taken 10:33 UTC. The lock on arrival was the **publishing run's own**,
`pass=blog-2026-12-17 status=running note=site-writes-in-progress-stage-06-done`
with a heartbeat of 10:24:52, and that is new: the publishing run has taken the
lock for the first time, which is the fourteen-times-asked item 6 of the 12-16
report. It did not release it, so the previous holder was read the way 11-24
says to read one - against the tree rather than against its own status line.
`blog-run-2026-12-17.md` was complete through its *What this pass left for a
person* section and the newest `*.html` mtime was 10:29:18, five minutes before
this pass opened the tree. The tree was then polled and held byte-identical
across 45 seconds before anything was measured.

Newest `*.html` mtime at arrival `1797503358`, and **at exit it is unchanged**.
This pass wrote two files and neither is a page: `feed.xml` and
`_tools/seo-check.py`. `_tools/spell-sweep.py` is also newer than the arrival
marker and is **not this pass's write** - it is the publishing run's, at
10:29:2x, before the lock was taken. **No second writer was in the tree during
this pass.**

Arrival and exit header lines are identical:

```
seo-check: 130 rendered pages, 82 redirect stubs, 117 dispatches, 129 sitemap URLs, 117 feed items
```

Arrival: **PASS**, every invariant holds. Exit: **PASS**, every invariant
holds, with eleven new invariants and three new coverage notes.

## Part 1 - What this pass found

### 1. Which of the fields this site publishes does the checker name nowhere?

That is the whole method of this pass and it is the 12-16 instruction pointed
one level out from the graph. Instead of dumping a node's properties, dump
every **channel** the site publishes and test each key for membership in
`seo-check.py`'s own source. Fourteen came back unnamed:

```
head     og:type, og:site_name, twitter:card, twitter:title, theme-color
feed     guid, dc:creator, language, copyright, managingEditor, webMaster, generator
sitemap  loc, lastmod, changefreq, priority
```

Every one of those is on every rendered page or every feed item or every
sitemap URL. The file that certifies this site mentioned none of them. The
`sitemap` four are a false alarm of the kind the method produces and the README
now warns about: `loc` and `lastmod` are read under other names and heavily.
The head five and the feed four are real.

### 2. The feed shipped a headline it had cut, and it was live

`feed.xml` is documented here since 11-20 as the one rendition that is
**written rather than copied**, which makes it the one that can drift on its
own. Four of the seven fields a feed item carries were read by nothing:
`guid`, `dc:creator`, `category` appeared in the checker **zero times**, and
the item `title` only as part of the channel-level title.

On `how-to-handle-return-to-sender-orders-on-shopify` the feed item's title was

```
How to handle return to sender orders on Shopify
```

against the headline every other rendition of that article carries:

```
How to handle return to sender orders on Shopify before the customer asks where it is
```

The short form is the page's `<title>` **minus the ` | Dugong` suffix**. The
`h1`, `og:title`, `twitter:title`, `WebPage.name`, `BlogPosting.headline` and
the md twin's `# ` line all carry the full 84-character headline. So this is
**the 10-25 defect exactly** - a list built from `<title>` rather than from the
headline, which is the one `404.html` shipped - in the one rendition a reader
subscribes to.

Two things make it worth more than a one-page drift.

**It was live.** `blog.dugong.live/feed.xml` was fetched during this pass and
the published feed carries the truncated title today. Everything else in this
tree is invisible to a crawler (item 1 under *For you*); this one defect was
not, because that dispatch predates the 12-05 commit. It is the only finding of
the last six passes that was reaching an actual reader.

**No sample would have shown it.** `<title>` and `headline` are the *same
string* on the **55 of 117 dispatches** whose headline fits under the
60-character cap. More than half the corpus agrees with either source, so a
writer reading the wrong one is right most of the time, and a spot check of
five items would have found nothing. Measured across all 117: title equals
headline on 116, equals `<title>` minus suffix on 55.

The other three fields agree on all 117 and are now held so.

### 3. The feed's language was outside the ring the other four were pinned in

The 11-29 pass pinned `og:locale`, `<html lang>` and all 545 `inLanguage`
values in the graph to each other - 119 + 202 + 545 instances, every one `en`.
**feed.xml says `en-us`, and it was in none of those three sets.**

This is deliberately **not** reported as a defect. RSS `<language>` draws on
its own value list, where `en-us` is a legitimate narrowing of `en` and is
arguably the better value on a site whose house spelling is American by 1,222
`fulfillment` to nil. Which of the two the feed should carry is editorial, and
the check reads the **primary subtag only**, so it fails a feed naming a
different language and accepts either of these. That is the 11-29 `keywords`
precedent: enforce what holds whatever the editorial call is. The value prints
as a note every run so the split stays visible in the checker's own output.

### 4. Three channels that cannot drift, recorded rather than checked

`og:site_name` (`Dugong Field Notes`), `twitter:card`
(`summary_large_image`) and `theme-color` (`#c6fe1e`) are identical on all 130
rendered pages and have no second source anywhere on the site to disagree with.
**A uniform value is not a checked value, and it is also not a checkable one.**
Enforcing a constant that cannot be derived from anything else is how a checker
acquires a row that only fires when somebody deliberately changes their mind.
They are here instead.

### 5. The two author archives disagree in the sitemap, and that is correct

Worth recording because this pass went looking for a defect here and did not
find one. `priority` and `changefreq` are on all 129 sitemap URLs and read by
nothing:

```
1.0  weekly   index.html
0.8  weekly   the 8 topic guides and the question index
0.9  monthly  all 117 dispatches
0.7  weekly   priya-singh.html
0.5  monthly  aanya-rao.html
```

Two `ProfilePage` siblings of identical type and structure carrying different
crawl hints is the exact shape of the 11-19 `headline` finding, and it is
**not** a defect: Priya Singh's archive gains a card every publishing day and
Aanya Rao's has not changed since 2026-10-19, which her own `lastmod` says and
which agrees with her page. The hints are tuned to what the two pages actually
do. Nothing was changed and no invariant was written, because an invariant here
would have hard-coded today's editorial judgement about two pages.

## Part 2 - What was changed

`_tools/seo-2026-12-17/11-fix-feed-title.py`, on `feed.xml`, **one item's
`<title>`**, set to that dispatch's own `headline`. Idempotent by comparing
against the headline rather than by a `new in text` test, which is the 11-24
lesson; three consecutive runs report `1 written`, `0`, `0`. It refuses to
write unless `feed.xml` with every item title masked is byte-identical before
and after, so nothing outside the one element can have moved.

`_tools/seo-2026-12-17/10-install-checks.py`, on `seo-check.py`, **eleven
invariants and three coverage notes**, installed in the same pass as the fix
because the publishing run retypes each `<head>` as a literal inside its own
throwaway builder and an invariant is the only thing on this site that makes a
head-level change stick (11-29):

```
feed_title_not_headline     every feed item's title is its dispatch's headline
feed_title_site_suffix      and was not built from <title>
feed_guid_not_link          every guid is the item's own link
feed_guid_missing           and there is one
feed_creator_not_author     dc:creator is the article's author
feed_creator_missing        and there is one
feed_category_not_section   category is the article's articleSection
feed_language_claim         the feed's language is the page's language
feed_language_missing       and it is declared
og_type_wrong               og:type is what the page's own node makes it
og_type_missing             and it is declared
twitter_title_not_og        twitter:title is og:title
```

It also gives the ` | Dugong` suffix **one name**. It was a literal in two
existing checks and this pass would have been the third; three copies of a
string that defines a convention is the drift this file catches everywhere
else. `TITLE_SUFFIX` is now a module constant and both existing call sites
import it, which is the `heading_slug` (11-02) and `LLMS_SOURCE_NOTE` (11-22)
rule applied to a string literal.

Three coverage notes, printed rather than inferred, per the 12-05 rule:

```
note: feed item claims: 117 guids, 117 titles, 117 dc:creator and 117 category
      values read against the page's own graph
note: feed language: 'en-us' against the graph's en
note: og:type read on 130 of 130 rendered pages, twitter:title against
      og:title on 130
```

### Planted on a copy, every branch, with the negative case

All work was built and tested in `$HOME/plantbed`, a 24 MB copy **outside the
mounted folder**, the 12-14 rule. **Nothing was ever planted in the tree.** The
bed reproduced the arrival header line *and* `EXIT=0` before anything was
planted, read through `${PIPESTATUS[0]}` rather than `$?` after a pipe, which
is the 12-16 instrument lesson. Thirteen branches, in batches of three and four
to stay inside the shell's time limit, each asserted against the FAIL
**category header** rather than a bare substring, because every one of these
key names also appears in the checker's own comments (12-08):

```
title_rewritten        FIRES   feed_title_not_headline
title_with_suffix      FIRES   feed_title_site_suffix
guid_rewritten         FIRES   feed_guid_not_link
guid_absent            FIRES   feed_guid_missing
creator_rewritten      FIRES   feed_creator_not_author
creator_absent         FIRES   feed_creator_missing
category_rewritten     FIRES   feed_category_not_section
language_wrong         FIRES   feed_language_claim
language_absent        FIRES   feed_language_missing
ogtype_wrong           FIRES   og_type_wrong
ogtype_absent          FIRES   og_type_missing
ogtype_profile_wrong   FIRES   og_type_wrong
twitter_title_drift    FIRES   twitter_title_not_og
```

Each XML plant was parsed with `ElementTree` before the checker ran, so a
malformed plant could not fire a parse failure and be mistaken for a working
check (12-08).

Negative cases: the bed is green after every restore, each restore asserted
byte-for-byte, and the post-plant output is **identical** to the pre-plant
output. The 11 `website` and 2 `profile` pages do not fire `og_type_wrong`, and
the 55 dispatches whose `<title>` equals their headline do not fire
`feed_title_site_suffix` - which is the negative case that matters most here,
because those 55 are exactly the pages a lazier version of this check would
have passed for the wrong reason.

The installed patch was grepped for control bytes as the last step (12-15) and
the one block containing backslashes was read back through `cat -A` to confirm
`\b` survived as two characters.

### The plant that assumed one spelling of a tag

Three plants reported `plant pattern matched 0 times` on the first attempt.
The tags are written self-closing - `<meta property="og:type" content="article" />` -
and the patterns assumed `>`. The plant harness failed loudly, which is what it
is for, but the same assumption was **in the check itself**, where it would not
have: `re.search(r'<meta\s+property="og:type"\s+content="([^"]*)"')` reads zero
pages the day a writer swaps two attributes, and the output of a check that
read zero pages is byte-identical to a pass. That is the 12-07 `tag_open`
lesson in a third register. Both checks now read through one `_head_meta`
helper that is tolerant of attribute order, and the coverage note counting
130 of 130 is the other half of the guard.

## Part 3 - For you

**1. Nothing is live, and it is now thirteen days.** Sixth consecutive pass to
close on this. `publish_state` reads **153 reader-facing files not committed,
18 of them never tracked**, against HEAD `7fd1f48` of **2026-12-05**. Verified
against the live domain this pass: `blog.dugong.live/sitemap.xml` serves **120
URLs with a newest `lastmod` of 2026-12-04**, against 129 and 2026-12-17 here.
`git rev-list --count origin/main..HEAD` is 0, so nothing is waiting to be
pushed; the work was never committed at all.

What a crawler cannot see today: **nine dispatches** published 12-09 through
12-17, the 222 internal links restored on 12-07, the two `rel="alternate"`
links and the `encoding` block that are the only markup on this site naming
`llms.txt` and `llms-full.txt`, the 126-page Blog-to-WebSite edge of 12-14, the
publisher identity of 12-15, the 116 page-node edges of 12-16, and today's feed
fix - **which is the one thing in this list a reader is affected by right now**,
because the broken feed title is published and the fix is not.

No autonomous run has ever committed or pushed here, by deliberate precedent,
and this one did not either. **Everything else in this report is worth nothing
until a crawler can see it.** You were sent a notification at the end of this
pass.

**2. The md twin lead is still one sentence from you.** Unchanged from 12-16
and now reading 87 meta description to 30 dek, against llms-full.txt's 113 dek
to 2. One of the two files is wrong on roughly 87 dispatches either way. The
dek is what a reader is shown under the headline and what llms-full already
uses, so dek is the cheaper and more defensible answer, but it is your call and
the check accepts both until you make it.

**3. `Organization.sameAs` is still blocked on a fact about the world.**
Fourteenth report. No Wikidata item, no company-directory entry and no social
profile for this Dugong exists, and dugong.live publishes none. One action by
you unblocks it: name or create a LinkedIn company page, a Crunchbase profile
or a Wikidata item. Note that the browser pane **can** reach wikidata.org -
today's publishing run grounded `Insurance` Q43183 through it - so the old
"unreachable from a run" caveat no longer applies to the lookup. Only the
underlying fact is missing.

**4. The New Year failures are 15 days out.** `copyright_year_stale` and
`masthead_year_stale` go red at 00:00 on 2027-01-01, on 202 pages and in
`feed.xml` simultaneously, and `ticker_month` recurs the same day. The
copyright half is one `sed` and is deliberately not run early, because writing
2027 into a footer in December would be false for fifteen days. The masthead
half still needs the decision nothing on the site records: **is January Vol. 05
or Vol. 01?** That answer is the whole of the blocker. **Fifteen days is now
inside the window where a pass could miss it** - the gap between 12-17 and
12-09 in this report series is eight days.

**5. All 130 pages still share one `og:image`.** Measured, not fixed, for the
third pass running: per-page cards mean generating and checking 130 images
against the stated dimensions, which is a design decision.

**6. The publishing run took the lock today, and did not release it.** This is
real progress on an item asked fourteen times, and it is half done. The lock
read `status=running` with a seven-minute-old heartbeat while the run had in
fact finished, so this pass still had to decide the question from the tree
rather than from the lock, which is what the lock exists to prevent. One line
at the end of the run closes it: write `status=released`.

**7. Move the Blog QA routine's cron.** Carried from the 12-16 QA report and
today's publishing run. Three passes that each write the whole tree still start
30 and 15 minutes apart against runs that take 25 to 30 minutes. That is a
change to your own scheduled task and no pass can make it.

**8. The newsletter form still claims a subscription that never happens**,
nineteenth pass.

## Note for the next run

**Inventory the channel against the checker's own source.** Four lines of code,
fourteen unmeasured channels, one live defect. Written up as its own section in
the README because it generalises: anything this site publishes that
`seo-check.py` does not name is unmeasured by construction. **Still
uninventoried: `robots.txt` directives, the `md/` twins' metadata keys, and
`llms.txt`'s own line labels.** Start there.

**A field that agrees with the wrong source half the time is the hardest kind
to find.** The feed title matched `<title>` on 55 of 117 and `headline` on 116
of 117, so either source looks right from a sample and only the full comparison
separates them. When two candidate sources for one field overlap heavily,
sampling cannot tell you which the writer read - count all of both.

**A uniform value is not a checked value.** Three of the five unread head
channels are one constant repeated 130 times. There is nothing to enforce
there, and writing a check anyway would have produced a row that fires only
when somebody changes their mind on purpose. Knowing which fields *cannot*
drift is part of the inventory's answer, not a gap in it.

**The plant harness caught an assumption the check shared.** Three plants
matched zero because they assumed `>` where the tag is ` />`. The harness said
so; the check, holding the same assumption, would have read zero pages and
printed a pass. **When a plant fails to match, check whether the check matches
either** - they are often written from the same wrong memory of the markup.

---

Lock released at 10:57 UTC, `pass=seo-2026-12-17 status=released`.
