# -*- coding: utf-8 -*-
"""Content for Dispatch Nº 166, 2026-12-25."""

SLUG = "how-to-catch-shopify-products-active-but-not-showing-on-your-store"
DATE = "2026-12-25"
DATE_HUMAN = "DEC 25, 2026"
DATE_CARD = "DEC 25"
RANGE_END = "DEC 25"
ISSUE = 166
MINUTES = 11
TITLE_TAG = "Catch Shopify products not showing on your store | Dugong"
NAME = ("How to catch Shopify products that are active but not showing on your "
        "store")
H1_HTML = ("How to catch Shopify products that are active but <em>not showing on "
           "your store</em>")
SHORT_NAME = "the product that quietly left your store"
GUIDE_SLUG = "shopify-catalog-and-storefront-operations"
GUIDE_NAME = "Shopify catalog and storefront operations"

META_DESC = ("A product can be active, in stock and still invisible. Status, channel "
             "and variant are three separate switches. The AI playbook that catches "
             "the one that flipped.")

DEK = ("Active is not the same as published, and published is not the same as "
       "visible. Shopify gives you three switches per product and a report on none "
       "of them, so a product can leave your store and take its revenue with it "
       "without anything changing color in the admin.")

ABSTRACT = ("Product status, sales channel publication and variant publication are "
            "three independent gates in Shopify, and a product has to clear all "
            "three to appear on your store. Nothing notifies you when one of them "
            "closes: Flow has actions to publish and unpublish but no trigger for a "
            "publication change, and the store activity log only began recording in "
            "October 2026.")

KEYWORDS = ("shopify product not showing on online store, shopify active product not "
            "showing, shopify product not published to online store, shopify products "
            "disappeared from store, shopify sales channel publishing, shopify variant "
            "not showing, shopify product availability audit, shopify publication api, "
            "shopify unpublished products report, shopify catalog automation")

ENTITIES = [
    ("Shopify", "Q7501150", "https://en.wikipedia.org/wiki/Shopify"),
    ("E-commerce", "Q484847", "https://en.wikipedia.org/wiki/E-commerce"),
    ("Merchandising", "Q740777", "https://en.wikipedia.org/wiki/Merchandising"),
    ("Online shopping", "Q212930", "https://en.wikipedia.org/wiki/Online_shopping"),
    ("Business process automation", "Q5001911",
     "https://en.wikipedia.org/wiki/Business_process_automation"),
]

CITATIONS = [
    ("Shopify Help Center | Publishing and unpublishing product variants",
     "https://help.shopify.com/en/manual/products/variants/publish-variants"),
    ("Shopify Help Center | Creating catalogs for markets",
     "https://help.shopify.com/en/manual/international/publishing-products"),
    ("Shopify Help Center | Store activity log",
     "https://help.shopify.com/en/manual/shopify-admin/activity-logs"),
    ("Shopify Help Center | Publish product",
     "https://help.shopify.com/en/manual/shopify-flow/reference/actions/publish-product"),
    ("Shopify Help Center | Product updated",
     "https://help.shopify.com/en/manual/shopify-flow/reference/triggers/product-updated"),
    ("Shopify Help Center | Triggers in Shopify Flow",
     "https://help.shopify.com/en/manual/shopify-flow/reference/triggers"),
    ("Shopify.dev | Product object, Admin GraphQL API",
     "https://shopify.dev/docs/api/admin-graphql/latest/objects/Product"),
    ("Shopify.dev | Publishable interface, Admin GraphQL API",
     "https://shopify.dev/docs/api/admin-graphql/latest/interfaces/Publishable"),
    ("Shopify.dev | Publication object, Admin GraphQL API",
     "https://shopify.dev/docs/api/admin-graphql/latest/objects/Publication"),
    ("Shopify.dev | Product and variant publishing",
     "https://shopify.dev/docs/apps/build/sales-channels/product-publishing"),
    ("Shopify Community | Managing Sales Channels, Publishing, Online vs Not OnLine is One of the Worst Parts of Shopify",
     "https://community.shopify.com/t/managing-sales-channels-publishing-online-vs-not-online-is-one-of-the-worst-parts-of-shopify/420487"),
    ("Shopify Community | Products Active in Admin but Not Showing on Live Storefront, Escalated 48+ Hours",
     "https://community.shopify.com/t/products-active-in-admin-but-not-showing-on-live-storefront-escalated-48-hours/622713"),
    ("Shopify Community | Products falling off of website",
     "https://community.shopify.com/t/products-falling-off-of-website/342662"),
    ("Shopify Community | Products (Uploading): Automatically Deactivating Products on Sales Channels",
     "https://community.shopify.com/t/products-uploading-automatically-deactivating-products-on-sales-channels/338663"),
]

