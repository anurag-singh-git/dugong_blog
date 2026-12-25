# -*- coding: utf-8 -*-
"""Content for Dispatch Nº 159, 2026-12-09."""

SLUG = "how-to-catch-shopify-checkouts-with-no-shipping-rates-available"
DATE = "2026-12-09"
DATE_HUMAN = "DEC 9, 2026"
DATE_CARD = "DEC 9"
RANGE_END = "DEC 09"
ISSUE = 159
MINUTES = 12
TITLE_TAG = "Shopify checkouts with no shipping rates | Dugong"
NAME = "How to catch Shopify checkouts with no shipping rates available"
H1_HTML = "How to catch Shopify checkouts with <em>no shipping rates available</em>"
SHORT_NAME = "the checkout that offers no way to ship"
GUIDE_SLUG = "shopify-shipping-and-fulfillment-automation"
GUIDE_NAME = "Shopify shipping and fulfillment automation"

META_DESC = ("A customer types their address, Shopify offers no shipping rate, and they leave. "
             "It files as an ordinary abandoned cart. The AI playbook that catches it.")

DEK = ("A declined card leaves a message in the timeline you can go and read. A cart with no "
       "shipping rate leaves an abandoned checkout that looks exactly like somebody changing "
       "their mind.")

ABSTRACT = ("Shopify will not quote a cart it has no rate for, tells the customer so, and "
            "records nothing anywhere about having refused. The abandoned checkout it files "
            "is the same row a price objection files, so the one failure that is entirely "
            "your own fault is also the one you cannot see.")

KEYWORDS = ("shopify no shipping rates available, no shipping rates found for this address, "
            "shopify shipping not available at checkout, shopify checkout no delivery options, "
            "shopify shipping zone not covered, shopify carrier service timeout, "
            "shopify backup shipping rates, shopify abandoned checkout no shipping rate, "
            "find carts with no shipping rate shopify, shopify delivery options empty")

ENTITIES = [
    ("Shopify", "Q7501150", "https://en.wikipedia.org/wiki/Shopify"),
    ("Freight rate", "Q927345", "https://en.wikipedia.org/wiki/Freight_rate"),
    ("E-commerce", "Q484847", "https://en.wikipedia.org/wiki/E-commerce"),
    ("Business process automation", "Q5001911",
     "https://en.wikipedia.org/wiki/Business_process_automation"),
]

CITATIONS = [
    ("Shopify Help Center | Setting up shipping zones and rates",
     "https://help.shopify.com/en/manual/fulfillment/setup/shipping-rates/setting-up-shipping-rates"),
    ("Shopify Help Center | Shipping rates",
     "https://help.shopify.com/en/manual/fulfillment/setup/shipping-rates"),
    ("Shopify Help Center | Shipping profiles",
     "https://help.shopify.com/en/manual/fulfillment/setup/shipping-profiles"),
    ("Shopify Help Center | Recovering abandoned checkouts",
     "https://help.shopify.com/en/manual/promoting-marketing/create-marketing/abandoned-checkouts"),
    ("Shopify Help Center | Triggers in Shopify Flow",
     "https://help.shopify.com/en/manual/shopify-flow/reference/triggers"),
    ("Shopify Help Center | Actions in Shopify Flow",
     "https://help.shopify.com/en/manual/shopify-flow/reference/actions"),
    ("Shopify Changelog | Add backup shipping rates to avoid abandoned checkouts",
     "https://changelog.shopify.com/posts/add-backup-shipping-rates-to-avoid-abandoned-checkouts"),
    ("Shopify.dev | CarrierService resource, Admin REST API",
     "https://shopify.dev/docs/api/admin-rest/latest/resources/carrierservice"),
    ("Shopify Admin GraphQL API | DeliveryCarrierService",
     "https://shopify.dev/docs/api/admin-graphql/latest/objects/DeliveryCarrierService"),
    ("Shopify Dev | DeliveryProfile object, GraphQL Admin API",
     "https://shopify.dev/docs/api/admin-graphql/latest/objects/DeliveryProfile"),
    ("Shopify.dev | CartDeliveryGroup object, Storefront API",
     "https://shopify.dev/docs/api/storefront/latest/objects/CartDeliveryGroup"),
    ("Shopify Community | Misleading error message when carrier rates are not available",
     "https://community.shopify.com/t/misleading-error-message-when-carrier-rates-are-not-available/103355"),
    ("Shopify Community | No shipping rates found for this address, please help",
     "https://community.shopify.com/t/no-shipping-rates-found-for-this-address-please-help/135137"),
    ("Shopify Community | Backup shipping rates do not appear when using CarrierService API",
     "https://community.shopify.com/t/backup-shipping-rates-do-not-appear-when-using-carrierservice-api/149524/1"),
    ("Shopify Developer Community | Shopify backup rates triggering prematurely",
     "https://community.shopify.dev/t/shopify-backup-rates-triggering-prematurely/31810"),
]

