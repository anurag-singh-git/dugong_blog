# -*- coding: utf-8 -*-
"""Content for Dispatch Nº 158, 2026-12-08."""

SLUG = "how-to-catch-shopify-translations-that-go-stale-after-a-product-edit"
DATE = "2026-12-08"
DATE_HUMAN = "DEC 8, 2026"
DATE_CARD = "DEC 8"
RANGE_END = "DEC 08"
ISSUE = 158
MINUTES = 11
TITLE_TAG = "Shopify translations that go stale after an edit | Dugong"
NAME = "How to catch Shopify translations that go stale after a product edit"
H1_HTML = "How to catch Shopify translations that go <em>stale</em> after a product edit"
SHORT_NAME = "the translation still selling last month's product"
GUIDE_SLUG = "shopify-catalog-and-storefront-operations"
GUIDE_NAME = "Shopify catalog and storefront operations"

META_DESC = ("Edit a Shopify product and every translation of it keeps selling the old text. "
             "Auto-sync is weekly and off by default. The AI playbook that catches them.")

DEK = ("A missing translation shows the wrong language and somebody reports it the same "
       "day. An outdated one shows the right language and the wrong facts, and nobody "
       "reports it at all.")

ABSTRACT = ("Shopify marks a translation Outdated the moment you edit the default-language "
            "content behind it, and then serves that outdated translation to customers "
            "anyway. Only a translation that does not exist falls back to your default "
            "language, so the page that reads perfectly is the one quietly selling last "
            "month's product.")

KEYWORDS = ("shopify translations not updating, shopify outdated translations, "
            "translate and adapt not updating after edit, "
            "shopify translation out of date after product edit, "
            "shopify auto-sync translations weekly, translatableresource outdated filter, "
            "shopify translation digest, shopify multilingual product edit, "
            "find outdated translations shopify, shopify translated storefront stale")

ENTITIES = [
    ("Shopify", "Q7501150", "https://en.wikipedia.org/wiki/Shopify"),
    ("Internationalization and localization", "Q41271",
     "https://en.wikipedia.org/wiki/Internationalization_and_localization"),
    ("Machine translation", "Q79798", "https://en.wikipedia.org/wiki/Machine_translation"),
    ("Business process automation", "Q5001911",
     "https://en.wikipedia.org/wiki/Business_process_automation"),
]

CITATIONS = [
    ("Shopify Help Center | Translating your store content",
     "https://help.shopify.com/en/manual/international/languages"),
    ("Shopify Help Center | Managing languages",
     "https://help.shopify.com/en/manual/international/languages/manage-languages"),
    ("Shopify Help Center | Translating content automatically",
     "https://help.shopify.com/en/manual/international/languages/translate-adapt-app/automatic-translation"),
    ("Shopify Help Center | Translating content manually",
     "https://help.shopify.com/en/manual/international/languages/translate-adapt-app/manual-translation"),
    ("Shopify Help Center | Translating content with CSV files",
     "https://help.shopify.com/en/manual/international/languages/csv-translations"),
    ("Shopify Help Center | Triggers in Shopify Flow",
     "https://help.shopify.com/en/manual/shopify-flow/reference/triggers"),
    ("Shopify Help Center | Actions in Shopify Flow",
     "https://help.shopify.com/en/manual/shopify-flow/reference/actions"),
    ("Shopify Changelog | Translate and Adapt US/CAN update, auto-sync translations for up to 8 languages",
     "https://changelog.shopify.com/posts/translate-adapt-us-can-update-auto-sync-translations-for-up-to-8-languages"),
    ("Shopify.dev | Translation object, Admin GraphQL API",
     "https://shopify.dev/docs/api/admin-graphql/latest/objects/Translation"),
    ("Shopify.dev | TranslatableResource object, Admin GraphQL API",
     "https://shopify.dev/docs/api/admin-graphql/latest/objects/TranslatableResource"),
    ("Shopify.dev | TranslatableContent object, Admin GraphQL API",
     "https://shopify.dev/docs/api/admin-graphql/latest/objects/TranslatableContent"),
    ("Shopify.dev | translationsRegister mutation, Admin GraphQL API",
     "https://shopify.dev/docs/api/admin-graphql/latest/mutations/translationsRegister"),
    ("Shopify Community | Translate and Adapt can now keep your translations updated on its own, but it is off by default",
     "https://community.shopify.com/t/translate-adapt-can-now-keep-your-translations-updated-on-its-own-but-its-off-by-default/729693"),
    ("Shopify Community | Update translations dynamically",
     "https://community.shopify.com/t/update-translations-dynamically/591138"),
    ("Shopify Developer Community | Outdated key on translations does not work",
     "https://community.shopify.dev/t/oudated-key-on-translations-does-not-work/37605"),
]

