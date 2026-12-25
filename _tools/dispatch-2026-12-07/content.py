# -*- coding: utf-8 -*-
"""Content for Dispatch Nº 157, 2026-12-07."""

SLUG = "how-to-run-a-shopify-stock-count-that-explains-the-variance"
DATE = "2026-12-07"
DATE_HUMAN = "DEC 7, 2026"
DATE_CARD = "DEC 7"
RANGE_END = "DEC 07"
ISSUE = 157
MINUTES = 11
TITLE_TAG = "Shopify stock counts that explain the variance | Dugong"
NAME = "How to run a Shopify stock count that explains the variance"
H1_HTML = "How to run a Shopify stock count that <em>explains</em> the variance"
SHORT_NAME = "The count that only gives you a number"
GUIDE_SLUG = "shopify-inventory-automation"
GUIDE_NAME = "Shopify inventory automation"

META_DESC = ("Approve a Shopify stock count and the variance is gone: no undo, no export, "
             "no cause. The AI playbook that explains the gap before you write it off.")

DEK = ("A stock count gives you two numbers and the difference between them. Shopify will "
       "happily overwrite the first number with the second and never ask you where the "
       "units went.")

ABSTRACT = ("Shopify's stock count tells you the gap and nothing about its cause. Approving "
            "a count updates your levels and can't be undone, counts can't be duplicated or "
            "exported, and the per-variant adjustment history that holds the answer runs 180 "
            "days and opens one variant at a time.")

KEYWORDS = ("shopify stock count variance, shopify inventory count discrepancy, "
            "shopify stocktake without stocky, shopify cycle count, "
            "quick count 1000 variants limit, shopify inventory adjustment history export, "
            "shopify on hand vs available count, stocky shut down august 2026, "
            "shopify inventory shrinkage reason codes, how to do a stocktake on shopify")

ENTITIES = [
    ("Shopify", "Q7501150", "https://en.wikipedia.org/wiki/Shopify"),
    ("Inventory management", "Q3761396", "https://en.wikipedia.org/wiki/Inventory_management_(business)"),
    ("Shrinkage (accounting)", "Q2714700", "https://en.wikipedia.org/wiki/Shrinkage_(accounting)"),
    ("Business process automation", "Q5001911", "https://en.wikipedia.org/wiki/Business_process_automation"),
]

CITATIONS = [
    ("Shopify Help Center | Creating and managing stock counts",
     "https://help.shopify.com/en/manual/inventory-and-locations/inventory-counts/creating-inventory-counts"),
    ("Shopify Help Center | Planning an inventory count",
     "https://help.shopify.com/en/manual/sell-in-person/shopify-pos/inventory-management/planning-an-inventory-count"),
    ("Shopify Help Center | Changing inventory quantities in Shopify POS",
     "https://help.shopify.com/en/manual/sell-in-person/shopify-pos/inventory-management/changing-inventory-quantities-pos"),
    ("Shopify Help Center | Inventory adjustment history",
     "https://help.shopify.com/en/manual/inventory-and-locations/adjusting-inventory/adjustment-history"),
    ("Shopify Help Center | Transitioning from Stocky",
     "https://help.shopify.com/en/manual/inventory-and-locations/transitioning-from-stocky"),
    ("Shopify Help Center | Triggers in Shopify Flow",
     "https://help.shopify.com/en/manual/shopify-flow/reference/triggers"),
    ("Shopify Dev | Manage inventory quantities and states",
     "https://shopify.dev/docs/apps/build/inventory-management-apps/manage-quantities-states"),
    ("Shopify.dev | inventorySetQuantities mutation, Admin GraphQL API",
     "https://shopify.dev/docs/api/admin-graphql/latest/mutations/inventorySetQuantities"),
    ("Shopify.dev | inventoryAdjustQuantities mutation, Admin GraphQL API",
     "https://shopify.dev/docs/api/admin-graphql/latest/mutations/inventoryAdjustQuantities"),
    ("Shopify Changelog | Quick count extension in Shopify POS",
     "https://changelog.shopify.com/posts/quick-count-extension-in-shopify-pos"),
    ("Shopify Community | How are you handling period inventory cycle counts for your stores?",
     "https://community.shopify.com/t/how-are-you-handling-period-inventory-cycle-counts-for-your-stores/671985"),
    ("Shopify Community | What inventory mistake costs Shopify merchants the most money?",
     "https://community.shopify.com/t/what-inventory-mistake-costs-shopify-merchants-the-most-money/664818"),
    ("Shopify Community | Stocky app going away after August 31 2026",
     "https://community.shopify.com/t/stocky-app-going-away-after-august-31-2026/587292"),
]