OPENERS = [
    "Somebody in a town you have shipped to forty times puts two things in a cart, types "
    "their address, and waits. Shopify checks its rates, finds nothing that covers them, "
    "and tells them so. They try removing one item. Same message. They close the tab.",

    "Your admin now holds one abandoned checkout with an email on it. It sits in the same "
    "list as the person who got to the payment step and thought better of it, carrying the "
    "same columns, triggering the same recovery email, offering the same two guesses about "
    "why. Nothing anywhere records that your store declined to quote them.",

    "That asymmetry is the whole problem. A declined card writes a reason into the "
    "checkout's timeline, where Shopify logs a payment event each time the customer tries "
    "to pay and the expanded event carries a message field with details on why the payment "
    "failed. A missing rate writes nothing. The failure you caused is the one with no "
    "record, and so it is the one that runs for months.",
]

SHORT_ANSWER = [
    "Shopify behaves correctly here and that is precisely why it is quiet. Rates are a "
    "lookup, not a calculation it can fudge: customers aren't offered any shipping rates "
    "until they enter a delivery address, and if the address falls outside every zone they "
    "receive a notice that no shipping rate is available for their region. There is no "
    "fallback rate, no error state in your admin, no counter, and no notification. Shopify "
    "told the customer. Nobody told you.",

    "There are six ways a cart arrives at zero rates and they are worth separating, because "
    "two of them are coverage you chose and four of them are accidents. A country sitting in "
    "no zone. A cart that falls past the top of a weight or price tier, where no rate applies "
    "and the customer receives a shipping error at checkout. A product in a custom profile "
    "with no rate for that destination. Missing weights, which Shopify warns make rates not "
    "calculate correctly at checkout. An inactive market, where customers can't place orders "
    "even if their country is in a shipping zone with available rates. And a carrier app that "
    "answered too slowly, which is the one that comes and goes and leaves no trace at all.",

    "So the fix is a probe, not a report. Ask your own storefront for rates on a list of real "
    "destinations on a schedule, because a cart's delivery group hands back "
    "<code>deliveryOptions</code> and an empty list is an unambiguous answer. Pair it with the "
    "two Admin API fields that count your holes directly, "
    "<code>locationsWithoutRatesCount</code> and <code>coversAllItems</code>, and keep the "
    "result as a time series rather than a spot check. The merchants in every thread about "
    "this found it the same way: by accident, during a test checkout, days or months late.",
]