OPENERS = [
    "Somebody emails to ask why they cannot find the blue one any more. You open "
    "the product in the admin and everything looks right. Status is active. There "
    "are eleven in stock. The description, the photos, the price, all fine. Then "
    "you scroll to the box in the corner marked Publishing and the Online Store "
    "line is not ticked, and you have no idea for how long it has not been ticked, "
    "or who unticked it.",

    "That is the whole problem in one paragraph. A product in Shopify has to get "
    "through three separate gates to be visible, and the admin shows you all three "
    "on one screen while reporting on none of them across your catalog. There is "
    "no list of products that are active and unpublished. There is no alert when "
    "one changes. The signal you eventually get is a customer, or a gap in a sales "
    "chart that you notice a month later.",

    "In June 2025 a merchant with a large catalog put it bluntly on Shopify's "
    "own forum, calling the management of sales channels and publishing the worst "
    "part of the platform, because items with stock sit there unavailable with the "
    "Online Store box unchecked. The thread got one reply, from another user. That "
    "is the usual shape of this problem: widely felt, never answered.",
]

SHORT_ANSWER = [
    "Three switches, and the product needs all three. The first is status, which "
    "Shopify describes as the product status that controls visibility across all "
    "sales channels: active, draft or archived. The second is publication, which is "
    "per sales channel and per catalog, and which lives in that Publishing box. "
    "The third is variant publication, which exists separately for every variant "
    "and is the one almost nobody knows about.",

    "Each of those can be flipped by something other than you. Every sales channel "
    "has an auto-publish setting that decides whether new products are published to "
    "it automatically, so a product can arrive already invisible. A CSV import "
    "carries a Published column, and FALSE in it is a decision. An integration "
    "writing to your catalog publishes and unpublishes through the same API you "
    "would. A market catalog can exclude a product so its page returns your 404 "
    "for customers in that market and nowhere else. A Flow that unpublishes "
    "out-of-stock products leaves them unpublished if the republish side never runs.",

    "Shopify's API will tell you all of this in one query and the admin will not. "
    "Every product carries a count of the publications it is published to, a list "
    "of the publications it is not published to, and a second count that includes "
    "publications where the channel has filed a feedback error, so the difference "
    "between those two numbers is the set of products a channel is quietly "
    "rejecting. Read that on a schedule, diff it against yesterday, and the "
    "question stops being why did we miss this and becomes which seven products "
    "changed overnight.",
]