OPENERS = [
    "You closed the shop on Sunday and counted it. Four people, six hours, two scanners, "
    "and a spreadsheet that came out 63 units light on 2,100 counted. At cost that is "
    "about 2,400 dollars standing in the gap between what your store believed and what "
    "was on the shelf.",

    "So you approve the count. Shopify updates every level to the number you wrote down, "
    "the gap closes, and the storefront finally tells the truth. The 63 units are gone "
    "from the shelf and now also gone from the record. There is no undo, no export, and "
    "nothing anywhere that says which units they were.",

    "Next quarter you count again and it is 58 light. Same answer, same shrug, same "
    "entry in the books under a word nobody can defend. The counting was never the hard "
    "part. The hard part is that a count produces one piece of information worth having, "
    "the variance and its cause, and that is the one piece Shopify does not keep.",
]

SHORT_ANSWER = [
    "Shopify's stock count is a counting tool, not a reconciliation tool. You create a "
    "count in the admin on a desktop browser, you can't create a stock count in the "
    "Shopify app or in Shopify POS, staff count on a POS device at a location with POS "
    "Pro, and a manager approves the results. When you approve a count, your inventory "
    "levels are updated and can't be undone. You can't duplicate a stock count, and you "
    "can't export your stock counts.",

    "So the variance exists on one screen for as long as the count sits in Review, and "
    "then it becomes your new on-hand number. The record of what moved lives somewhere "
    "else entirely, in the per-variant adjustment history, where you can view only the "
    "last 180 days and you can't view the inventory adjustment history for all of the "
    "variants simultaneously. One variant at a time, 63 times, is the official way to "
    "find out what happened.",

    "The working answer is to do the reconciliation before you approve, not after. "
    "Snapshot the expected quantity at the moment counting starts, then line every "
    "variance up against what actually moved in that window: the orders, the returns "
    "that were refunded but never restocked, the transfers marked complete before "
    "anybody received them, the order edits that removed a line and left the unit "
    "committed, the damages nobody wrote off. Most of the gap has a name. Write the "
    "adjustment with a reason code and a reference that points back at the count, and "
    "keep your own ledger, because Shopify will not give you one.",
]