SECTIONS = [
 {"h": "Shopify records the abandonment and never the reason",
  "blocks": [
   ("p", "An abandoned checkout is created when a checkout remains incomplete for more than "
         "ten minutes after the customer has provided their email information. Under the "
         "current checkout that email is captured before the shipping step, so the good news "
         "is that most rate failures do get recorded. The bad news is what the record "
         "contains, which is a contact, a cart and a timestamp."),
   ("p", "Compare it with what Shopify keeps for a payment failure. There the checkout's "
         "timeline logs a payment event every time the customer tries to pay, and expanding "
         "the event shows a message field with the reason the payment failed. There is a "
         "whole blocked view for checkouts Shopify Payments flagged as high risk. Payment has "
         "a vocabulary of failure. Shipping has one message, rendered to the customer, stored "
         "nowhere."),
   ("p", "Two more properties of that record matter if you ever go looking. Abandoned "
         "checkouts older than three months are automatically deleted from the admin, so the "
         "evidence of a coverage hole expires before most people notice the hole. And the "
         "items in a customer's cart at the time they abandoned aren't saved, which means the "
         "specific combination of products that triggered the failure is gone too. You are "
         "left with a conversion rate that drifted and no way to attribute the drift."),
   ("p", "This is why the number is always a surprise. Every merchant who has gone and "
         "measured it expected a handful of edge-case addresses and found a list of towns, "
         "or a weight band, or a product. The failure does not feel large because it never "
         "arrives as a complaint. People who cannot buy from you do not write in."),
  ]},

 {"h": "The six carts your store refuses to quote",
  "blocks": [
   ("p", "Start with the two you meant. A country or region can exist in only one shipping "
         "zone, and any country you never added to a zone gets the no-rate notice, which is "
         "correct if you do not ship there. An inactive market is the second: Shopify is "
         "explicit that customers in inactive markets can't place orders, even if their "
         "country is in a shipping zone with available rates, so a market left unpublished "
         "after a test overrides a zone that looks perfectly healthy in your shipping "
         "settings."),
   ("p", "Then the four you did not. Rate tiers are the quiet one. Set a weight-based rate up "
         "to twenty kilos and leave nothing above it, and every cart over twenty kilos gets "
         "no rate at all, because no rate applies and the customer receives a shipping error "
         "at checkout. Shopify's own advice is the whole fix: leave the maximum field empty "
         "on your highest tier. Your biggest orders are the ones failing, which is a special "
         "kind of expensive."),
   ("p", "Profiles are the second. You can create up to ninety-nine custom shipping profiles, "
         "and a product that isn't in a custom profile uses the general shipping rates, which "
         "is a sensible default that hides a sharp edge: one product whose profile has no rate "
         "for the destination is enough, and the customer sees a message about their address "
         "rather than about that item. We have a whole dispatch on how products end up in the "
         "wrong profile without anybody moving them."),
   ("p", "Missing weights are the third, and they are the reason this breaks after a bulk "
         "import rather than after a settings change. Without accurate product weights, "
         "Shopify warns, shipping rates don't calculate correctly at checkout. A supplier feed "
         "that writes a zero weight does not look like a shipping problem in any catalog "
         "report you run."),
   ("p", "The fourth is the carrier app, and it deserves its own section, because it is the "
         "only one of the six that is not a standing condition. It is weather."),
  ]},

 {"h": "The carrier app that answered one second late",
  "blocks": [
   ("p", "If you use live carrier rates, your checkout depends on a third party answering a "
         "request inside a budget, and the budget is smaller and stranger than most people "
         "think. Shopify documents a read timeout that moves with volume, applied per shop "
         "and app pair: ten seconds under fifteen hundred requests per minute, five seconds "
         "between fifteen hundred and three thousand, three seconds above that. The "
         "documentation adds that these values are upper limits and should not be "
         "interpretted as a goal to develop towards."),
   ("p", "The sentence that matters most is the next one. There is no retry mechanism, and the "
         "response must be successful on the first try, within the time budget. Timeouts or "
         "errors will trigger backup rates. So does a redirect to a different domain than the "
         "callback URL. One slow response is a lost quote, and your busiest hour is the hour "
         "the budget shrinks."),
   ("p", "Caching makes it intermittent in a way that defeats manual testing. Shopify caches "
         "identical rate requests, and the cache expires fifteen minutes after rates are "
         "successfully returned but only thirty seconds after an error. Read those two numbers "
         "together. A good answer is reused for fifteen minutes, so your test checkout at "
         "eleven passes on a rate fetched at ten fifty. A bad one clears in thirty seconds, so "
         "the failing state never persists long enough for you to catch it live. Shopify also "
         "notes that the fields and cache duration are subject to change without notice."),
   ("p", "And the timeout is not always the one you were told. On 1 March 2026 a developer "
         "reported that backup rates were firing after roughly five seconds although the "
         "documentation and the request header both said ten. Shopify's first reply pointed at "
         "cart updates during slow rate calculations, and a staff engineer explained the "
         "timeout is dynamic and determined based on the amount of requests per minute, adding "
         "that changing cart quantities sends a new rate request while other changes use cached "
         "rates. The reporter's objection was the right one: if throttling were the cause, the "
         "header should reflect it. On 12 March they reported it resolved, and the cause was "
         "Shopify's own outbound proxy timing out prematurely and causing backup rates to show. "
         "Nothing about the merchant's store was wrong on any of those days, and nothing in any "
         "merchant's admin said a thing."),
  ]},

 {"h": "Backup rates stop the bleeding and hide the wound",
  "blocks": [
   ("p", "Backup rates are the right feature and you should have them. Shopify shipped them on "
         "17 May 2021 for exactly this reason: third-party shipping apps can occasionally go "
         "down and stop responding within ten seconds, that makes checkouts fail and costs "
         "sales, and when it happens backup rates are shown so customers can still complete "
         "their purchase. The help center puts it plainly, that backup shipping rates help to "
         "ensure that customers can complete checkout when carrier-calculated rates fail. Turn "
         "them on today if they are off."),
   ("p", "Now notice what you have bought. The customer completes, so there is no abandoned "
         "checkout, no support ticket and no dip in your conversion rate. The order arrives "
         "priced from a flat rate you wrote months ago rather than from the carrier. Every "
         "signal that something is broken has been converted into a margin leak, which is the "
         "better trade and also an invisible one. A store can run for a quarter on backup rates "
         "and find out at the freight invoice."),
   ("p", "So backup rates are a seatbelt, not a smoke alarm, and they need an alarm wired "
         "alongside them. The one thing worth monitoring is the share of quotes served from "
         "backup rather than live, per day. The backstop also deserves a probe of its own. On "
         "7 September 2022 a developer running rates through a CarrierService reported that "
         "with the option to show backup rates when app or carrier rates aren&rsquo;t available "
         "already enabled, a timeout produced no backup rate at all: it only shows the error "
         "message and can&rsquo;t proceed the checkout. Support fixed it on their side and the "
         "developer confirmed on 18 October 2022 that no extra setup had been needed. The "
         "lesson survives the bug, which is closed: a setting you switched on is not the same "
         "thing as a rate you have seen appear."),
  ]},

 {"h": "What this sounds like from the merchant's side",
  "blocks": [
   ("p", "On 14 July 2022 a jewellery store reported no shipping rates found for this address, "
         "with a free shipping zone in place and still configured. The sentence worth keeping "
         "is how it was found: I do a test checkout from time to time to see if everything is "
         "functional. Not a report, not an alert, not a dashboard. A habit. They also could not "
         "say how long it had been running, only that it started showing up today or yesterday, "
         "and they had touched the theme code that day."),
   ("p", "That is the normal case. The detection method is a person remembering to buy from "
         "their own store, and the diagnosis is a guess about the last thing that changed."),
   ("p", "The other common shape is worse, because it is a long outage that reads as a "
         "customer problem. On 1 March 2022 a merchant described the error shown when carrier "
         "rates time out or the carrier's server is unavailable, said it had been happening for "
         "more than a year, and wrote that they had lost a lot of sales because of this. "
         "Customers end up confused and try removing products from the cart, and get the same "
         "error. Shopify's reply was accurate and tells you where the blind spot comes from: "
         "the message is a generic one filled in by your theme file, editable under the theme "
         "language settings by searching for the phrase it starts with."),
   ("p", "A string in your theme is doing the work of an incident report. It cannot tell the "
         "difference between a country you do not serve, a cart that is too heavy, and a "
         "carrier that is down, so the customer gets the same sentence for all three and you "
         "get a theme setting instead of a log line."),
  ]},

 {"h": "Flow can see the abandonment and not the cause",
  "blocks": [
   ("p", "The instinct is to wire an alert in Shopify Flow, and Flow gets closer here than it "
         "usually does before stopping. Customer abandons checkout is a real trigger, and so "
         "is customer left online store without making a purchase, so the event is available "
         "and free. There is even an action that retrieves abandoned checkout data."),
   ("p", "What does not exist is any way to ask about a rate. There is no trigger for a "
         "shipping rate failing, none for a carrier service timing out, and none for a backup "
         "rate being served. On the action side there is purchase shipping label and a set of "
         "fulfillment actions, and nothing that reads a delivery option, tests a destination or "
         "inspects a shipping profile. Flow can tell you a checkout was abandoned. It cannot "
         "tell you whether your store offered that person a way to receive the parcel."),
   ("p", "The storefront can, which is where to build. A cart's delivery group exposes "
         "<code>deliveryAddress</code> and <code>deliveryOptions</code>, a non-null list, "
         "alongside a nullable <code>selectedDeliveryOption</code>. An empty "
         "<code>deliveryOptions</code> for a real address is the signal with no name in the "
         "admin. Build a cart, set a destination, read the list, record the length."),
   ("p", "The carrier side is queryable too, which saves probing what you can simply ask. A "
         "<code>DeliveryCarrierService</code> reports whether it is <code>active</code>, its "
         "<code>callbackUrl</code>, and <code>availableServicesForCountries</code>, which takes "
         "country codes, origins and a rest-of-world flag and tells you what that carrier "
         "actually offers where. It also exposes <code>supportsServiceDiscovery</code>, which is "
         "whether merchants can send dummy data to the service from the admin. A carrier that "
         "offers no service to a country is a coverage fact you can read, not one you have to "
         "discover at somebody else&rsquo;s checkout."),
   ("p", "The Admin API counts your standing holes without a single test cart. A "
         "DeliveryProfile carries <code>locationsWithoutRatesCount</code>, which is literally "
         "the locations with no rates defined, plus <code>coversAllItems</code>, "
         "<code>unassignedLocations</code>, <code>zoneCountryCount</code> for countries with "
         "active rates and <code>activeMethodDefinitionsCount</code> for active rates. One "
         "caveat to note before you build a dashboard on those: if your shop uses market-driven "
         "shipping, checkout ignores the zones and rates on merchant-managed profiles, and the "
         "current shipping configuration has to be read from the market's own delivery field "
         "instead, on API version 2026-07 or later."),
  ]},
]