OPENERS = [
    "At eleven in the morning you fix a product. The lead time goes from two to three "
    "days up to five to seven, because the supplier slipped, and you change the line in "
    "the description that promised the old one. Your English page is correct a second "
    "later.",

    "Your German, French and Spanish pages keep promising two to three days. They will "
    "keep promising it until something translates that paragraph again, and nothing is "
    "scheduled to do that. No banner appears on the product. No email arrives. The only "
    "mark anywhere is the word Outdated on a row inside an app you last opened when you "
    "added the language.",

    "This is the failure mode that no amount of care catches, because the page looks "
    "finished. A translation that is missing fails loudly: a German shopper sees English "
    "and emails you about it that afternoon. A translation that is stale fails silently, "
    "in fluent German, and keeps converting at the old promise for as long as nobody "
    "thinks to read it.",
]

SHORT_ANSWER = [
    "Shopify does track this. Every translation carries a status, and Shopify defines it "
    "plainly: Outdated means the content in the default language has been updated, but "
    "the translations don't reflect any updates. What Shopify does not do is act on it. "
    "A translation that exists is served to customers whether it is outdated or not, and "
    "the fallback only helps you in the other case, because when a translation doesn't "
    "exist, the store shows the default language. Missing is visible. Stale is not.",

    "The feature that closes the gap shipped on 27 October 2026 for merchants in the "
    "United States and Canada, and it closes it weekly rather than immediately. Auto-sync "
    "is off by default, and you turn it on for each language individually. Once on, "
    "content is translated on the same day and time each week, and turning it on does not "
    "translate anything there and then: the first run is at the next weekly slot, up to a "
    "week later. It raised the automatic language limit from two to eight. And it leaves "
    "alone the translations you care most about, because it doesn't change any "
    "translations that you added or edited manually.",

    "So the working answer is to watch the source content rather than the schedule. Find "
    "the stale rows two ways: export them from Settings and then Languages, where the "
    "export options are All content, Metafields, Outdated and Untranslated content, or "
    "query them through the Admin API, where a resource's translations take an outdated "
    "argument that filters by outdated translations. Then triage by what the edit changed. "
    "A price, a lead time, a compatibility line or a policy clause is worth fixing today. "
    "A reordered sentence is not, and re-translating everything to be safe is how a "
    "careful human translation gets overwritten by a machine.",
]