SECTIONS = [
 {"h": "What Shopify's stock count actually gives you",
  "blocks": [
   ("p", "Credit where it is due: the native stock count is real and it works. You build "
         "a count in the admin, scope it to one location, add products by collection or "
         "by CSV, give it an optional planned date, and staff work through it on a POS "
         "device. Counting moves to Review, which Shopify describes as counting is "
         "complete and the results are waiting for a manager to approve them, and a "
         "manager signs it off."),
   ("p", "Now the fine print, all of it from Shopify's own page. The count is created on "
         "a desktop browser only: you can't create a stock count in the Shopify app or in "
         "Shopify POS. Counting on a device needs POS Pro at that location, plus the "
         "Perform inventory counts permission. You cannot assign a count to specific "
         "staff, so anybody with permission to manage inventory can count anything. It "
         "covers one location and works only for individual inventory items, not bundles. "
         "A barcode assigned to more than one product returns an error, so duplicate "
         "barcodes stop a count dead until you fix them."),
   ("p", "And three sentences that decide everything else. When you approve a count, your "
         "inventory levels are updated and can't be undone. A cancelled count can't be "
         "reopened and its products and results can't be changed. You can't duplicate a "
         "stock count, and you can't export your stock counts. A tool that cannot be "
         "duplicated cannot become a recurring cycle count, and a tool that cannot be "
         "exported cannot become a trend."),
  ]},

 {"h": "Quick count is a spot check wearing a stocktake costume",
  "blocks": [
   ("p", "The other path is Quick count, the POS extension Shopify shipped on 23 October "
         "2025. You activate it in the POS editor under Apps, and staff count with the "
         "device camera, a connected barcode scanner or a name search, with updates "
         "syncing to the admin in real time. It is genuinely quick and it is the right "
         "tool for a shelf, an aisle or a suspicion."),
   ("p", "It is not the right tool for a store. Shopify caps it plainly: you can adjust "
         "inventory quantities for up to 1,000 variants in a single counting session, and "
         "at the cap the POS app displays a banner that asks you to submit the count and "
         "start a new session. Every submitted session writes straight through. There is "
         "no Review step, no manager approval and no variance report, which is exactly "
         "the trade you want for a spot check and exactly the wrong trade for the count "
         "your accountant will read."),
   ("p", "Two details catch people out. Staff need to count On hand inventory when "
         "performing a Quick count, and On hand includes Committed, Unavailable and "
         "Available units, so anybody counting what is sellable rather than what is "
         "physically there will write a wrong number confidently. And the Manage "
         "inventory permission that gates it applies to the logged-in user, not to the "
         "staff member who enters a PIN, which means the audit trail names the account on "
         "the till rather than the person holding the scanner."),
  ]},

 {"h": "The variance is the deliverable, and it is the thing that gets thrown away",
  "blocks": [
   ("p", "A count has one output worth keeping and it is not the new number. It is the "
         "difference, per SKU, with a cause attached. Shopify keeps the new number and "
         "discards the difference, and the place it tells you to go looking afterwards "
         "has limits of its own."),
   ("p", "Inventory changes are automatically recorded, and the per-variant history shows "
         "the date, the activity, who or what created it, and the effect on Unavailable, "
         "Committed, Available, On hand and Incoming. But you can view only the last 180 "
         "days of inventory adjustment history for a product or variant, and you can't "
         "view the inventory adjustment history for all of the variants simultaneously. A "
         "poster in the Shopify Community put the practical consequence well on 2 "
         "September 2026: the history is per-variant, one at a time, so nobody reviews it "
         "proactively, and a miscount contradicts no screen."),
   ("p", "The reason codes are better than most merchants realize, and almost nobody uses "
         "them. Adjust with Set to and pick a reason and the activity reads Inventory "
         "correction, Inventory manually counted, Inventory received, Items restocked, "
         "Damaged, Theft or loss, or Promotion or donation. Pick nothing and it reads "
         "Manually adjusted, which is the entry that tells a future reader nothing at all. "
         "The inventory adjustment changes report will then filter by SKU, location, staff "
         "member, app and adjustment reason, so a count written with reasons is "
         "analyzable and a count written without them is a wall of corrections."),
   ("p", "One merchant named the failure mode on 6 December 2026 in a sentence worth "
         "pinning above the desk: the inventory history now shows a correction instead of "
         "the update that never arrived. That is what a bare approval does. It replaces "
         "the symptom with a clean number and buries the cause."),
  ]},

 {"h": "Counting a store that is still selling",
  "blocks": [
   ("p", "Shopify is straight about this. Inventory adjusts in real time as sales "
         "complete, so if a sale happens after a product is counted but before its "
         "session is submitted, the adjustment shows a small discrepancy. Its advice is "
         "to count during closed hours or low-traffic periods, submit each session as "
         "soon as its zone is done, and pause inter-location transfers during the count "
         "window so the same unit is not counted twice in two places. It also sets a "
         "sensible recount rule: anything with a variance over 5 percent gets physically "
         "recounted before you believe it."),
   ("p", "A merchant in the cycle counts thread said the same thing more bluntly on 18 "
         "August 2026: if you run a stock take without freezing the SKUs, you're counting "
         "something that's still moving. For a shop that closes, closing is the answer. "
         "For a warehouse that ships six days a week, freezing the whole catalog is not "
         "on offer, so the count has to be sliced into zones narrow enough to finish and "
         "submit inside an hour."),
   ("p", "If you write counts through the API rather than the admin, the mechanics matter. "
         "Counts belong in on_hand, not available, because available is a derived "
         "sellable number and on_hand is what a person on a ladder can see. Use "
         "compare-and-set: changeFromQuantity states the quantity you expected, and a "
         "mismatch fails the call with CHANGE_FROM_QUANTITY_STALE rather than quietly "
         "overwriting a sale that landed mid-count. From version 2026-04, omitting "
         "changeFromQuantity returns an error and you have to pass null on purpose to opt "
         "out, and the idempotency key is required through the @idempotent directive. "
         "Shopify's guidance on inventorySetQuantities is to only use this mutation if "
         "calling on behalf of a system that acts as the source of truth for inventory "
         "quantities, which during a count is exactly what your count sheet is. A poster "
         "in the same thread described the failure: sales landing during a multi-day count "
         "produced failures or silent errors until they re-read live quantities "
         "immediately before applying each batch."),
  ]},

 {"h": "Stocky left in August and took the stocktake history with it",
  "blocks": [
   ("p", "If counting on Shopify feels harder than it did last year, it is. Stocky was "
         "removed from the Shopify App Store on 2 February 2026 so it cannot be "
         "reinstalled, and it stopped working on 31 August 2026, along with its APIs. "
         "Read-only export access lasts at least 90 days past that date, which for most "
         "stores has now run out."),
   ("p", "Shopify's transition page maps most of Stocky onto native features, and for "
         "transfers and purchase orders the mapping is fair. For counting it says to use "
         "admin stock counts for planned full-location or cycle counts, and for anything "
         "larger it describes an offline CSV export, count, and import. On history it is "
         "explicit: you can't reference specific historic Stocky purchase orders or "
         "stocktakes in Shopify. Suppliers can't be exported from Stocky at all. "
         "Stocktake history and historical cost data do not move automatically."),
   ("p", "The community reaction was not subtle. On the thread announcing the shutdown a "
         "merchant wrote that Shopify does not offer all that Stocky does so that is not "
         "an option, with others listing what they had lost: order forecasting, receiving "
         "reports, average cost updates on receipt, printing price labels from a purchase "
         "order, barcode-based full-store counts. A poster in the cycle counts thread "
         "summarized the gap in one line in August 2026: Shopify natively handles "
         "transfers, purchase orders, adjustments and historical reporting, but not "
         "counting."),
  ]},

 {"h": "Most of the gap is not theft",
  "blocks": [
   ("p", "Shrinkage is the word the books want and it is usually the wrong one. Before you "
         "write 63 units off to loss, note that every one of these produces exactly the "
         "same signature, a count lower than the system, and only one of them is a "
         "security problem."),
   ("p", "A return refunded but never restocked. Damaged stock pulled off the shelf and "
         "never written off. A transfer marked complete before anybody received the box. "
         "An order edit that removed a line item and never put the unit back. A unit sold "
         "in a channel that writes back late, or not at all. A variant with two barcodes "
         "where half the units were counted against the wrong one. A product that could "
         "not be found in POS during the count because it was never assigned to that "
         "location, which Shopify tells you to note on paper and fix in the admin "
         "afterwards, and which in practice gets counted as zero."),
   ("p", "The one that hides best is location drift. As a merchant put it on 29 November "
         "2026, nothing looks wrong in a total-inventory report, because the total isn't "
         "wrong. The units exist and they are in the wrong building, which is why a "
         "single-location count can only ever tell you half of the story. Another poster "
         "in the same thread made the point about the opposite case on 5 September 2026: "
         "phantom stock, a unit that is in Shopify and not on the shelf, is found only by "
         "counting, because no report holds the information."),
   ("p", "This is the work. Not counting, which four people with scanners can do on a "
         "Sunday, but taking 63 lines of variance and splitting them into the four or "
         "five stories that produced them, because a return that was never restocked is a "
         "process fix, a transfer received on trust is a training fix, and only what is "
         "left over is loss."),
  ]},
]