PLAYBOOK_TRIGGER = ["On every destination you claim to serve,",
                    "and every cart shape you actually sell"]

PLAYBOOK_STEPS = [
    ("Probe", "Probe your own rates before a customer does",
     ["Probe your own rates", "before a customer does"],
     "Build a list of real destinations, not a tidy one: your top cities, the postcodes you "
     "have shipped to before, one rural address per region, and every country in a published "
     "market. Create a cart, set each destination, read deliveryOptions, store the count. This "
     "is the entire detection mechanism and it replaces the habit of buying from your own "
     "store."),

    ("Log", "Log every cart that gets zero delivery options",
     ["Log every cart that gets", "zero delivery options"],
     "Zero is the event. Record the destination, the cart contents, the weight, the profiles "
     "involved and the timestamp, because the abandoned checkout will not keep the cart and "
     "will be deleted in three months. What you are building is the reason field Shopify does "
     "not have, and it costs one row."),

    ("Separate", "Separate the refusals from the outages",
     ["Separate the refusals", "from the outages"],
     "A country in no zone fails every time. A carrier timeout fails some of the time and then "
     "recovers. Treat a hole that repeats across runs as a configuration bug and one that "
     "flickers as an availability problem, because the fix and the owner are different. The "
     "fifteen-minute success cache and the thirty-second error cache are why a single manual "
     "test cannot tell them apart."),

    ("Price", "Price the gap in orders, not in errors",
     ["Price the gap in orders,", "not in errors"],
     "Join the failing destinations and cart shapes to your own order history. A postcode you "
     "have shipped to forty times that now gets no rate is revenue; a country you never served "
     "is noise. Ranking by what you used to sell there is what turns a list of four hundred "
     "addresses into the nine that are worth somebody's afternoon."),

    ("Close", "Close the coverage holes the probe found",
     ["Close the coverage holes", "the probe found"],
     "Empty the maximum field on the top weight and price tier so nothing falls past the end. "
     "Give every custom profile a rate for every zone the general profile covers, or accept "
     "deliberately that it does not ship there. Backfill the weights. Publish or retire the "
     "markets sitting inactive. Four settings, and most stores need three of them."),

    ("Backstop", "Backstop the carrier app, then alarm the backstop",
     ["Backstop the carrier app,", "then alarm the backstop"],
     "Turn backup rates on so a timeout costs you margin instead of the order, then measure how "
     "often they are being used, because that number is the only evidence the carrier is "
     "failing once the seatbelt is on. A week of quiet backup rates is a week of orders priced "
     "from a flat rate you set in another season."),

    ("Rerun", "Rerun the probe after every shipping edit",
     ["Rerun the probe after", "every shipping edit"],
     "Rates break on change: a new profile, a bulk import, a theme edit, a market toggled, an "
     "app installed. Run the probe on a schedule and again after anything touches shipping, "
     "and compare against the last run rather than against zero. A new hole in today's run is "
     "an alert; a known hole is a line item."),
]