SECTIONS = [
 {"h": "Three switches, not one",
  "blocks": [
   ("p", "Status is the one everybody knows. Shopify's own description of the field "
         "is that it controls visibility across all sales channels, which is why "
         "setting a product to draft removes it everywhere at once. It is blunt, it "
         "is obvious in the admin, and it is almost never the cause of the problem "
         "you are chasing, because a draft product looks like a draft product."),
   ("p", "Publication is the subtle one. Products, variants and collections all "
         "implement the same publishing interface, and what they are published to is "
         "a publication: the online store, each app sales channel, each market "
         "catalog, each B2B company location catalog. Publishing is additive and "
         "per channel, which means a product can be perfectly live on your point of "
         "sale and absent from your website, and both of those are the same product "
         "with the same green Active badge."),
   ("p", "Variant publication is the one that produces the strangest support "
         "tickets. New variants default to published, but they are published "
         "independently of the product, and the rule Shopify documents is that a "
         "variant shows up only when both the product and the variant are published "
         "to that channel. If a product is not published to a channel, all of its "
         "variants are hidden. If every variant is unpublished from a channel, the "
         "product itself disappears from that channel until at least one variant "
         "comes back. In between those two states is the ugly one: the product page "
         "loads, two sizes are missing, and the admin marks it with a quiet note that "
         "the product excludes some variants."),
   ("p", "Markets add a fourth dimension that behaves differently again. By default "
         "every product in your store is available in every market at your default "
         "prices, and a catalog is what lets you include or exclude. Exclude a "
         "product from the catalog assigned to a market and its page returns your "
         "store's 404 page for customers in that market, while loading normally for "
         "you. Search results only show products published in the customer's market. "
         "Nothing about that is visible from the product page unless you use the View "
         "as control on the Products page and look market by market."),
  ]},

 {"h": "The five ways a live product goes quiet",
  "blocks": [
   ("p", "None of these is exotic. Every one of them is a normal day in a store that "
         "has more than one person and more than one app."),
   ("p", "The first is auto-publish. Each publication carries a setting for whether "
         "new products are automatically published to it, and if the online store's "
         "is off, every product you add lands active and invisible. This is the "
         "single most common version of the complaint, and it does not feel like a "
         "setting, it feels like a bug, because nothing in the add-product flow "
         "mentions it."),
   ("p", "The second is the import. CSV imports use a Published column where TRUE "
         "includes a product and FALSE excludes it, so a spreadsheet handed over by a "
         "supplier, a vendor template, or a re-import of an export you made before a "
         "seasonal pull can unpublish a hundred products in one action that reports "
         "itself as a successful import."),
   ("p", "The third is an integration. In July 2024 a merchant running a retail "
         "point of sale that pushes stock into Shopify reported that uploading a new "
         "color as a new variant under an existing product caused Shopify to "
         "deselect the Online Store channel on the Publishing box. The point of sale "
         "vendor said it only pushes product and changes no settings. The thread was "
         "never resolved and no staff member answered it. Whatever the cause, the "
         "merchant was right about the effect, and the documented variant rules say "
         "exactly how a new unpublished variant can take a product off a channel."),
   ("p", "The fourth is your own automation. One of Shopify's suggested Flow "
         "templates unpublishes a product when it goes out of stock and republishes it "
         "when inventory returns. That is a sensible pattern with one failure mode: "
         "the unpublish half runs on a trigger that fires reliably, and the republish "
         "half depends on an inventory event that may arrive as a correction, a stock "
         "count, a transfer receipt or a supplier feed that the workflow was not "
         "watching. When the second half does not run, nobody finds out, because the "
         "product looks exactly like a product you meant to pull."),
   ("p", "The fifth is a market change. Shopify's own documentation on the activity "
         "log notes that market changes can trigger automatic updates to product "
         "availability, so adding a market, changing a catalog or rolling out "
         "catalog prices can move availability underneath products nobody touched."),
  ]},

 {"h": "Published is not the same as visible",
  "blocks": [
   ("p", "There is a second layer under publishing that very few merchants have "
         "heard of, and it is sitting in the API in plain sight. Every publishable "
         "resource carries two counts. One is described as the number of publications "
         "a resource is published to without feedback errors. The other is the total "
         "number of publications it is published to including publications with "
         "feedback errors. Two numbers, one difference, and that difference is a "
         "list of products that you have published and a channel has refused."),
   ("p", "That is the mechanism behind the most maddening version of this ticket: "
         "the product is active, in stock, ticked for the channel, and still not "
         "there. In May 2026 a merchant posted exactly that, saying support had "
         "verified the settings and escalated it more than 48 hours earlier with no "
         "update. Six people replied with guesses, two asked for the store password, "
         "one sensibly told them not to hand it over, and no Shopify staff member "
         "appeared in the thread. Nobody checked the two counts, because nothing in "
         "the admin puts them side by side."),
   ("p", "The same interface gives you the positive read as well. You can ask "
         "whether a resource is published to a specific publication, you can list the "
         "publications it is not published to, and you can ask for publications that "
         "are published or staged to be published, which is how you tell a product "
         "that is scheduled for Friday from one that is simply missing. Those are "
         "three questions the admin answers one product at a time and the API answers "
         "for your whole catalog in a single pass."),
   ("p", "Worth knowing before you build anything: unpublishing does not delete. The "
         "mutation that removes a resource from a publication leaves the product in "
         "the store and only makes it unavailable on those channels, and publishing a "
         "product that is already published succeeds without changing anything. Both "
         "of those make the repair side of this safe to automate, which is unusual "
         "and worth taking advantage of."),
  ]},

 {"h": "Why nothing tells you",
  "blocks": [
   ("p", "Shopify Flow can publish and unpublish products. It has an action for each, "
         "and the publish action's own documentation points at the publishing "
         "mutation underneath it. What Flow does not have is a trigger for any of it. "
         "Go down the trigger list and you get a product created, a product deleted, "
         "a product status updated, a variant added, a variant deleted, variants "
         "going in and out of stock, and inventory quantities changing. There is no "
         "product unpublished, no removed from a sales channel, no publication "
         "changed."),
   ("p", "The closest thing is the product updated trigger, and it is close in a way "
         "that makes the gap worse rather than better. You choose up to five fields to "
         "monitor and changes to anything you did not choose do not start the "
         "workflow, publishing is not among the fields the documentation lists, and "
         "the trigger hands the workflow only current values, with no previous value "
         "for whatever changed. A trigger with no before and after cannot tell you "
         "that something stopped being published."),
   ("p", "Shopify did ship the audit trail, and it is genuinely useful, with three "
         "caveats that matter on exactly the day you need it. The store activity log "
         "lives under Settings, General, Resources, and records changes made by the "
         "store owner, users, apps and Shopify itself, with the date, the actor, the "
         "surface, the action and the resource. Products removed from the online "
         "store is one of the actions it records. You can review entries from the "
         "last 18 months and export up to a million of them as a CSV whose download "
         "link expires after seven days."),
   ("p", "The caveats. It started recording on 6 October 2026, with some types of "
         "change added later, so anything older than that is not in there at all. You "
         "can filter by actor, surface, resource, action, changed field and date, but "
         "you cannot search by keyword, and you can page through only the first ten "
         "thousand entries that match your filters, which in a busy store is a few "
         "days. And the page says plainly that not every action in the admin is "
         "recorded. It is a forensic tool for a change you already know about, not a "
         "monitor."),
   ("p", "Which is why the merchant in July 2024, whose products had been falling "
         "off the website on and off for two years, was told to check the activity log "
         "and to report changes to support quickly because the lookback is limited. "
         "Resetting the product brought it back for a while. Nobody ever found the "
         "cause. That is what happens when the only record of a change expires faster "
         "than the gap it leaves in your revenue."),
  ]},
]

