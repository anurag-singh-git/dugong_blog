# -*- coding: utf-8 -*-
"""Content for Dispatch Nº 164, 2026-12-18."""

SLUG = "how-to-fix-shopify-markets-prices-that-convert-badly"
DATE = "2026-12-18"
DATE_HUMAN = "DEC 18, 2026"
DATE_CARD = "DEC 18"
RANGE_END = "DEC 18"
ISSUE = 164
MINUTES = 11
TITLE_TAG = "Fix Shopify Markets currency pricing | Dugong"
NAME = ("How to fix Shopify Markets prices that convert into numbers nobody "
        "buys")
H1_HTML = ("How to fix Shopify Markets prices that convert into "
           "<em>numbers nobody buys</em>")
SHORT_NAME = "the price that converts into 701"
GUIDE_SLUG = "shopify-discounts-and-promotions-automation"
GUIDE_NAME = "Shopify discounts and promotions automation"

META_DESC = ("Your 1,000 SEK product shows as 701 DKK and your 599 offer shows as "
             "599.01. The AI playbook that fixes Shopify market prices and watches "
             "the rate.")

DEK = ("Shopify converts your price with a published formula, rounds the result up, "
       "and shows it to a shopper in Copenhagen. Nothing in that chain is trying to "
       "land on a number a person would have chosen.")

ABSTRACT = ("Shopify's local currency pricing multiplies your base price by the "
            "exchange rate and a conversion fee, then offers one rounding setting "
            "that only rounds up to a denominator you cannot customize. Fixed prices "
            "per market fix the number and start a different problem, because nothing "
            "in Shopify watches a fixed price against the rate it was set at.")

KEYWORDS = ("shopify markets pricing, shopify currency rounding, shopify fixed price "
            "per market, shopify international pricing, shopify exchange rate pricing, "
            "shopify currency conversion fee, shopify catalog price list, shopify "
            "markets prices wrong, international price points shopify, shopify "
            "multi currency margin")

ENTITIES = [
    ("Shopify", "Q7501150", "https://en.wikipedia.org/wiki/Shopify"),
    ("Pricing", "Q2108466", "https://en.wikipedia.org/wiki/Pricing"),
    ("Internationalization and localization", "Q41271",
     "https://en.wikipedia.org/wiki/Internationalization_and_localization"),
    ("Gross margin", "Q11157999", "https://en.wikipedia.org/wiki/Gross_margin"),
]

CITATIONS = [
    ("Shopify Help Center | Local currencies for your markets",
     "https://help.shopify.com/en/manual/markets/customizations/local-currencies"),
    ("Shopify Help Center | Price rounding",
     "https://help.shopify.com/en/manual/international/pricing/rounding"),
    ("Shopify Help Center | Price adjustments for catalogs",
     "https://help.shopify.com/en/manual/markets/pricing/price-adjustments"),
    ("Shopify.dev | About catalogs in Markets",
     "https://shopify.dev/docs/apps/build/markets/catalogs"),
    ("Shopify.dev | Support international pricing on storefronts",
     "https://shopify.dev/docs/storefronts/headless/building-with-the-storefront-api/markets/international-pricing"),
    ("Shopify Admin GraphQL API | priceListFixedPricesAdd",
     "https://shopify.dev/docs/api/admin-graphql/latest/mutations/priceListFixedPricesAdd"),
    ("Shopify Help Center | Triggers in Shopify Flow",
     "https://help.shopify.com/en/manual/shopify-flow/reference/triggers"),
    ("Shopify Help Center | Actions in Shopify Flow",
     "https://help.shopify.com/en/manual/shopify-flow/reference/actions"),
    ("Shopify Community | Why is Shopify Markets killing my conversion rates with bad math?",
     "https://community.shopify.com/t/why-is-shopify-markets-killing-my-conversion-rates-with-bad-math/587500"),
    ("Shopify Community | Huge, platform wide problem with Markets and currencies",
     "https://community.shopify.com/t/huge-platform-wide-problem-with-markets-and-currencies/599963"),
    ("Shopify Community | Fixed market price columns in CSV not working after the Summer 25 update",
     "https://community.shopify.com/t/fixed-market-price-columns-in-csv-not-working-after-summer-25-update-markets-catalogs/418661"),
    ("Shopify Community | Change the exchange rate",
     "https://community.shopify.com/t/change-the-exchange-rate/337260"),
]