AI_SECTION = {"h": "Where AI earns its place",
  "blocks": [
   ("p", "The probing is plumbing and should be written once. Nothing in this problem is "
         "waiting on intelligence to create a cart and read a list. What is unsolved is "
         "everything that happens to the output, and it is a judgment problem rather than a "
         "data problem, which is why the dashboards people build for this get abandoned."),
   ("p", "The first judgment is which holes are real. A full probe over a catalog and a "
         "territory produces hundreds of combinations with no rate, and the overwhelming "
         "majority of them are correct: you genuinely do not ship a fifty-kilo item to an "
         "island. Deciding which gap contradicts what the store is trying to sell means "
         "reading your order history against your settings, and it is the difference between "
         "a report nobody opens and nine specific fixes."),
   ("p", "The second is naming the cause from the evidence. The customer-facing message is one "
         "generic string for six distinct failures, so the work is correlating a zero against "
         "the destination, the cart's weight, the profiles its items belong to and whether the "
         "same destination succeeded an hour ago. That is the step a rules engine does badly, "
         "because the pattern across runs is what identifies a carrier outage, and a single row "
         "never does."),
   ("p", "The third is noticing the silence. Backup rates, once enabled, remove the symptom, so "
         "the thing worth surfacing is a change in mix rather than an error: live quotes down, "
         "backup quotes up, margin per order drifting, none of it individually alarming. "
         "Watching a ratio move and saying so before the freight invoice does is a small piece "
         "of attention that no merchant has spare."),
   ("p", "Two limits worth stating. A probe writes nothing: it reads rates and leaves your "
         "shipping settings alone, because the one thing worse than a silent coverage hole is "
         "an automation that invents a rate for a destination you cannot actually service. And "
         "every proposed fix names the setting it would change and waits for a person, since "
         "emptying a maximum weight field is a commercial decision about what you are willing "
         "to ship, not a configuration error."),
  ]}