PLAYBOOK_TRIGGER = ["Every day, on every product",
                    "that cleared all three gates yesterday"]

PLAYBOOK_STEPS = [
    ("Count", "Count publications, do not eyeball tick boxes",
     ["Count publications, do", "not eyeball tick boxes"],
     "For every product, read the number of publications it is published to, the "
     "list of publications it is not published to, and the total count that includes "
     "channels with feedback errors. Three numbers per product, one pass over the "
     "catalog. The second list is the report the admin does not have, and the gap "
     "between the first and third numbers is the set of products a channel has "
     "accepted on paper and refused in practice."),

    ("Diff", "Diff today against yesterday, not against a rule",
     ["Diff today against", "yesterday, not against a rule"],
     "Store yesterday's publication set per product and compare. A rule that says "
     "every active product must be on the online store will drown you in the products "
     "you pulled on purpose. A diff only ever shows you change, which is the thing "
     "nobody authorized. Seven products left the online store last night is a "
     "sentence a person can act on before lunch."),

    ("Split", "Split the product gate from the variant gate",
     ["Split the product gate", "from the variant gate"],
     "Check product publication and variant publication separately, because they are "
     "separate in the data and they fail differently. A product missing from a channel "
     "is an outage. A product on the channel with three of its eight variants "
     "unpublished is a silent markdown of your bestseller's most popular size, and the "
     "only hint in the admin is a note that the product excludes some variants."),

    ("Check", "Check each market, because a 404 is market specific",
     ["Check each market, because", "a 404 is market specific"],
     "Read availability per market catalog, not just per sales channel. A product "
     "excluded from the catalog assigned to a market returns your store's 404 page "
     "for shoppers in that market and loads perfectly for you, and market changes can "
     "update product availability automatically. Catalog exclusions are the version "
     "of this problem that a merchant in one country can stare at all week without "
     "ever reproducing."),

    ("Name", "Name the actor while the log still has it",
     ["Name the actor while", "the log still has it"],
     "When the diff fires, pull the store activity log for that product the same day, "
     "filtered by resource and action rather than searched, because keyword search does "
     "not exist and you can only page through the first ten thousand matching entries. "
     "Record the actor, the surface and the time against the product. An app that "
     "unpublishes four products a week is a decision waiting to be made, and you cannot "
     "make it from a log you read three weeks later."),

    ("Republish", "Republish from the diff, safely, and keep the receipt",
     ["Republish from the diff,", "safely, and keep the receipt"],
     "Republishing is one mutation, it does not delete anything, and publishing a "
     "product that is already published succeeds with no change, so the repair is safe "
     "to run automatically on the subset you have a rule for. Keep a human on anything "
     "that was unpublished by a person, and write what you did and why onto the product "
     "so the next person does not undo it."),

    ("Prove", "Prove it from the storefront, once a day",
     ["Prove it from the", "storefront, once a day"],
     "Finish with a check that does not trust the admin at all. Request the live "
     "product page for a sample of your top sellers, in each market you sell in, and "
     "confirm you get a product and not a 404. Everything above reads Shopify's view of "
     "what should be visible. This step reads what a customer actually gets, which is "
     "the only number that pays."),
]