PLAYBOOK_TRIGGER = ["On every stock count,", "and on every variance it turns up"]

PLAYBOOK_STEPS = [
    ("Rank", "Rank what to count by what it costs you to be wrong",
     ["Rank what to count by", "what it costs you to be wrong"],
     "Nobody needs the whole catalog counted every quarter. Rank SKUs by value times "
     "velocity times how often they have drifted before, and the top tenth will hold most "
     "of your exposure. That turns one impossible annual shutdown into a rolling weekly "
     "count of 200 lines that fits inside normal trading hours."),

    ("Snapshot", "Snapshot the expected quantity before anybody counts",
     ["Snapshot the expected", "quantity before anybody counts"],
     "Write down what Shopify believes, per variant per location, at the minute counting "
     "starts. This is the single step that makes everything after it possible, because "
     "approving the count destroys that number and there is no undo and no export. Stamp "
     "the snapshot with a count session id you will reuse later."),

    ("Fence", "Fence the SKUs you are counting",
     ["Fence the SKUs you", "are counting"],
     "Count during closed or quiet hours, pause inter-location transfers for the window, "
     "and slice the count into zones small enough that each session is submitted within "
     "the hour. If the shelf cannot be frozen, record the exact start and end time per "
     "zone, because every sale inside that window is a line you will otherwise mistake "
     "for shrinkage."),

    ("Count", "Count On hand, in sessions that submit",
     ["Count On hand, in", "sessions that submit"],
     "On hand, never Available, because Available nets out committed and unavailable units "
     "that are physically sitting right there. Keep Quick count sessions under the 1,000 "
     "variant cap and submit each zone as it finishes. Recount anything over 5 percent "
     "variance before it goes anywhere near an approval screen."),

    ("Explain", "Explain every variance before you approve",
     ["Explain every variance", "before you approve"],
     "For each line, pull what moved in the count window: orders, refunds without a "
     "restock, returns still open, transfers received, order edits, damages logged, channel "
     "writebacks. Match the gap to the movement. What matches is a process defect with an "
     "owner. What is left after that is the only number that deserves to be called loss."),

    ("Write", "Write the adjustment with a reason and a reference",
     ["Write the adjustment with", "a reason and a reference"],
     "Never let an adjustment land as Manually adjusted. Pick the reason that is true: "
     "Inventory manually counted, Items restocked, Damaged, Theft or loss. Through the API "
     "use compare-and-set and put the count session id in referenceDocumentUri, which shows "
     "up in the adjustment history and in the Analytics report, so six months later the "
     "entry still names the count it came from."),

    ("Keep", "Keep the count somewhere you can still read it",
     ["Keep the count somewhere", "you can still read it"],
     "One row per variant per count: expected, counted, variance, value, cause, owner, and "
     "the fix. Shopify cannot export a stock count and shows only 180 days of per-variant "
     "history, one variant at a time, so if you do not keep this file the trend does not "
     "exist. The trend is the whole reason to count more than once."),
]