OPENERS = [
    "Open your own storefront with a Danish address and look at the prices. A product "
    "you sell for 1,000 at home comes out at 701. In euros, another one reads 93.95. A "
    "Norwegian two-for offer you set at 599 shows up in the cart as 599.01. Every one "
    "of those is a number no person in your business would ever have typed.",

    "The instinct is to call it a bug and open a support ticket. It is not a bug. It is "
    "arithmetic, and Shopify publishes the formula it uses: your base price, times the "
    "exchange rate, times one plus the currency conversion fee. Feed 100 US dollars "
    "into that at a rate of 0.92 with a 1.5 per cent fee and you get 93.38 euros. The "
    "machine is working exactly as designed and the output is unsellable.",

    "There are two ways out of it and each one costs something. Round the result, and "
    "you get one blunt setting that only ever rounds up. Fix the price yourself per "
    "market, and the number stops moving, which is the point, and also the problem: it "
    "stops moving while the exchange rate carries on. Nothing in Shopify watches that "
    "gap, and that is the part worth automating.",
]

SHORT_ANSWER = [
    "Shopify's local currency pricing is a calculation, not a price. With automatic "
    "rates, the formula is customer price equals base price times the exchange rate "
    "times one plus the conversion fee. The rates are sourced from financial markets "
    "and updated through the day, and the fee is 1.5 per cent for stores based in the "
    "United States and 2 per cent for stores in the United Kingdom, the EEA, Canada, "
    "Australia, New Zealand and other regions. It only applies when the customer pays "
    "in a currency other than your payout currency, and it only works at all on "
    "Shopify Payments or Adyen.",

    "The one lever Shopify gives you over the output is price rounding, and it is "
    "narrower than merchants expect. The setting rounds up to the most common "
    "denominator for each currency, it is set per market, it requires Shopify Payments, "
    "it does not apply to gift cards, and you cannot customize it beyond those "
    "defaults. There is no rule that ends every price in a 9, no rule that ends it in a "
    "5, and no threshold that rounds anything over 100 to the nearest 10. Merchants "
    "have asked for all three in public and the threads sit unanswered.",

    "The real escape hatch is a fixed price per market, set on the catalog that market "
    "points at. A fixed price overrides the catalog's percentage adjustment and stops "
    "converting, so 699 stays 699. What nobody tells you is what you have just taken "
    "on: that price no longer tracks the currency, your margin on it moves every day, "
    "and the price your buyer actually sees is a number your Admin API will not return "
    "to you. Those two facts together are why almost nobody runs this properly.",
]