SECTIONS = [
 {"h": "Why an outdated translation is worse than a missing one",
  "blocks": [
   ("p", "Start with the fallback, because it is the thing that makes stale translations "
         "invisible. Shopify's own description of a translated storefront is that when a "
         "translation doesn't exist, the store shows the default language. That is a good "
         "default and it does exactly one useful thing: it guarantees the page says "
         "something true. A customer in Berlin lands on a product with no German "
         "description, reads English, finds it odd, and tells you."),
   ("p", "Now take the same product and give it a German description written in March. In "
         "April you change the English. The German translation still exists, so nothing "
         "falls back. The page loads in German, reads naturally, keeps its hreflang tags "
         "and its ranking, and sells the March product at the March promise. Every signal "
         "you would normally use to spot a broken page is healthy. The only thing wrong is "
         "the content, and content is the one thing no monitor watches."),
   ("p", "Which edits actually hurt is worth being concrete about, because it decides where "
         "you spend attention. A lead time or a delivery promise in body copy is the "
         "classic one, since it becomes a service failure in another country two weeks "
         "later. A price quoted inside a description rather than in the price field is "
         "worse, because the customer reads one number and is charged another. Then "
         "materials, allergens, compatibility, voltage, sizing, warranty length, and "
         "anything you added after a complaint, which is to say the lines that exist "
         "precisely because getting them wrong once already cost you something."),
   ("p", "And there is a category Shopify will not help with at all. Legal policies can't "
         "be translated automatically, so refund, shipping, privacy and terms text has to "
         "be translated by hand, which also means it goes stale by hand. The page nobody "
         "reads until a dispute is the page most likely to be a year out of date in every "
         "language but one."),
  ]},

 {"h": "What Shopify tracks, and exactly where it stops",
  "blocks": [
   ("p", "The status exists and it is honest. Shopify marks a translation Outdated when the "
         "content in the default language has been updated but the translation does not "
         "reflect it, and it does the same after a theme update, where translations for "
         "changed content are marked as outdated so you can review them. The flag is "
         "right. The problem is everything the flag does not come with."),
   ("p", "There is no filter in the admin that lists outdated translations across your "
         "catalog, no count on the product page, and no notification when a save makes one. "
         "The Translate and Adapt app lets you search and filter across resources within "
         "the app and select a filter option to choose a specific resource, which helps you "
         "walk to a product you already suspect and does nothing to tell you which products "
         "to suspect."),
   ("p", "The one place the whole list is available is the CSV export. In Settings and then "
         "Languages you can export a file that contains the current list of translations "
         "for the languages that you select, one language or all languages, and the export "
         "options are All content, Metafields, Outdated and Untranslated content. Choose "
         "Outdated and you get exactly the rows this article is about. The file is emailed "
         "to you, which tells you what kind of tool it is: a point-in-time report you "
         "request, not a queue that fills up on its own."),
   ("p", "The columns are Type, Identification, Field, Locale, Market, Status, Default "
         "content and Translated content, and you add translations only to the Translated "
         "content column. Two sentences in that same documentation are worth taping to the "
         "monitor. If the field isn't in the Translations CSV, then it isn't translatable, "
         "which is the fastest way to settle an argument about whether some theme string "
         "can be localized. And tags can't be translated, which surprises every store that "
         "built navigation or filtering on tags."),
  ]},

 {"h": "Auto-sync is real, it is weekly, and it is off",
  "blocks": [
   ("p", "On 27 October 2026 Shopify shipped the feature merchants had been asking for. "
         "Translate and Adapt can now keep translations up to date on its own, the "
         "automatic language limit went from two to eight, and the old Auto-translate "
         "button became Translate now for an immediate one-off run. It is a genuine "
         "improvement and most stores should turn it on. It is also narrower than the "
         "announcement sounds, in five specific ways."),
   ("p", "First, it is off until you go and switch it on, per language. Shopify's "
         "documentation says auto-sync is off by default, and you turn it on for each "
         "language individually, so a store with five languages has five switches and a "
         "very good chance that two of them are off. Second, it is weekly: content is "
         "translated on the same day and time each week. Third, turning it on does not "
         "translate anything immediately, the first run happens at the next weekly time, "
         "up to a week later, and for an unpublished language the first run waits until "
         "after the language is published."),
   ("p", "Fourth, and this is the one that catches careful stores, it doesn't change any "
         "translations that you added or edited manually. Read that as a promise, which is "
         "how it is meant, and it is a good one: nobody wants a machine overwriting a "
         "translator's work. Read it as an operational fact and it says that the pages you "
         "invested in, the hero products whose German copy a native speaker rewrote, are "
         "the exact pages auto-sync will never refresh. The reward for doing it properly is "
         "a translation that stays outdated indefinitely."),
   ("p", "Fifth, the coverage has holes you have to work by hand. For some theme content, "
         "such as default text, only missing translations are added and existing ones "
         "aren't updated. Automatic translation doesn't include URL handles, so every "
         "translated handle is typed by a person, and a handle you translated once stays "
         "attached to a product whose title has since changed. Legal policies are out, as "
         "above. And the eight-language allowance has teeth: once a language is translated "
         "automatically it can't be switched to a different language, removing a language "
         "doesn't reset the limit, and beyond eight you are on manual translation or a "
         "third-party app."),
   ("p", "The reaction on the Shopify Community thread that announced it, on 7 December "
         "2026, went straight to the same two points. One merchant noted that because the "
         "sync only runs once a week, launching a new collection or editing a seasonal "
         "product title midweek leaves the old text up until the next cycle. Another put "
         "the manual-translation case bluntly: those stay outdated forever, since auto-sync "
         "will not touch them."),
  ]},

 {"h": "What this looks like when a merchant hits it",
  "blocks": [
   ("p", "On 6 March 2026 a merchant described the mechanism without naming it. They push "
         "delivery times into a variant metafield from an outside tool. The default-language "
         "value updates correctly every time. The translation, in their words, gets stuck on "
         "the previous value, and is never overwritten. The reply explained why: Translate "
         "and Adapt stores translations separately once they are created, so writing the "
         "default value through an API changes the default value and nothing else."),
   ("p", "That is the whole bug class in one sentence. A translation is not a view of your "
         "content, it is a separate record that was once attached to a specific version of "
         "your content. Change the content and the record does not move. It just stops "
         "being about anything that exists."),
   ("p", "The second shape it takes is a translation that is correct in the app and wrong on "
         "the page. A merchant in April 2024 edited a metafield translation, saw the new "
         "text in Translate and Adapt, and watched the storefront keep rendering the old "
         "one, which turned out to be a manual override sitting in a theme section and "
         "winning. The lesson that survives is procedural: the app is not the storefront, "
         "and the only place to confirm a translation is the published locale URL."),
  ]},

 {"h": "The digest is the thing worth watching",
  "blocks": [
   ("p", "The Admin API models this properly, which is lucky, because that is where you "
         "have to build. Every translatable field exposes a digest, described as a hash "
         "digest representation of the content value, and registering a translation "
         "requires you to pass that digest back: translationsRegister takes a "
         "translatableContentDigest per translation, and for metafields the digest comes "
         "from the metafield's compareDigest field. In other words a translation is "
         "explicitly bound to the version of the source it was written against."),
   ("p", "Which is why the flag exists and what it means. Translation.outdated is "
         "documented as whether the original content has changed since this translation was "
         "updated, and the useful part is that you can filter on it: a TranslatableResource "
         "exposes translations with a locale argument, an optional marketId, and an outdated "
         "argument that filters by outdated translations. One query with "
         "<code>outdated: true</code> gives you the list the admin will not show you, per "
         "locale and per market, with the <code>read_translations</code> scope."),
   ("p", "Keep the digest anyway, and not only the flag. Between 12 and 21 September 2026 a "
         "developer reported that after a translatable value changed, the digest changed "
         "and the related translations still came back with <code>outdated: false</code>. "
         "Shopify reproduced it, confirmed it, and shipped a fix, which the reporter "
         "verified on 3 October 2026. The interesting part is not the bug, which is closed. "
         "It is the workaround Shopify's own developer advocate suggested while it was "
         "open: store the digest you translated against and compare it yourself on read. "
         "That check does not depend on anybody's flag being correct, it costs one string "
         "per field, and it is the difference between trusting a status and computing one."),
  ]},

 {"h": "Flow can see the edit and can do nothing about it",
  "blocks": [
   ("p", "The obvious instinct is to wire this in Shopify Flow, and Flow gets you halfway "
         "and then stops cold. The trigger side is fine: of the 84 Shopify-built triggers, "
         "Product updated and Product status updated are both there, so the event you want "
         "to react to is available and free."),
   ("p", "The action side is empty. There is no translation trigger anywhere in the "
         "reference, and none of the 111 Flow actions reads, writes, flags or "
         "re-requests a translation. Flow can tell you a product changed. It cannot tell "
         "you which of its six translations that invalidated, cannot queue them, and cannot "
         "fix one. The most it can do inside Shopify is tag the product and send you an "
         "email, which is a to-do list that grows faster than anybody works it."),
   ("p", "So the work has to happen outside Flow, reading the digests, deciding what the "
         "edit meant, and writing translations back. That is not a big system. It is a "
         "listener, a stored hash per field per locale, and a judgment call, and only one "
         "of those three is hard."),
  ]},
]