CLOSING = {"h": "Do this before your next shipping edit",
  "blocks": [
   ("p", "Three things, about fifteen minutes, nothing to install."),
   ("p", "Open your store in a private window and run three checkouts: your single heaviest "
         "product times four, one item from each custom shipping profile in the same cart, and "
         "a real address in the furthest region you claim to serve. Any one of the three "
         "returning no rate is a live leak, and the heavy cart is the one that usually fails."),
   ("p", "Then go to your shipping settings and look at the top tier of every weight-based and "
         "price-based rate you have. If any of them has a number in the maximum field rather "
         "than a blank, that number is the point at which your store stops selling. Write the "
         "numbers down before you change them, because the gap between them and your largest "
         "orders is the size of the problem."),
   ("p", "Last, find out whether backup rates are on and whether anything has been using them. "
         "If they are off, a carrier timeout has been costing you whole orders. If they are on "
         "and nobody is watching the share, your margin has been absorbing the same outages "
         "quietly instead, which is the trade you want and still a thing somebody should be "
         "able to see on a chart."),
  ]}

READING_CALLOUT = {
  "lead": "Two companion pieces if this one landed:",
  "links": [
    ("how-to-catch-shopify-products-in-the-wrong-shipping-profile.html",
     "the product that lost its rate at checkout",
     "on the single commonest cause of a cart with no rate, and"),
    ("how-to-recover-shopify-checkouts-where-the-payment-was-declined.html",
     "the checkout where the card declined",
     "on the other silent half of your abandoned list, where Shopify does record the reason "
     "and still leaves the customer alone."),
  ]}