SECTIONS = [
 {"h": "The ugly price is arithmetic, not a bug",
  "blocks": [
   ("p", "Shopify's own documentation gives the sum and even works an example: 100 US "
         "dollars times 0.92 times 1.015 equals 93.38 euros. Hold that next to what a "
         "merchant reported seeing in other people's international storefronts, 93.95, "
         "and the pattern is obvious. These are not typos or rounding errors. They are "
         "the honest output of multiplying a tidy number by two untidy ones."),
   ("p", "A merchant posting in February 2026 wrote the clearest version of the "
         "complaint. A base price of 1,000 Swedish krona converts to 700.56 Danish "
         "krone, which Shopify rounds to 701. They wanted 699 or 700, called the "
         "behavior commercially broken, and said the alternatives on offer do not "
         "help: a percentage adjustment per market just moves the ugly number somewhere "
         "else, and hand pricing hundreds or thousands of SKUs is not a plan. The "
         "thread has no reply on it, from Shopify or anyone else."),
   ("p", "The cost is not aesthetic. Price points are a real part of how a product "
         "reads, and 701 reads as a conversion while 699 reads as a decision. A "
         "merchant in March 2026 described a Norwegian two-piece offer set at a flat "
         "599 that customers saw in the cart as 599.01 or 598.98. Every order that "
         "month was for the single item and abandoned checkouts were running higher "
         "than usual. Nobody abandons a cart over a stray decimal. They abandon it "
         "because the offer stopped looking like an offer."),
  ]},

 {"h": "Rounding is one setting, and it only goes up",
  "blocks": [
   ("p", "Price rounding lives in each market's currency settings, so it is a per "
         "market decision rather than a store-wide one. That part is good. The rest of "
         "it is a single template, round up to the nearest value, where the value is "
         "the common denominator Shopify has picked for that currency, and the help "
         "page states plainly that you cannot customize it beyond those defaults."),
   ("p", "Two consequences follow. The first is that rounding always moves the price "
         "away from your customer, never toward them, which is defensible for margin "
         "and useless for hitting a price point below a round number. The second is "
         "that rounding is doing a second job you may not want: Shopify says it keeps "
         "prices and shipping rates stable as rates move. Turn rounding off to escape "
         "701 and you get 700.56 one morning and 703.12 the next."),
   ("p", "The usual workaround, a percentage adjustment on the market's catalog, does "
         "not solve this and the February thread already said why. The adjustment is "
         "applied to the price before conversion, so you are shifting an input to an "
         "equation whose output you cannot see until it renders. You can certainly "
         "nudge 701 down to 695, by trial and error, for one product, at one exchange "
         "rate, on one day. It will not stay there."),
  ]},

 {"h": "Fixed prices stop the number and start the drift",
  "blocks": [
   ("p", "Underneath Markets sits a structure worth knowing, because everything "
         "automatable about this lives in it. A catalog pairs a publication with a "
         "price list. The price list carries a parent adjustment, a percentage increase "
         "or decrease, and it carries individual prices. Each of those prices has an "
         "origin type: <code>FIXED</code>, meaning somebody set it, or "
         "<code>RELATIVE</code>, meaning it was calculated from the adjustment. A fixed "
         "price wins. Shopify's example is blunt about it: a 10 per cent decrease with "
         "a product manually priced at 2.00 means the customer pays 2.00."),
   ("p", "You can write fixed prices three ways. One at a time in the catalog's "
         "products list. In bulk by CSV, with columns for catalog title, SKU or handle, "
         "fixed price with no currency symbol, compare-at and published. Or through the "
         "Admin API with <code>priceListFixedPricesAdd</code>, which creates or updates "
         "fixed prices on a price list and replaces any existing fixed price for those "
         "variants. That mutation is the reason this is a solvable problem rather than a "
         "permanent one."),
   ("p", "The CSV route has its own history, and it is the kind that should make you "
         "verify rather than trust. A merchant importing around 300 products in June "
         "2025, with the same file structure they had used for years, found that after "
         "the Summer 25 move from Markets to Catalogs some products took their "
         "per-market prices and others ignored them and applied the base price across "
         "every market. Another merchant on the thread reported selling at the wrong "
         "prices because of it. Support told the first merchant they had not seen the "
         "issue before. Eighteen months on, the thread still has no official "
         "resolution."),
  ]},

 {"h": "The price your buyer sees is not in your Admin API",
  "blocks": [
   ("p", "This is the fact that explains why nobody automates this, and Shopify states "
         "it directly in the catalogs documentation: relative prices returned from the "
         "APIs are in store currency and do not have rounding or foreign exchange "
         "applied, because both are applied only in the online store and at checkout. "
         "Read that twice. The number your customer is looking at does not exist in the "
         "place your automation lives."),
   ("p", "So a script that reads your catalog and reports on international pricing is "
         "reading inputs and calling them outputs. Any rule you write against those "
         "numbers, any alert, any margin floor, is measuring a price nobody is being "
         "charged. The closest readable proxy is the Storefront API, where adding "
         "<code>@inContext(country: CA)</code> to a query returns that market's price "
         "in that market's currency. Use it, but check one product against your own "
         "storefront before you trust it across a catalog, because the international "
         "pricing guide does not actually promise that the figure includes rounding."),
   ("p", "The admin does hold one honest answer: a per-market breakdown of how each "
         "product's price was calculated, which Shopify points you at from the rounding "
         "settings. It is the right information in the wrong shape. One product, one "
         "market, on screen, read by a human, for a catalog that might have four "
         "thousand variants across six markets."),
  ]},

 {"h": "Nothing in Shopify is watching the rate",
  "blocks": [
   ("p", "Shopify Flow has 84 triggers. Not one of them fires on an exchange rate "
         "moving, a market price changing, or a margin crossing a floor. The price side "
         "of the catalog is simply not an event in Flow's world, which means the loop "
         "you want, rate moves then price is re-checked, has no native starting gun. "
         "What Flow does have is Scheduled time, and a Send Admin API request action, "
         "which is enough to build the loop yourself on a daily cadence."),
   ("p", "Meanwhile the fee moves depending on which rate you chose, and this catches "
         "people out. On automatic rates the conversion fee is baked into the displayed "
         "price, so the customer carries it. Set a manual rate to control the number, "
         "and the fee is not added to the customer price at all. It comes out of your "
         "payout instead. A Spanish merchant in July 2024 wanted exactly that, a Swiss "
         "rate closer to the market's 0.97 than the 0.99 Shopify was applying, and "
         "discovered the only route was a separate Swiss market, which then broke German "
         "delivery addresses for Swiss customers."),
   ("p", "One more leak sits at the other end of the order. Refunds and chargebacks are "
         "converted at the rate on the day of the refund, not the day of the sale, so a "
         "full refund issued six weeks later does not return the amount you received. "
         "On a stable pair that is noise. On a currency that has moved four per cent it "
         "is a line item, and it is one more reason the only number worth governing is "
         "margin in your own currency rather than price in theirs."),
  ]},
]