PLAYBOOK_TRIGGER = ["On every edit to translatable content,",
                    "in every language that already has a translation of it"]

PLAYBOOK_STEPS = [
    ("List", "List every field that already has a translation",
     ["List every field that", "already has a translation"],
     "Export All content for all languages, or walk translatableResources, and write down "
     "what is actually translated per locale: titles, descriptions, options, metafields, "
     "theme strings, policies, handles. Most stores find a long tail nobody remembers "
     "creating, and you cannot watch a field you do not know exists."),

    ("Watch", "Watch the source value, not the weekly clock",
     ["Watch the source value,", "not the weekly clock"],
     "Store the digest of each source field at the moment its translation was written. On "
     "every product update, compare. This is a few hundred bytes per product and it turns a "
     "weekly sweep into an event, which matters because the gap you are closing is the "
     "stretch between an edit and the next sync, and that is where every stale page lives."),

    ("Rank", "Rank the stale by what the edit actually changed",
     ["Rank the stale by what", "the edit actually changed"],
     "Not every change is worth a translation. A lead time, a price inside body copy, an "
     "allergen, a compatibility note, a warranty term or a policy clause goes to the front "
     "of the queue. A reworded sentence or a tidied list goes to the back. Blind "
     "re-translation of everything spends your eight automatic languages on noise and "
     "overwrites good copy with adequate copy."),

    ("Protect", "Protect the translations a person wrote by hand",
     ["Protect the translations", "a person wrote by hand"],
     "Auto-sync will never touch them, which protects them and strands them. Mark them, so "
     "the stale ones route to a human queue instead of a machine one, and so nobody later "
     "solves the backlog by running Translate now across the catalog and quietly deleting a "
     "translator's year of work."),

    ("Translate", "Translate the change, not the whole document",
     ["Translate the change, not", "the whole document"],
     "When one paragraph of a description moved, translate that paragraph and leave the rest "
     "of the human wording intact. Register it with the current digest so the record comes "
     "back clean rather than instantly outdated again, and keep the existing translation as "
     "the style reference the new sentence has to match."),

    ("Cover", "Cover the handles, metafields and policies by hand",
     ["Cover the handles, metafields", "and policies by hand"],
     "These are the three that no automation covers. Automatic translation doesn't include "
     "URL handles, legal policies can't be translated automatically, and metafield "
     "translations are the ones merchants most often report stuck on a previous value. Put "
     "them on a named list with an owner, because they will not appear in any sync report."),

    ("Verify", "Verify it on the live locale page, not in the app",
     ["Verify it on the live locale", "page, not in the app"],
     "Fetch the published URL for each locale and check the string you just changed is on "
     "the page. Two of the merchant reports behind this dispatch were cases where the app "
     "showed the new translation and the storefront showed the old one. The app is a "
     "database. The page is the product."),
]