AI_SECTION = {"h": "Where AI earns its place",
  "blocks": [
   ("p", "The sweep is not AI, and anyone selling you a model to count tick boxes is "
         "selling you a cron job in a nice jacket. Reading publication counts, storing "
         "them and diffing them tomorrow is ordinary engineering, and the honest "
         "version of this playbook starts by admitting that most of it is."),
   ("p", "The first thing worth a model is triage. A clean diff of a real catalog "
         "is forty products a morning, and thirty-eight of them are fine: the seasonal "
         "line you pulled, the sample you drafted, the bundle a colleague is still "
         "building. Ranking that list by what it costs you, using the product's own "
         "sales history, the channel it fell off, and whether anybody is spending ad "
         "money against it today, is judgment rather than arithmetic, and it is the "
         "difference between a report somebody reads and a report somebody mutes."),
   ("p", "The second is explaining what happened. The activity log gives you an "
         "actor, a surface and an action, and the chain you actually need is more like "
         "a supplier feed overwrote a variant, which unpublished the last published "
         "variant, which removed the product from the channel. Reading a log, a "
         "catalog change and a workflow run together and writing the one-paragraph "
         "version a person can act on is exactly the job a model should be doing, "
         "especially when the log stops short of the cause."),
   ("p", "The third is the question nobody has time to ask, which is whether the "
         "unpublish was right. Plenty of products should come off a channel, and most "
         "stores have no view at all on which. A model reading your catalog against "
         "your sales, your returns and your stock position can propose the list of "
         "products that ought to be unpublished, which turns a fire drill into "
         "merchandising, and is the only part of this that makes money rather than "
         "saving it."),
  ]}

CLOSING = {"h": "Three checks before you close the laptop",
  "blocks": [
   ("p", "Fifteen minutes, no apps, and you will know whether this is costing you "
         "today."),
   ("p", "Open your online store sales channel and find the setting that decides "
         "whether new products are published to it automatically. If it is off, every "
         "product anybody has added since it was switched off is sitting in your "
         "catalog invisible, and the count is usually higher than anyone guesses."),
   ("p", "Take your ten best sellers and open each one's publishing detail. You are "
         "not looking for the channel ticks, you are looking for the note that says "
         "the product excludes some variants. Each one of those is a size or a color "
         "your customers cannot buy from a page that otherwise works perfectly."),
   ("p", "Last, if you sell into more than one market, use View as on the Products "
         "page and look at your catalog the way a customer in your second-biggest "
         "market sees it. Anything marked unpublished there is a product that returns "
         "your 404 page to people you are paying to send to it."),
  ]}

READING_CALLOUT = {
  "lead": "Two companion pieces if this one landed:",
  "links": [
    ("how-to-schedule-product-publishing-on-shopify.html",
     "the product drop that will not go live on time",
     "on getting a product published at the right moment, and"),
    ("how-to-find-shopify-products-not-in-any-collection.html",
     "the product nobody can browse to",
     "on the product that is live and still unreachable."),
  ]}