AI_SECTION = {"h": "Where AI earns its place",
  "blocks": [
   ("p", "The counting is solved. Scanners and the POS app handle it, and nothing about "
         "incrementing a number needs intelligence. What has never been solved is the "
         "half hour after the count, when somebody has to look at 63 variances and decide "
         "what each one means, and that half hour is the reason stores write the whole "
         "thing off to shrinkage and move on."),
   ("p", "Attribution is a reading problem, which is why rules engines have always been "
         "bad at it. The evidence for one missing unit is spread across an order timeline, "
         "a refund with no restock, a transfer marked received by a name, a note on a "
         "damage log, a 3PL email and an adjustment entry that says nothing but "
         "correction. A model can read all of that for one SKU in a second and write the "
         "sentence a person would have written: three of these five went out on the "
         "exchange that was refunded on 14 November and never restocked, one was in the "
         "transfer somebody received on trust on the 19th, and one is unexplained."),
   ("p", "The second thing it does is classify at volume. Sixty-three unexplained lines "
         "sorted into process defect, timing artifact, data defect and genuine loss, each "
         "with its evidence attached, turns an argument into a work list. Most teams find "
         "the genuine loss column is a fraction of what they had been writing off, and "
         "that the biggest single bucket is returns that were refunded without a restock."),
   ("p", "The third is pattern across counts, which no single count can show. The same "
         "three SKUs light every quarter is not shrinkage, it is a receiving error or a "
         "pack-out that puts two units in one box. One location drifting while the others "
         "stay clean is a person or a process. Those findings are worth more than the "
         "units, because they stop the next count coming back light."),
   ("p", "Two limits worth stating. The model proposes a cause and a human approves the "
         "count, because approval is irreversible and a confident wrong attribution is "
         "worse than an honest unknown. And anything holding inventory write access should "
         "use compare-and-set and a complete log, since the whole point of the exercise is "
         "to stop numbers changing without a name on them."),
  ]}