RELATED = [
    ("how-to-catch-shopify-products-in-the-wrong-shipping-profile.html", "research", 10,
     "How to catch the Shopify products in the wrong shipping profile",
     "Every new Shopify product lands in the general profile, never your custom one. The AI playbook that catches it before checkout.",
     "NOV&nbsp;19"),
    ("how-to-fix-shopify-shipping-rates-that-ignore-product-dimensions.html", "research", 10,
     "How to fix Shopify shipping rates that ignore product dimensions",
     "Shopify has no product dimensions field and quotes every order from one default box. The AI playbook that prices dimensional weight before checkout, not after.",
     "SEP&nbsp;18"),
    ("how-to-recover-shopify-checkouts-where-the-payment-was-declined.html", "research", 11,
     "How to recover Shopify checkouts where the payment was declined",
     "Shopify files a declined card as an abandoned checkout and its own rules leave it out of the recovery email. The AI playbook that asks again.",
     "NOV&nbsp;29"),
]

FAQ = [
 ("Why does Shopify say no shipping rates are available at checkout?",
  "Because no rate in your settings covers that cart and that address, and Shopify will not "
  "invent one. Customers aren't offered any shipping rates until they enter a delivery "
  "address, and if the address is outside every zone they receive a notice that no shipping "
  "rate is available for their region. The six usual causes are a country in no shipping "
  "zone, a cart that falls past the top of a weight-based or price-based tier, where no rate "
  "applies and the customer receives a shipping error at checkout, a product in a custom "
  "shipping profile with no rate for that destination, missing product weights, an inactive "
  "market, since customers in inactive markets can't place orders even if their country is in "
  "a shipping zone with available rates, and a live carrier app that failed to answer inside "
  "its timeout. The customer-facing message is the same generic string for all six."),

 ("How do I find out how many Shopify checkouts failed because of shipping?",
  "You have to measure it yourself, because Shopify stores no reason. The abandoned checkout "
  "it files for a rate failure carries a contact, a cart and a timestamp, and is "
  "indistinguishable from any other abandonment; it is also deleted automatically after three "
  "months, and the items in the cart aren't saved. The workable method is a probe: build a "
  "cart through the Storefront API, set a destination, and read the delivery group's "
  "deliveryOptions, where an empty list means your store offered that address no way to "
  "receive the order. Run it across your real destinations and cart shapes on a schedule and "
  "keep the results as a time series. Alongside it, a DeliveryProfile in the Admin API "
  "reports locationsWithoutRatesCount, which is the locations with no rates defined, plus "
  "coversAllItems and zoneCountryCount, so your standing coverage holes can be counted "
  "without a test cart at all."),

 ("Why do my Shopify shipping rates disappear only sometimes?",
  "That pattern almost always means live carrier rates rather than a settings mistake. "
  "Shopify's read timeout for a carrier service moves with volume, at ten seconds under "
  "fifteen hundred requests per minute, five seconds between fifteen hundred and three "
  "thousand and three seconds above that, and there is no retry mechanism, so the response "
  "must be successful on the first try. Timeouts or errors trigger backup rates. Caching is "
  "what makes it hard to reproduce by hand: Shopify caches identical rate requests, and the "
  "cache expires fifteen minutes after rates are returned successfully but only thirty seconds "
  "after an error, so a successful test can be answered from a cached quote while the failing "
  "state clears before you can look at it."),

 ("Should I turn on Shopify backup shipping rates?",
  "Yes, and then monitor them. Shopify added backup rates on 17 May 2021 because third-party "
  "shipping apps can occasionally go down and stop responding within ten seconds, which makes "
  "checkouts fail and costs sales, and backup rates let customers still complete their "
  "purchase. The catch is what they do to your visibility: once they are on, a carrier outage "
  "stops producing abandoned checkouts and starts producing orders priced from a flat rate you "
  "wrote months ago, so the failure moves from your conversion rate to your margin, where "
  "nothing announces it until the freight invoice. Track the share of quotes served from backup "
  "rather than live, per day. The backstop needs checking as well as enabling: on 7 September "
  "2022 a developer with the backup rate option already switched on found that a CarrierService "
  "timeout produced only the error message and no backup rate, an issue Shopify resolved on its "
  "side by 18 October 2022. The bug is closed and the habit is still worth keeping, because a "
  "setting you enabled is not a rate you have watched appear."),

 ("Can Shopify Flow alert me when a checkout gets no shipping rates?",
  "No. Flow has Customer abandons checkout and Customer left online store without making a "
  "purchase as triggers, and an action that retrieves abandoned checkout data, so it can see "
  "that a checkout was abandoned. It has no trigger for a shipping rate failing, a carrier "
  "service timing out or a backup rate being served, and no action that reads a delivery "
  "option, tests a destination or inspects a shipping profile. Purchase shipping label is as "
  "close as the action list gets, and it runs after an order exists. The detection has to "
  "happen outside Flow, against the Storefront API for live rate probes and the Admin API for "
  "coverage counts."),

 ("Can AI work out which missing shipping rates are actually costing me money?",
  "That is the part worth automating, because a full probe returns far more holes than a person "
  "will read and most of them are correct by design. A model joins each zero-rate result to "
  "your own order history and settings and separates the gaps that contradict what the store is "
  "trying to sell from the ones you chose, which is what turns hundreds of combinations into a "
  "short list. It also names the cause, since the one generic storefront message covers six "
  "different failures and only a comparison across destination, cart weight, profile "
  "membership and earlier runs distinguishes a configuration hole from a carrier outage. And it "
  "watches the ratio of backup rates to live rates, which is the only remaining symptom once "
  "backup rates are enabled. Two rules stay with people: the probe only reads, never writes a "
  "rate, and every proposed change names the setting it would touch and waits for approval, "
  "because a maximum weight is a commercial decision rather than a bug."),
]