PLAYBOOK_TRIGGER = ["On every market price whose",
                    "rate has moved since you set it"]

PLAYBOOK_STEPS = [
    ("Read", "Read the price the buyer actually sees",
     ["Read the price the", "buyer actually sees"],
     "Pull each product's price per market from the Storefront API with "
     "@inContext(country:), not from the Admin API, because Shopify states that "
     "relative Admin prices carry neither rounding nor foreign exchange. Spot check one "
     "product per market against your live storefront on day one. If the two disagree, "
     "everything built on top of the number is wrong, and you want to know that in an "
     "afternoon rather than in a quarter."),

    ("Floor", "Floor every price in your own currency",
     ["Floor every price in", "your own currency"],
     "For each variant, record the landed cost and the gross margin percentage you will "
     "not go below. This is the one number in the whole exercise that does not move when "
     "a currency does, and it is what converts a cosmetic argument about 701 against 699 "
     "into a decision you can automate. Without it you are tuning price points blind."),

    ("Choose", "Choose fixed or converted product by product",
     ["Choose fixed or converted", "product by product"],
     "Fixed prices earn their keep on the products where the price point is part of the "
     "pitch: hero SKUs, bundles, anything advertised at a specific figure. On the long "
     "tail, conversion plus rounding is fine and a fixed price is just maintenance you "
     "have volunteered for. Deciding this store-wide is the mistake. Most catalogs want "
     "fixed prices on a few dozen lines and automatic conversion on everything else."),

    ("Write", "Write the fixed prices through the API, not the CSV",
     ["Write the fixed prices", "through the API, not the CSV"],
     "Use priceListFixedPricesAdd against the market's price list, which creates or "
     "updates fixed prices and replaces any existing fixed price for those variants. "
     "Prefer it to the CSV import, which a merchant reported silently applying base "
     "prices across every market after the Catalogs migration, on a thread Shopify "
     "support had no answer for. Then read the prices back and confirm they landed."),

    ("Watch", "Watch each fixed price against the rate it was set at",
     ["Watch each fixed price", "against the rate it was set at"],
     "Store the exchange rate on the day each fixed price was written. Every day after, "
     "compare the current rate to that one and recompute the margin in your own "
     "currency. A price set when the pound bought 1.18 euros is a different price when "
     "it buys 1.09, and the only thing that changed is nothing you did. This is the "
     "alert the whole playbook exists to produce."),

    ("Propose", "Propose new price points, do not apply them",
     ["Propose new price points,", "do not apply them"],
     "When a fixed price crosses its floor, generate the candidate replacement that "
     "clears the floor and sits on a credible local price point, then put it in front of "
     "a person with the old price, the new one, the margin at each and the date the "
     "original was set. Repricing is a commercial decision with a brand attached to it. "
     "Automate the arithmetic and the watching, not the signature."),

    ("Reconcile", "Reconcile against what you were actually paid",
     ["Reconcile against what", "you were actually paid"],
     "Once a month, compare the margin you modelled per market with the margin your "
     "payouts actually delivered, including the conversion fee on whichever side of the "
     "price it landed and the refunds converted at their own later rate. That gap is the "
     "only measure of whether your international pricing is working, and it is the "
     "number that tells you whether a market deserves fixed prices at all."),
]