CLOSING = {"h": "Do this before your next count",
  "blocks": [
   ("p", "Three things, about twenty minutes, nothing to install."),
   ("p", "Find your last count. If it was approved, note that you cannot now retrieve what "
         "the variance was per line, and that this is the normal state of affairs rather "
         "than something you did wrong. Then look at how the resulting adjustments are "
         "labeled. If most of them read Manually adjusted or Inventory correction, your "
         "count produced a number and no information."),
   ("p", "Take last month's refunds and check how many have a matching restock. This is "
         "the single largest source of phantom stock in most stores, it is invisible in "
         "every total, and it is a five-minute query that usually explains a double-digit "
         "slice of the gap you were about to call theft."),
   ("p", "Then pick your top 200 SKUs by value times velocity and put a weekly rolling "
         "count of 40 of them on the calendar. Five weeks covers the list, you never close "
         "the store, and by the second pass you have the one thing an annual stocktake can "
         "never give you, which is a trend."),
  ]}

READING_CALLOUT = {
  "lead": "Two companion pieces if this one landed:",
  "links": [
    ("how-to-stop-your-shopify-inventory-changing-by-itself.html",
     "the stock count that changes overnight",
     "on counts that move without anybody touching them, and"),
    ("how-to-catch-shopify-order-edits-that-never-restock-the-item.html",
     "the order edit that never restocks the item",
     "on one of the quietest sources of the gap you are about to count."),
  ]}

RELATED = [
    ("how-to-stop-your-shopify-inventory-changing-by-itself.html", "research", 11,
     "How to stop your Shopify inventory changing by itself",
     "Shopify stock counts that rise, reset to zero, or refill sold-out items on their own. The AI playbook that puts a name and a timestamp on every unit that moves.",
     "AUG&nbsp;22"),
    ("how-to-catch-shopify-order-edits-that-never-restock-the-item.html", "research", 12,
     "How to catch Shopify order edits that never restock the item",
     "Remove a line item in the Shopify admin and the unit restocks. Remove it through the API and it does not. The AI playbook that checks the shelf.",
     "DEC&nbsp;04"),
    ("how-to-catch-shopify-inventory-transfers-that-never-get-received.html", "research", 13,
     "How to catch Shopify inventory transfers that never get received",
     "Stock in an unreceived Shopify transfer counts as incoming, not available, so your storefront says sold out. The AI playbook that catches the stalled ones.",
     "OCT&nbsp;24"),
]