AI_SECTION = {"h": "Where AI earns its place",
  "blocks": [
   ("p", "The translating is the part that is already solved. Shopify gives away machine "
         "translation in eight languages and it is good enough for the long tail of a "
         "catalog. Nothing in this problem is waiting on better translation."),
   ("p", "What is unsolved is the judgment in the middle, and it is a reading problem, which "
         "is why a rules engine has never been able to take it. A digest tells you a field "
         "changed. It cannot tell you that one edit moved a delivery promise from two days "
         "to seven and another removed a stray space. Both flip the same flag. A model reads "
         "the old value and the new one and says which of the two a buyer in another country "
         "will act on, which is the difference between a queue of nine real items and a "
         "queue of four hundred."),
   ("p", "The second thing it does is write a change rather than a document. Re-translating "
         "a description from scratch is the move that loses you the human version, and the "
         "reason it keeps happening is that patching one paragraph in a voice somebody else "
         "established is genuinely harder than starting over. A model that is handed the "
         "existing translation, the old source and the new source can edit in place and "
         "keep the voice, which is what makes it safe to run on a page you were previously "
         "too protective of to touch."),
   ("p", "The third is routing. A materials line can go out automatically. A refund clause "
         "cannot, and neither can a claim that carries a legal or safety weight in the "
         "market it is going to. Sorting those apart is a reading task too, and getting it "
         "right is what lets the rest of the queue move without a meeting."),
   ("p", "Two limits worth stating. Legal and policy text gets a named human approver, every "
         "time, because Shopify will not auto-translate it and neither should you. And "
         "anything with write access registers against the current digest and keeps a log of "
         "the before and after per field per locale, because the whole point of this exercise "
         "is that nobody noticed the last change either."),
  ]}