AI_SECTION = {"h": "Where AI earns its place",
  "blocks": [
   ("p", "Most of this is arithmetic and a cron job. Read a price, divide by a rate, "
         "compare to a floor, raise a flag. No model is required to notice that a margin "
         "has fallen through the floor, and anybody selling you one for that is selling "
         "you a spreadsheet with a logo."),
   ("p", "The first real judgment is what a credible price looks like in a market you do "
         "not live in. The merchant who wanted 699 DKK instead of 701 was not describing "
         "a formula, they were describing a convention, and conventions differ: the "
         "9-ending that is standard in much of Europe sits oddly in markets where round "
         "numbers signal quality, and a price above a hundred often wants rounding to a "
         "ten rather than to a 99. That is a judgment about a place, informed by what "
         "already sells there, and it is worth a model rather than a rule."),
   ("p", "The second is scale and shape. A catalog of four thousand variants across six "
         "markets produces a wall of small deviations, and the useful output is not the "
         "wall. It is a short list: these nine products are below their floor in "
         "Norway, these four are priced above the local market for no reason anybody "
         "recorded, and the rest are fine. Deciding what belongs on the short list is "
         "the work, and it is the part a person will actually read."),
   ("p", "The third is the drift nobody files a ticket about. A fixed price goes wrong "
         "slowly, by a fraction of a per cent a day, and arrives as a quarter where one "
         "market underperformed for reasons the dashboard never surfaced. What the "
         "automation is really buying you is the ability to ask why a price is what it "
         "is, get an answer with a date on it, and stop treating six currencies as six "
         "problems you deal with when somebody notices."),
  ]}

CLOSING = {"h": "Three checks before your next market goes live",
  "blocks": [
   ("p", "Twenty minutes, no apps, and you will know whether this is costing you money "
         "today."),
   ("p", "Open your storefront in each market you sell to and look at your ten "
         "best-selling products. Write down every price that does not end in a figure "
         "somebody chose. If the list is long, you are not running international prices. "
         "You are publishing the output of a currency conversion and hoping."),
   ("p", "Take your three highest-volume fixed prices per market and work out the margin "
         "on each at today's rate, in your own currency. Then find out when each of "
         "those prices was last touched. The distance between those two answers is the "
         "whole exposure in one number."),
   ("p", "Last, if you set any price by CSV import after the Catalogs migration, pick "
         "five products at random and verify them market by market. Two merchants have "
         "reported in public that some rows took the base price across every market "
         "instead, and nobody from Shopify has resolved the thread. Five spot checks is "
         "cheaper than finding out from a payout."),
  ]}

READING_CALLOUT = {
  "lead": "Two companion pieces if this one landed:",
  "links": [
    ("how-to-stop-shopify-b2b-prices-dropping-when-you-run-a-sale.html",
     "the B2B prices that drop when you run a sale",
     "on the same price list object behaving badly one layer down, and"),
    ("how-to-bulk-edit-product-prices-on-shopify.html",
     "the price change you make one product at a time",
     "on repricing a catalog that will not reprice itself."),
  ]}

RELATED = [
    ("how-to-stop-shopify-b2b-prices-dropping-when-you-run-a-sale.html", "research", 11,
     "How to stop Shopify B2B prices dropping when you run a sale",
     "Run a storewide sale and your wholesale customers get the discount on top of their already discounted price. The AI playbook that holds the B2B line.",
     "NOV&nbsp;07"),
    ("how-to-bulk-edit-product-prices-on-shopify.html", "research", 12,
     "How to bulk edit product prices on Shopify",
     "Shopify's bulk editor moves prices and nothing else: no schedule, no rollback, no record. The AI playbook that reprices a catalog and can undo it.",
     "JUL&nbsp;02"),
    ("how-to-catch-pricing-errors-on-shopify-before-orders-flood-in.html", "research", 12,
     "How to catch pricing errors on Shopify before orders flood in",
     "A decimal in the wrong place sells your whole stock overnight at a tenth of the price. The AI playbook that catches a mispriced product in minutes.",
     "SEP&nbsp;18"),
]