FAQ = [
 ("How do you do a stocktake on Shopify now that Stocky is gone?",
  "You create a stock count in the Shopify admin on a desktop browser, scope it to one "
  "location, add products by collection or CSV, and staff count it on a POS device at a "
  "location with POS Pro, after which a manager approves the results. You can't create a "
  "stock count in the Shopify app or in Shopify POS, and the count covers individual "
  "inventory items rather than bundles. For catalogs too large for that, Shopify's own "
  "transition guidance describes an offline CSV export, count and import. Stocky was "
  "removed from the App Store on 2 February 2026 and stopped working on 31 August 2026, "
  "and its stocktake history does not move across: Shopify states that you can't reference "
  "specific historic Stocky purchase orders or stocktakes in Shopify."),

 ("Can you export a Shopify stock count or its variance report?",
  "No. Shopify states plainly that you can't duplicate a stock count, and you can't export "
  "your stock counts. The variance is visible while the count sits in Review and becomes "
  "your new on-hand number the moment you approve it, and when you approve a count, your "
  "inventory levels are updated and can't be undone. The nearest substitute afterwards is "
  "the inventory adjustment changes report, which filters by SKU, location, staff member, "
  "app and adjustment reason, but it reports adjustments rather than the count that caused "
  "them. If you want a per-line record of expected, counted and variance, you have to "
  "snapshot the expected quantities yourself before counting starts and keep that file "
  "outside Shopify."),

 ("Should a stock count write to On hand or Available?",
  "On hand. Shopify's POS documentation says staff need to count On hand inventory when "
  "performing a Quick count, and that On hand includes Committed, Unavailable and Available "
  "units. Available is a derived sellable figure that nets out units already committed to "
  "orders and units marked unavailable, so a person counting the shelf is counting On hand "
  "whether they know it or not. Through the Admin API the quantity names are available, "
  "on_hand, committed, incoming, reserved, damaged, safety_stock and quality_control, and "
  "committed cannot be adjusted or moved because Shopify manages it from order activity. "
  "Writing a physical count into available is the most common way a count makes a store's "
  "numbers worse."),

 ("How do you stop sales during a count from looking like shrinkage?",
  "Narrow the window and prove the window. Shopify advises counting during closed hours or "
  "low-traffic periods, submitting each session as soon as its zone is done, and pausing "
  "inter-location transfers so the same unit is not counted in two places, and it notes "
  "that a sale completing after a product is counted but before its session is submitted "
  "will show as a small discrepancy. Record the start and end time of each zone so every "
  "order inside it can be reconciled rather than guessed at. Through the API, use "
  "compare-and-set: changeFromQuantity declares the quantity you expected and a mismatch "
  "fails with CHANGE_FROM_QUANTITY_STALE instead of overwriting a sale, and from version "
  "2026-04 omitting it returns an error, so opting out has to be deliberate."),

 ("Can Shopify Flow run or react to a stock count?",
  "No. Of the 84 Shopify-built triggers, the inventory-related ones are Inventory item "
  "created, Inventory item deleted, Inventory transfer completed, Inventory transfer ready "
  "to ship, Product variant back in stock, Product variant out of stock, and Product "
  "variant inventory quantity changed. None of them fires on a stock count being created, "
  "submitted or approved, so Flow cannot schedule a count, cannot hold one for review and "
  "cannot read a variance. Product variant inventory quantity changed will fire on the "
  "adjustments an approved count produces, which is useful for alerting after the fact but "
  "arrives with no idea that a count was the cause."),

 ("Can AI tell you why a Shopify stock count came out short?",
  "That is the part worth automating, because the counting already works and the "
  "attribution never has. A model reads, per short SKU, the orders in the count window, "
  "the refunds with no matching restock, the open returns, the transfers received and by "
  "whom, the order edits that removed a line, the damage log and the channel writebacks, "
  "and returns a sentence naming where the units went and how confident it is. Sixty-odd "
  "unexplained lines become four or five stories with owners, and only the genuine residual "
  "is written off as loss. Two things stay with people: a human approves the count, because "
  "approval cannot be undone, and anything with inventory write access uses compare-and-set "
  "and keeps a full log, since the point of the exercise is to stop quantities moving "
  "without a name attached."),
]