CLOSING = {"h": "Do this before your next product edit",
  "blocks": [
   ("p", "Three things, about twenty minutes, nothing to install."),
   ("p", "Go to Settings and then Languages, pick your biggest non-default language, and "
         "export Outdated. The row count is the number most stores get wrong, usually by a "
         "factor, and the Default content and Translated content columns sitting side by "
         "side make the problem obvious in a way no status badge does."),
   ("p", "Then open your five best sellers on their published locale URLs, not in the app, "
         "and read the price line and the shipping line in each language. If you find one "
         "that is out of date, note when you last edited that product, because that date is "
         "how long it has been selling the old promise."),
   ("p", "Last, check whether auto-sync is on for each language, one switch at a time, and "
         "decide deliberately what you expect it to cover. It is weekly, it starts up to a "
         "week after you turn it on, it skips URL handles and legal policies, and it will "
         "never touch a translation a person wrote. Everything it does not cover is now your "
         "list, and a list you know about is a different thing from a storefront you assumed "
         "was fine."),
  ]}

READING_CALLOUT = {
  "lead": "Two companion pieces if this one landed:",
  "links": [
    ("how-to-generate-shopify-product-descriptions-with-ai.html",
     "the product descriptions you will never finish writing",
     "on the copy that creates all of this work in the first place, and"),
    ("how-to-bulk-edit-meta-descriptions-on-shopify.html",
     "the meta description you write one at a time",
     "on the same chore at the snippet level, where the stale version is the one Google shows."),
  ]}

RELATED = [
    ("how-to-generate-shopify-product-descriptions-with-ai.html", "research", 9,
     "How to generate Shopify product descriptions with AI",
     "Shopify Magic writes one product description at a time from keywords you type, so a real catalog never gets done. The AI playbook that writes the whole catalog.",
     "JUN&nbsp;19"),
    ("how-to-bulk-edit-meta-descriptions-on-shopify.html", "research", 9,
     "How to bulk edit meta descriptions on Shopify",
     "Shopify bulk edits meta descriptions only by making them identical, so unique ones get written one at a time or left blank. The AI playbook that fixes it.",
     "JUN&nbsp;17"),
    ("how-to-bulk-edit-variant-metafields-on-shopify.html", "research", 9,
     "How to bulk edit variant metafields on Shopify",
     "Shopify's product CSV skips variant metafields and Flow cannot backfill them, so they get typed one variant at a time. The AI playbook that fills them in bulk.",
     "OCT&nbsp;21"),
]

FAQ = [
 ("Why do my Shopify translations still show the old text after I edit a product?",
  "Because a translation is a separate record, not a live view of your content. When you "
  "edit the default-language value, Shopify marks the translation Outdated, which it "
  "defines as the content in the default language has been updated but the translations "
  "don't reflect any updates, and then keeps serving that translation to customers. The "
  "fallback to your default language only applies when a translation doesn't exist, so an "
  "outdated translation is served in preference to the correct default text. A merchant "
  "pushing delivery times into a variant metafield described the same thing on 6 March "
  "2026: the default value updated and the translation got stuck on the previous value, "
  "because Translate and Adapt stores translations separately once they are created."),

 ("How do I find outdated translations on Shopify?",
  "Two routes, and the admin is not one of them. In Settings and then Languages, export "
  "your translations and choose the Outdated option, which returns exactly the rows that "
  "are out of date against your default language, for one language or all languages, with "
  "columns for Type, Identification, Field, Locale, Market, Status, Default content and "
  "Translated content. The file is emailed to you. Through the Admin API, a "
  "TranslatableResource exposes translations with a locale argument and an outdated "
  "argument that filters by outdated translations, which also accepts a marketId, so you "
  "can pull the list per locale and per market on a schedule with the read_translations "
  "scope. There is no filter, count or notification for this inside the admin itself."),

 ("Does Translate and Adapt auto-sync keep translations up to date automatically?",
  "Partly, and on a weekly cycle. Auto-sync shipped on 27 October 2026 for merchants in "
  "the United States and Canada and raised the automatic language limit from two to eight. "
  "Shopify states that auto-sync is off by default, and you turn it on for each language "
  "individually, that content is then translated on the same day and time each week, and "
  "that turning it on does not translate immediately because the first run happens at the "
  "next weekly time, up to a week later. For an unpublished language the first run waits "
  "until the language is published. Clicking Translate now gets you an immediate one-off "
  "pass. So an edit made midweek is live in the wrong language until the next cycle, which "
  "is the point several merchants raised in the Community thread on 7 December 2026."),

 ("Will auto-sync overwrite the translations I wrote myself?",
  "No, and that is both the reassurance and the catch. Shopify's documentation says "
  "automatic translation doesn't change any translations that you added or edited manually, "
  "and the changelog says translations you wrote manually are never overwritten. Your "
  "translator's work is safe. It is also never refreshed, so your most carefully localized "
  "pages are the ones that will stay outdated indefinitely unless a person updates them. "
  "Coverage has three other gaps worth planning around: for some theme content such as "
  "default text only missing translations are added and existing ones aren't updated, "
  "automatic translation doesn't include URL handles, and legal policies can't be "
  "translated automatically at all."),

 ("Can Shopify Flow trigger when a translation goes out of date?",
  "No. Of the 84 Shopify-built triggers there is no translation or localization trigger of "
  "any kind, and none of the 111 Flow actions reads, writes or flags a "
  "translation. What Flow does have is Product updated and Product status updated, so it "
  "can see the edit that invalidated a translation and then do nothing useful with it "
  "beyond tagging the product or emailing you. The comparison and the fix have to happen "
  "outside Flow, against the Admin API, which is where the outdated filter and the content "
  "digests live."),

 ("Can AI decide which stale translations actually matter?",
  "That is the part worth automating, because the translating is already commodity and the "
  "triage never has been. A digest tells you a field changed and cannot tell you whether "
  "the change was a delivery promise moving from two days to seven or a stray space being "
  "removed, and both flip the same flag. A model reads the old and new source values and "
  "says which edits a buyer in another market will act on, patches the affected paragraph "
  "inside the existing human translation instead of regenerating the whole description, and "
  "routes anything legal, medical or safety-related to a named approver. Two rules stay "
  "with people: policy and compliance text gets human sign-off, since Shopify will not "
  "auto-translate it either, and anything with write access registers against the current "
  "digest and logs the before and after per field per locale."),
]