# One-line summary, used verbatim in the feed description and the llms.txt
# "Articles" list, so the two renditions cannot drift.
SUMMARY = (
 "A Shopify cart that no rate covers is refused at checkout and recorded nowhere. Shopify "
 "tells the customer, since customers aren't offered any shipping rates until they enter a "
 "delivery address and an address outside every zone gets a notice that no shipping rate is "
 "available for their region, and then files an abandoned checkout identical to a price "
 "objection: ten minutes after the customer has provided their email information, with no "
 "reason field, no cart contents saved, and automatic deletion after three months. A payment "
 "failure by contrast writes a payment event into the checkout timeline with a message field "
 "explaining why, so the failure the merchant caused is the one with no record. Six causes "
 "produce the same generic storefront string: a country in no zone, since a country or region "
 "can exist in only one shipping zone; a cart past the top of a weight-based or price-based "
 "tier, where no rate applies and the customer receives a shipping error at checkout, fixed by "
 "leaving the maximum field empty on the highest tier; a product in one of up to ninety-nine "
 "custom shipping profiles with no rate for that destination, while a product that isn't in a "
 "custom profile uses the general shipping rates; missing product weights, without which "
 "shipping rates don't calculate correctly at checkout; an inactive market, where customers "
 "can't place orders even if their country is in a shipping zone with available rates; and a "
 "live carrier app that missed its budget, where Shopify's read timeout is ten seconds under "
 "fifteen hundred requests per minute, five between fifteen hundred and three thousand and "
 "three above, there is no retry mechanism, the response must be successful on the first try, "
 "and timeouts or errors trigger backup rates, with identical requests cached fifteen minutes "
 "after success and only thirty seconds after an error, which is why the failing state never "
 "survives a manual test. Backup rates, shipped 17 May 2021 because third-party shipping apps "
 "can occasionally go down and stop responding within ten seconds, convert a lost order into a "
 "margin leak and remove every symptom with it. Shopify Flow sees Customer abandons checkout "
 "and can get abandoned checkout data, but has no trigger or action for a rate, a carrier "
 "timeout or a backup rate. The signal lives in the Storefront API, where a cart delivery "
 "group's deliveryOptions comes back empty, and in the Admin API, where a DeliveryProfile "
 "reports locationsWithoutRatesCount, coversAllItems and zoneCountryCount, subject to the "
 "market-driven shipping caveat that checkout ignores zones and rates on merchant-managed "
 "profiles. The Dugong playbook probes real destinations on a schedule, logs every cart that "
 "gets zero delivery options, separates standing refusals from flickering outages, prices the "
 "gap against order history rather than error count, closes the tier, profile, weight and "
 "market holes, backstops the carrier and then alarms the backstop, and reruns after every "
 "shipping edit."
)