FAQ = [
 ("Why does Shopify show prices like 701 DKK or 93.95 EUR in other currencies?",
  "Because those prices are calculated rather than chosen. With automatic exchange "
  "rates, Shopify's published formula is customer price equals base price times the "
  "exchange rate times one plus the currency conversion fee, and its own worked example "
  "is 100 US dollars times 0.92 times 1.015 equals 93.38 euros. Multiplying a clean "
  "number by a rate that changes through the day and a fee of 1.5 or 2 per cent "
  "produces an untidy number almost every time. Price rounding will round that result "
  "up to the common denominator for the currency, which is how 700.56 Danish krone "
  "becomes 701 rather than 699, but it will not move a price down onto a price point "
  "you would have picked. The only way to show a chosen number is to set a fixed price "
  "for that market."),

 ("Can I change Shopify's currency rounding rules?",
  "Only within narrow limits. Price rounding is configured per market, in that market's "
  "currency settings, and it offers one behavior: round up to the nearest value, where "
  "the value is the most common denominator Shopify has assigned to that currency. The "
  "help page says directly that you cannot customize it beyond those defaults. It "
  "requires Shopify Payments and it does not apply to gift cards. There is no rule for "
  "prices ending in 9, no rule for prices ending in 5, and no threshold that rounds "
  "anything over 100 to the nearest 10. Merchants have asked for all of those publicly, "
  "including in a February 2026 thread that is still unanswered. Turning rounding off "
  "does not help either, because rounding is also what keeps a converted price stable "
  "as the rate moves through the day."),

 ("How do I set a fixed price per market on Shopify?",
  "Fixed prices live on the price list attached to the catalog that the market points "
  "at. You can set them one product at a time in the catalog's products section, in "
  "bulk by CSV import under Markets and then Catalogs, using columns for catalog title, "
  "SKU or handle, fixed price without a currency symbol, compare-at price and "
  "published, or programmatically with the priceListFixedPricesAdd mutation in the "
  "Admin API, which creates or updates fixed prices and replaces any existing fixed "
  "price for those variants. A fixed price overrides the catalog's percentage "
  "adjustment entirely. Verify whichever route you use: merchants reported in June 2025 "
  "that after the Summer 25 Catalogs migration some CSV rows applied the base price "
  "across every market instead of the per-market price, and the thread has never been "
  "resolved."),

 ("Does Shopify's API show the price my international customer actually sees?",
  "Not through the Admin API. Shopify's catalogs documentation states that relative "
  "prices returned from the APIs are in store currency and do not have rounding or "
  "foreign exchange applied, because both are applied only in the online store and at "
  "checkout. So an Admin query against a market whose prices come from a percentage "
  "adjustment returns an input, not the figure on the product page. The closest "
  "readable version is the Storefront API, where the @inContext(country: countryCode) "
  "directive returns prices for that country's market in its currency. Treat that as a "
  "proxy and verify one product per market against the live storefront, because the "
  "international pricing guide does not explicitly state that the returned amount "
  "carries the market's rounding."),

 ("What does Shopify's currency conversion fee cost, and who pays it?",
  "The fee applies whenever a customer pays in a currency other than your payout "
  "currency, and it is 1.5 per cent for stores based in the United States and 2 per "
  "cent for stores in the United Kingdom, the EEA, Canada, Australia, New Zealand and "
  "other regions. Who carries it depends on a setting most merchants never revisit. "
  "With automatic exchange rates, the fee is built into the price the customer sees, so "
  "they pay it. With a manual rate, the fee is not added to the customer price at all "
  "and is deducted from your payout instead, so you pay it. The fee does not apply when "
  "the customer pays in your payout currency, or when you use a third-party payment "
  "provider, and multi-currency payments require Shopify Payments or Adyen."),

 ("Can Shopify Flow react when an exchange rate moves?",
  "No. Flow's trigger reference lists 84 triggers and none of them concerns exchange "
  "rates, market prices or margin. There is no event anywhere in Flow for the price "
  "side of a catalog changing, so the obvious workflow, rate moves and prices are "
  "re-checked, has no native starting point. You can still build the loop on a "
  "schedule: the Scheduled time trigger wakes a workflow on a cadence you set, and the "
  "Send Admin API request action lets it query and write against the Admin API, "
  "including priceListFixedPricesAdd. That is a daily sweep rather than a reaction, "
  "which for a problem that drifts by fractions of a per cent a day is the right shape "
  "anyway."),
]