# One-line summary, used verbatim in the feed description and the llms.txt
# "Articles" list, so the two renditions cannot drift.
SUMMARY = (
 "Edit a Shopify product and every translation of that content is instantly out of date, "
 "and Shopify keeps serving it. Shopify marks the translation Outdated, which it defines "
 "as the content in the default language has been updated but the translations don't "
 "reflect any updates, and the storefront fallback does not rescue you, because when a "
 "translation doesn't exist, the store shows the default language: a missing translation "
 "is loud and a stale one is silent, fluent and still converting at last month's promise. "
 "Auto-sync, shipped 27 October 2026 for the United States and Canada and raising the "
 "automatic language limit from two to eight, narrows the window rather than closing it: "
 "it is off by default and turned on for each language individually, content is translated "
 "on the same day and time each week, the first run happens at the next weekly time up to "
 "a week after you enable it and waits for an unpublished language to be published, and it "
 "doesn't change any translations that you added or edited manually, so the pages a human "
 "translator rewrote are the pages that stay outdated indefinitely. Coverage also skips "
 "URL handles, adds only missing translations for some theme default text, and excludes "
 "legal policies entirely, while tags can't be translated at all and anything absent from "
 "the Translations CSV isn't translatable. The admin offers no outdated filter, no count "
 "and no notification: the whole list comes either from the Settings and Languages export, "
 "whose options are All content, Metafields, Outdated and Untranslated content and whose "
 "file is emailed to you, or from the Admin API, where a TranslatableResource exposes "
 "translations with a locale argument, an optional marketId and an outdated argument that "
 "filters by outdated translations. Underneath it all sits the digest, a hash digest "
 "representation of the content value that translationsRegister requires back as "
 "translatableContentDigest, which is why Translation.outdated means whether the original "
 "content has changed since this translation was updated, and why a developer advocate's "
 "advice during a September 2026 defect, store the digest and compare it yourself on read, "
 "is still the sturdier check. Shopify Flow cannot help: Product updated and Product "
 "status updated exist among the 84 triggers, no translation trigger does, and none of the "
 "111 actions touches a translation. The Dugong playbook lists what is genuinely "
 "translated per locale, watches the source digest rather than the weekly clock, ranks the "
 "stale rows by whether the edit changed a fact a buyer acts on, protects hand-written "
 "translations from a blanket re-run, translates the changed paragraph instead of "
 "regenerating the document, keeps handles, metafields and policies on a named human list, "
 "and verifies every fix on the published locale URL rather than in the app. By Priya "
 "Singh, 2026-12-08."
)