RELATED = [
    ("how-to-schedule-product-publishing-on-shopify.html", "research", 9,
     "How to automatically schedule product publishing on Shopify",
     "Shopify scheduled publishing hits the online store only and cannot unpublish. The AI playbook that launches a drop on time and pulls it when it ends.",
     "JUL&nbsp;05"),
    ("how-to-find-shopify-products-not-in-any-collection.html", "research", 8,
     "How to find the Shopify products that are in no collection",
     "A product in no collection is live, priced, in stock and reachable from no menu you have. The AI playbook that finds them before a season does.",
     "NOV&nbsp;21"),
    ("how-to-catch-shopify-translations-that-go-stale-after-a-product-edit.html", "research", 11,
     "How to catch Shopify translations that go stale after a product edit",
     "Edit a Shopify product and every translation of it keeps selling the old text. Auto-sync is weekly and off by default. The AI playbook that catches them.",
     "DEC&nbsp;08"),
]

FAQ = [
 ("Why is my Shopify product active but not showing on my online store?",
  "Because active and published are different things. Status controls visibility "
  "across all sales channels, and publication controls each channel separately, so "
  "an active product that is not published to the online store is invisible there "
  "and perfectly normal everywhere else in the admin. The usual causes are the "
  "online store channel's auto-publish setting being off when the product was "
  "created, a CSV import carrying FALSE in its Published column, an app or "
  "integration writing to the product, a workflow that unpublished it when it went "
  "out of stock and never put it back, or a market catalog that excludes it. Check "
  "the Publishing box on the product first, then the channel's auto-publish setting, "
  "then your markets."),

 ("How do I find every unpublished product in Shopify at once?",
  "Not from the admin, which answers the question one product at a time. The Admin "
  "API will do it for the whole catalog: every publishable resource carries the "
  "number of publications it is published to, the list of publications it is not "
  "published to, and a total count that includes publications with feedback errors. "
  "Read all three per product on a schedule and you have the report Shopify does not "
  "ship, including the products that are published and being refused by the channel, "
  "which is the difference between the first count and the last."),

 ("Can Shopify Flow alert me when a product is unpublished?",
  "No. Flow has a Publish product action and an Unpublish product action, so it can "
  "make the change, but there is no trigger for a publication change anywhere in the "
  "trigger reference: you get product created, product deleted, product status "
  "updated, variant added and deleted, variant in and out of stock, and inventory "
  "quantity changed. The product updated trigger lets you monitor up to five fields "
  "and gives the workflow only current values with no previous value, so it cannot "
  "tell you that something stopped being published. A scheduled sweep that reads "
  "publication counts and diffs them is the workable shape."),

 ("Why is one variant missing when the product page works fine?",
  "Because variants are published independently of their product. New variants "
  "default to published, but a variant appears only when both the product and that "
  "variant are published to the channel, and the product page marks this with a note "
  "saying it excludes some variants. If a product is not published to a channel, all "
  "of its variants are hidden, and if every variant is unpublished from a channel, "
  "the product disappears from that channel until at least one is republished. You "
  "cannot set a publishing date for an individual variant, and a variant left out of "
  "a catalog does not get that catalog's price adjustment."),

 ("Why does my product page show a 404 for some customers and not others?",
  "Almost always a market catalog. By default every product is available in every "
  "market at your default prices, but once a catalog is assigned to a market you "
  "can include or exclude products in it, and a product that is not in the market's "
  "catalog returns your store's 404 page for customers in that market while loading "
  "normally for you. Search results only show products published in the customer's "
  "market. Use View as on the Products page to see your catalog as a given market "
  "sees it, where excluded products are marked unpublished."),

 ("Does Shopify log who unpublished a product?",
  "Sometimes, and for a limited time. The store activity log under Settings, "
  "General, Resources records changes made by the store owner, users, apps and "
  "Shopify, with date, actor, surface, action and resource, and products removed from "
  "the online store is one of the recorded actions. The limits matter: it began "
  "recording on 6 October 2026 with some change types added later, it holds the last "
  "18 months, you can filter but not search by keyword, you can page through only the "
  "first ten thousand matching entries, and the page states that not every admin "
  "action is recorded. Treat it as evidence for a change you already know about, and "
  "get your own daily diff for finding them."),
]