# One-line summary, used verbatim in the feed description and the llms.txt
# "Articles" list, so the two renditions cannot drift.
SUMMARY = (
 "A Shopify stock count produces one thing worth keeping, the variance and its cause, and "
 "that is the one thing Shopify does not keep. Counts are created in the admin on a desktop "
 "browser, since you can't create a stock count in the Shopify app or in Shopify POS; "
 "counting on a device needs POS Pro and the Perform inventory counts permission; a count "
 "covers one location and individual inventory items rather than bundles; you cannot assign "
 "it to specific staff; and a barcode assigned to more than one product returns an error. "
 "Then the three sentences that decide everything: when you approve a count, your inventory "
 "levels are updated and can't be undone, a cancelled count can't be reopened, and you "
 "can't duplicate a stock count, and you can't export your stock counts, which means the "
 "native tool can neither become a recurring cycle count nor a trend. Quick count, shipped "
 "on 23 October 2025, adjusts up to 1,000 variants in a single counting session and then "
 "banners you to submit and start a new session, writes through with no review step, "
 "requires staff to count On hand inventory where On hand includes Committed, Unavailable "
 "and Available, and gates on a Manage inventory permission that applies to the logged-in "
 "user, not to the staff member who enters a PIN. Afterwards the evidence lives in the "
 "per-variant adjustment history, where you can view only the last 180 days and you can't "
 "view the inventory adjustment history for all of the variants simultaneously, which a "
 "community poster on 2 September 2026 described as per-variant, one at a time, so nobody "
 "reviews it and a miscount contradicts no screen. Reason codes exist and are barely used: "
 "Set to with a reason writes Inventory correction, Inventory manually counted, Inventory "
 "received, Items restocked, Damaged, Theft or loss or Promotion or donation, while no "
 "reason writes Manually adjusted, and the inventory adjustment changes report filters by "
 "SKU, location, staff member, app and adjustment reason. Stocky left the App Store on 2 "
 "February 2026 and stopped working on 31 August 2026 with at least 90 days of read-only "
 "export after, and Shopify states you can't reference specific historic Stocky purchase "
 "orders or stocktakes in Shopify, suppliers can't be exported from Stocky, and stocktake "
 "and historical cost data do not move automatically, which is why a merchant replied that "
 "Shopify does not offer all that Stocky does so that is not an option. Shopify Flow cannot "
 "help: none of its 84 triggers fires on a count. Counting a trading store needs the window "
 "fenced, since a merchant on 18 August 2026 noted that without freezing the SKUs you're "
 "counting something that's still moving, and API writes belong in on_hand with "
 "compare-and-set, where changeFromQuantity mismatches fail as CHANGE_FROM_QUANTITY_STALE "
 "and from 2026-04 omitting it is an error. Most of the gap is not theft: returns refunded "
 "without a restock, damages never written off, transfers received on trust, order edits "
 "that never restocked, late channel writebacks, duplicate barcodes, and products never "
 "assigned to the counting location, plus location drift, where as one merchant put it on "
 "29 November 2026 nothing looks wrong in a total-inventory report, because the total isn't "
 "wrong. The playbook: rank what to count by what it costs you to be wrong, snapshot the "
 "expected quantity before anybody counts, fence the SKUs you are counting, count On hand "
 "in sessions that submit, explain every variance before you approve, write the adjustment "
 "with a reason and a reference, and keep the count somewhere you can still read it. By "
 "Priya Singh, 2026-12-07."
)