SUMMARY = (
 "Shopify's local currency pricing converts rather than chooses: with automatic "
 "exchange rates the customer price equals the base price times the exchange rate "
 "times one plus the currency conversion fee, which Shopify works as 100 US dollars "
 "times 0.92 times 1.015 equals 93.38 euros, with rates sourced from financial markets "
 "and updated through the day and the fee at 1.5 per cent for United States stores and "
 "2 per cent for stores in the United Kingdom, the EEA, Canada, Australia and New "
 "Zealand. The only lever over the output is price rounding, which is set per market, "
 "requires Shopify Payments, excludes gift cards, rounds up to the most common "
 "denominator for each currency and cannot be customized further, so 1,000 Swedish "
 "krona converting to 700.56 Danish krone becomes 701 and not 699; merchants have "
 "publicly asked for rules ending in 9 or 5 and thresholds rounding above 100 to the "
 "nearest 10, and those threads are unanswered. Fixed prices per market sit on the "
 "price list attached to a market's catalog, where each PriceListPrice has an origin "
 "type of FIXED or RELATIVE and a fixed price overrides the price list's percentage "
 "adjustment, and they can be written one at a time, by CSV import with catalog title, "
 "SKU or handle, fixed price, compare-at and published columns, or by the "
 "priceListFixedPricesAdd mutation. Shopify states that relative prices returned from "
 "the APIs are in store currency with no rounding or foreign exchange applied, since "
 "both are applied only in the online store and at checkout, so the price a buyer sees "
 "is not readable from the Admin API and the Storefront API's @inContext(country:) "
 "directive is the closest proxy. Flow's 84 triggers include nothing for exchange "
 "rates, market prices or margin, leaving Scheduled time and Send Admin API request as "
 "the way to build the loop. With a manual exchange rate the conversion fee is taken "
 "from the payout rather than added to the customer price, and refunds and chargebacks "
 "convert at the rate on the refund date rather than the order date. The Dugong "
 "playbook reads each market price from the Storefront API, floors every price against "
 "landed cost in the store's own currency, chooses fixed or converted product by "
 "product, writes fixed prices through the API rather than the CSV, stores the rate "
 "each fixed price was set at and watches it daily, proposes replacement price points "
 "for a person to approve, and reconciles modelled margin against actual payouts per "
 "market."
)

# Every citation this dispatch uses is Shopify's own documentation, developer
# documentation or community forum, so none of them needs a named third-party
# publisher node. Kept as an empty map so 01-build-page.py's getattr finds it.
THIRD_PARTY = {}

HOWTO_DESC = (
    "The AI playbook for Shopify market prices that convert into numbers nobody would "
    "have chosen, because Shopify multiplies the base price by a moving rate and a "
    "conversion fee and offers one rounding setting that only rounds up: reading each "
    "market price from the Storefront API rather than the Admin API, flooring every "
    "price against landed cost in the store's own currency, choosing fixed or converted "
    "product by product, writing fixed prices through priceListFixedPricesAdd rather "
    "than the CSV import, watching each fixed price against the exchange rate it was "
    "set at, proposing replacement price points for a person to approve, and "
    "reconciling modelled margin against the payouts that actually arrived.")

PLAYBOOK_PREAMBLE = (
    "Seven steps. The first two find out what your customers are really being charged "
    "and what you can afford to charge them, the middle three decide which prices to "
    "pin and pin them safely, and the last two catch the drift and tell you whether any "
    "of it worked.")

CLOSING_CALL = (
    "If you have a version of this story, the price point that arrived as 701, the "
    "fixed price that was still right in March and wrong by August, the CSV import that "
    "quietly flattened six markets into one, the inbox is open: "
    "<code>field-notes@dugong.live</code>. We are collecting case studies for the next "
    "issue.")