SUMMARY = (
 "A Shopify product has to clear three independent gates to appear on your store, "
 "and the admin reports on none of them across a catalog. Status is described by "
 "Shopify as the product status that controls visibility across all sales channels. "
 "Publication is separate and per channel: products, variants and collections all "
 "implement the same publishable interface, and each sales channel, market catalog "
 "and B2B catalog is its own publication. Variant publication is separate again, "
 "with new variants published by default but a variant appearing only when both the "
 "product and the variant are published to that channel, all variants hidden when the "
 "product is not published, the product itself hidden from a channel when every "
 "variant is unpublished from it, and the admin marking the in-between state only with "
 "a note that the product excludes some variants. Products go quiet for five ordinary "
 "reasons: a publication's auto-publish setting deciding whether new products are "
 "published to it automatically, a CSV import whose Published column carries FALSE, an "
 "integration writing to the catalog, as reported in July 2024 by a merchant whose "
 "point of sale deselected the Online Store channel when it pushed a new variant, a "
 "workflow that unpublishes out-of-stock products and never republishes them, and "
 "market changes, which Shopify's activity log documentation says can trigger "
 "automatic updates to product availability. A product excluded from the catalog "
 "assigned to a market returns the store's 404 page for customers in that market. The "
 "Admin API answers all of this in one pass: each publishable resource carries the "
 "number of publications it is published to without feedback errors, the total number "
 "including publications with feedback errors, the list of publications it is not "
 "published to, and a published-or-staged view that separates a scheduled product from "
 "a missing one, while unpublishing leaves the product in the store and publishing an "
 "already-published product succeeds with no change. Nothing notifies the merchant: "
 "Flow has publish and unpublish actions but no trigger for a publication change, and "
 "its product updated trigger monitors up to five chosen fields and supplies only "
 "current values with no previous value. The store activity log records products "
 "removed from the online store with actor, surface and date, but it began recording on "
 "6 October 2026, holds 18 months, cannot be searched by keyword, pages through only "
 "the first ten thousand matching entries and does not record every admin action. "
 "Merchants have reported the consequences in public: a June 2025 thread calling "
 "publishing management the worst part of Shopify, a May 2026 thread where active, "
 "in-stock, published products were missing from the storefront with support escalated "
 "more than 48 hours and no staff reply, and a July 2024 thread about products falling "
 "off the website for two years with no cause ever found. The Dugong playbook counts "
 "publications rather than reading tick boxes, diffs today against yesterday instead of "
 "against a rule, splits the product gate from the variant gate, checks each market "
 "catalog, names the actor from the activity log the same day, republishes safely "
 "from the diff, and finishes by requesting the live product page in every market to "
 "confirm a customer gets a product and not a 404."
)

# Every citation is Shopify's own help center, developer documentation or
# community forum, so none needs a named third-party publisher node. Kept as an
# empty map so 01-build-page.py's getattr finds it.
THIRD_PARTY = {}

HOWTO_DESC = (
    "The AI playbook for Shopify products that are active, in stock and still not "
    "visible on the store, because product status, sales channel publication and "
    "variant publication are three independent gates and nothing reports on them "
    "together: counting each product's publications rather than reading tick boxes, "
    "diffing today's publication set against yesterday's so only unauthorised change "
    "surfaces, checking the variant gate separately from the product gate, reading "
    "availability per market catalog because an excluded product returns the store's "
    "404 page, pulling the store activity log the same day while the actor is still in "
    "it, republishing safely from the diff, and confirming from the live storefront in "
    "every market that a customer gets a product.")

PLAYBOOK_PREAMBLE = (
    "Seven steps. The first three find what changed, the middle two tell you where and "
    "who, and the last two put it back and prove it to a customer rather than to the "
    "admin.")

CLOSING_CALL = (
    "If you have a version of this story, the bestseller that was off the online store "
    "for a fortnight, the import that unpublished a season, the variant nobody could "
    "buy, the inbox is open: <code>field-notes@dugong.live</code>. We are collecting "
    "case studies for the next issue.")
