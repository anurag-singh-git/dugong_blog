# -*- coding: utf-8 -*-
"""Content for Dispatch Nº 155, 2026-12-05."""

SLUG = "how-to-catch-shopify-orders-that-miss-their-fulfill-by-date"
DATE = "2026-12-05"
DATE_HUMAN = "DEC 5, 2026"
DATE_CARD = "DEC 5"
ISSUE = 155
MINUTES = 12
TITLE_TAG = "Catch Shopify orders past their fulfill by date | Dugong"
NAME = "How to catch Shopify orders that blow past their fulfill by date"
H1_HTML = "How to catch Shopify orders that blow past their <em>fulfill by</em> date"
SHORT_NAME = "The ship date your store never flags"
GUIDE_SLUG = "shopify-shipping-and-fulfillment-automation"
GUIDE_NAME = "Shopify shipping and fulfillment automation"

META_DESC = ("Shopify works out your Fulfill by date, prints it on the order, then never "
             "mentions it again. No filter, no trigger. The AI playbook that runs the clock.")

DEK = ("Shopify works out the date you promised to ship by, writes it on the order, and then "
       "never mentions it again. The first person who notices the deadline passed is usually "
       "the customer.")

ABSTRACT = ("Shopify calculates a Fulfill by date for every order from the fulfillment time in "
            "your shipping settings and shows it on the order index and the order details page. "
            "That is where it stops.")

KEYWORDS = ("shopify fulfill by date, shopify late order alert, shopify orders not shipped on time, "
            "shopify unfulfilled orders report, shopify fulfillment sla, filter shopify orders by age, "
            "shopify flow scheduled time trigger, fulfillmentordersetfulfillmentdeadline, "
            "shopify order aging alert, shopify processing time missed")

ENTITIES = [
    ("Shopify", "Q7501150", "https://en.wikipedia.org/wiki/Shopify"),
    ("Order fulfillment", "Q1473552", "https://en.wikipedia.org/wiki/Order_fulfillment"),
    ("E-commerce", "Q484847", "https://en.wikipedia.org/wiki/E-commerce"),
    ("Business process automation", "Q5001911", "https://en.wikipedia.org/wiki/Business_process_automation"),
]

CITATIONS = [
    ("Shopify Help Center | Getting started with fulfillment time and delivery dates",
     "https://help.shopify.com/en/manual/fulfillment/setup/delivery-expectations/overview"),
    ("Shopify Help Center | Setting up automated delivery dates",
     "https://help.shopify.com/en/manual/fulfillment/setup/delivery-expectations/automated-delivery-dates"),
    ("Shopify Help Center | Filtering orders",
     "https://help.shopify.com/en/manual/fulfillment/managing-orders/viewing-orders/filtering-orders"),
    ("Shopify Help Center | Searching orders",
     "https://help.shopify.com/en/manual/fulfillment/managing-orders/viewing-orders/searching-orders"),
    ("Shopify Help Center | Triggers in Shopify Flow",
     "https://help.shopify.com/en/manual/shopify-flow/reference/triggers"),
    ("Shopify Help Center | Schedules, get data, and looping workflows in Shopify Flow",
     "https://help.shopify.com/en/manual/shopify-flow/getting-started/concepts/advanced-workflows"),
    ("Shopify Dev | FulfillmentOrder object, GraphQL Admin API",
     "https://shopify.dev/docs/api/admin-graphql/latest/objects/FulfillmentOrder"),
    ("Shopify Dev | fulfillmentOrdersSetFulfillmentDeadline mutation, GraphQL Admin API",
     "https://shopify.dev/docs/api/admin-graphql/latest/mutations/fulfillmentOrdersSetFulfillmentDeadline"),
    ("Shopify Dev | orders query, GraphQL Admin API",
     "https://shopify.dev/docs/api/admin-graphql/latest/queries/orders"),
    ("Shopify Dev | Fulfillment order has a new fulfill_by field",
     "https://shopify.dev/changelog/fulfillment-order-has-a-new-fulfill_by-field"),
    ("Shopify Changelog | Scheduled time trigger and get data actions in Flow",
     "https://changelog.shopify.com/posts/shopify-flow-new-scheduled-time-trigger-get-data-actions-and-tools-for-working-with-lists-available"),
    ("Shopify Community | How to set up automatic alerts for late order fulfillment?",
     "https://community.shopify.com/t/how-to-set-up-automatic-alerts-for-late-order-fulfillment/171438"),
    ("Shopify Community | Flow automation of a summary notification for orders not shipped within a certain time",
     "https://community.shopify.com/t/flow-automation-of-receiving-summary-notification-mail-for-orders-not-shipped-within-a-certain-time/245028"),
    ("Shopify Community | Adjust the fulfill date on placed orders and sort the order list by it",
     "https://community.shopify.com/t/update-adjust-fulfill-date-on-placed-orders-and-then-sort-the-list-of-orders-by-fulfillment-date/299441"),
]

OPENERS = [
    "An order lands at four on a Friday afternoon. Your shipping settings say two "
    "business days, so Shopify works out a Fulfill by date of Tuesday and writes it "
    "on the order. On Thursday morning the customer emails to ask whether it has "
    "shipped yet.",

    "Nobody ignored it. It sat in the unfulfilled queue the entire time, in among "
    "three hundred other unfulfilled orders, and not one of them looked any later "
    "than any other. The queue is sorted by the day the order arrived, which is the "
    "one fact nobody was unsure about.",

    "Shopify knew. It did the arithmetic, printed the answer on the order, and then "
    "did nothing else with it. No filter, no sort, no trigger, no alert, no digest. "
    "The deadline is a label, not a clock.",
]

SHORT_ANSWER = [
    "Shopify calculates a Fulfill by date for every order from the fulfillment time in "
    "your shipping settings, and shows it on the order index and the order details page.",

    "That is where it stops. The orders page offers twenty four filters and not one of "
    "them is Fulfill by or order age, and its only date filter sorts on when the order "
    "was placed. The Admin API's order query accepts forty two filter fields and the "
    "deadline is not one of them. Flow publishes eighty four triggers, seventeen of them "
    "about fulfillment orders, and none of them fires when a deadline passes.",

    "So the promise is computed, displayed, and then orphaned. The working answer is to "
    "hold the clock yourself: stamp a deadline onto every order as it arrives, measure "
    "against it continuously, and escalate before it expires rather than reporting on it "
    "a week later. Shopify will tell you the date. It will never tell you the time is up.",
]

SECTIONS = [
 {"h": "Shopify does the arithmetic, then drops it",
  "blocks": [
   ("p", "Start with where the date comes from, because most merchants set this once and "
         "never look at it again. In your fulfillment settings you give Shopify a "
         "fulfillment time, chosen from same business day, next business day, two business "
         "days, or a custom window of three to forty business days or one to eight weeks."),
   ("p", "Shopify's own overview page lists what that number is used for, and the third "
         "item on the list is the one worth underlining: it sets the Fulfill by date in "
         "the order index and order details page. So your shipping promise is not a line "
         "in your help center. It is a computed field, per order, rendered in two places "
         "in your admin."),
   ("p", "The second use is the one your customer meets. The same fulfillment time feeds "
         "the estimated delivery information shown at checkout, in accelerated checkouts "
         "such as Shop Pay, in the order confirmation email, and on the thank you and "
         "order details pages. If you are on automated delivery dates, Shopify is blunt "
         "about where the numbers come from: the predictions use your fulfillment history "
         "to calculate when orders will arrive."),
   ("p", "Read those two facts next to each other, because together they are the whole "
         "argument. Shopify quotes your shipping speed to strangers at checkout, tunes the "
         "quote using how fast you actually shipped last month, and writes the resulting "
         "deadline onto every order. And the help page that explains all of it has nothing "
         "whatsoever to say about what happens when you miss one. On a late, damaged or "
         "incorrect order the documentation's position is that it is your responsibility to "
         "resolve the issue directly with the customer."),
  ]},

 {"h": "The deadline is in the API. It is not in your filters.",
  "blocks": [
   ("p", "This is not a case of Shopify never having modelled the problem. It modelled it "
         "properly."),
   ("p", "Every fulfillment order carries a <code>fulfillBy</code> field, described in the "
         "GraphQL Admin API as the latest date and time by which all items in the "
         "fulfillment order need to be fulfilled. It has a sibling, <code>fulfillAt</code>, "
         "the date and time at which the fulfillment order will be fulfillable, which is "
         "how scheduled orders hold themselves back. There is a mutation whose entire job "
         "is to write the deadline: <code>fulfillmentOrdersSetFulfillmentDeadline</code>, "
         "which sets the latest date and time by which the fulfillment orders need to be "
         "fulfilled, takes a required <code>fulfillmentDeadline</code> and a list of "
         "fulfillment order IDs, and asks for a write scope plus the "
         "<code>fulfill_and_ship_orders</code> permission."),
   ("p", "The field is old enough to have a history. The changelog that introduced "
         "<code>fulfill_by</code> in September 2021 explains it with an example: a three "
         "to five day processing time and an order placed on September 1 gives a fulfill "
         "by date of September 6, so that the order reaches the buyer inside the estimated "
         "delivery window. The deadline exists precisely to protect the promise."),
   ("p", "Now go and try to use it. The orders page in the admin offers twenty four "
         "filters: order status, payment status, fulfillment status, delivery status, "
         "return status, label status, chargeback and inquiry status, order total, delivery "
         "method, destination, address validation, number of items, total product weight, "
         "product, discount code, app, channel, B2B, payout action required, fraud risk, "
         "credit card last four, tagged with, not tagged with, and date. The date filter "
         "offers today, the last seven, thirty, ninety days, the last twelve months, or a "
         "custom range, and it filters orders by when they were placed."),
   ("p", "Fulfill by is a column. It is not a filter. Shopify's own page on searching "
         "orders lists order date and Fulfill by among the columns and does not list them "
         "among the searchable fields. You can look at the deadline one row at a time. You "
         "cannot ask for the rows where it has passed."),
   ("p", "The API tells the same story. The <code>orders</code> query accepts forty two "
         "filter fields, including <code>created_at</code>, <code>updated_at</code>, "
         "<code>processed_at</code>, <code>fulfillment_status</code> with values such as "
         "<code>unfulfilled</code>, <code>unshipped</code> and <code>on_hold</code>, and "
         "<code>fulfillment_location_id</code>. There is no <code>fulfill_by</code>. The "
         "one field that encodes the promise is readable per fulfillment order and not "
         "queryable across your queue, which means any report you build has to reconstruct "
         "the deadline from <code>created_at</code> and your own rules rather than read the "
         "one Shopify already calculated."),
  ]},

 {"h": "Eighty four triggers, and not one of them is a deadline",
  "blocks": [
   ("p", "Flow is where most merchants would reasonably expect to solve this, so it is "
         "worth being exact about the shape of the gap, which is specific rather than "
         "general."),
   ("p", "Flow's trigger reference runs to eighty four triggers. Seventeen of them are "
         "about fulfillment orders, and they are not a thin set: fulfillment order placed "
         "on hold, holds released, canceled, merged, split, moved, rescheduled, ready to "
         "fulfill, line items prepared for pickup, line items prepared for local delivery, "
         "the three cancellation request states, the three fulfillment request states, and "
         "fulfillment service failed to complete fulfillment. The order triggers add order "
         "created, paid, fulfilled, cancelled, deleted, risk analyzed and transaction "
         "created."),
   ("p", "Every one of those fires when something happens. Lateness is the absence of "
         "something happening, and no event model catches an absence. There is no "
         "fulfillment order deadline passed, no order unfulfilled for N days, no fulfill "
         "by missed. The closest Flow comes is fulfillment order rescheduled, which tells "
         "you the deadline moved and never tells you it expired."),
   ("p", "This is the same shape as a gap worth knowing about from the other direction: "
         "Shopify models holds, splits and reschedules in detail because each of them is a "
         "thing somebody did. Nothing in the model represents a Tuesday that came and went."),
  ]},

 {"h": "The workaround everyone builds, and the day it breaks",
  "blocks": [
   ("p", "There is a route through Flow, and it is the one every thread on this eventually "
         "arrives at. Flow has a Scheduled time trigger, which starts a workflow on a clock "
         "rather than on a commerce event, and a set of get data actions that query your "
         "shop. When they shipped in January 2023 the trigger ran at most once an hour and "
         "was limited to the Plus and Advanced plans. Today Shopify's documentation says it "
         "can run as frequently as every ten minutes, with hourly, daily, weekly or monthly "
         "recurrence."),
   ("p", "So you schedule a workflow, use get order data with a hand written query for "
         "unfulfilled orders created before a cutoff, and email yourself the list. That "
         "works. It works well enough that it is the right answer for a store doing twenty "
         "orders a day, and you should build it this afternoon if you have nothing."),
   ("p", "Two things are worth knowing before you rely on it."),
   ("p", "The first is the cap. Shopify's page on advanced workflows states that get data "
         "actions can only run on lists up to 100 items long. A queue of ninety late orders "
         "reports cleanly. A queue of a hundred and forty reports a hundred, silently, and "
         "the forty you never see are the oldest or the newest depending on your sort. The "
         "report fails on exactly the day that caused the problem, which is the worst "
         "property a monitor can have."),
   ("p", "The second is that the deadline is not in the query, so you are not measuring the "
         "promise. You are measuring order age and calling it the promise. Those are the "
         "same number only while every order in your catalog carries the same fulfillment "
         "time, ships from one location, and never goes on hold. The moment you have a "
         "made to order line with a ten day window next to stock that goes out same day, a "
         "single <code>created_at</code> cutoff is wrong in both directions at once: it "
         "screams about custom work that is perfectly on time and says nothing about the "
         "in stock order that is two days over."),
  ]},

 {"h": "What merchants built instead",
  "blocks": [
   ("p", "The community record on this is unusually clear, partly because the question gets "
         "asked in almost the same words every year or so."),
   ("p", "In November 2022 a merchant asked for exactly this: an automated alert of orders "
         "that do not have the order status of fulfilled, checked daily, so late fulfillment "
         "could be caught early. The reply explained that running a workflow daily needed "
         "scheduling and unfulfilled order retrieval that were then in limited release for "
         "Plus merchants and available by contacting support. Four weeks later the merchant "
         "came back to say they had gone and done it in Zapier."),
   ("p", "In August 2023 another merchant wanted an email at the end of the day for orders "
         "that are not sent within the shipping period. The answer was a hand built advanced "
         "query filtering on <code>created_at</code> against the workflow's scheduled run "
         "time, with a warning attached that timezones may mean you need to adjust the time "
         "part, and advice to test it against expected results before trusting it. When the "
         "merchant came back wanting to exclude one carrier by name and one payment method "
         "by name, the answer was that the payment method probably only allows searching by "
         "ID, so you might not be able to do that in the query."),
   ("p", "In February 2024 a third merchant asked to adjust the fulfillment date on placed "
         "orders and then sort the order list by it. The first reply was that Shopify does "
         "not have a built in feature for this. The second pointed out that you can sort "
         "fulfilled orders by their Fulfilled at date, which is a genuinely useful answer to "
         "a different question: it tells you when things went out, after they went out."),
   ("p", "Three merchants, three years apart, asking for a clock on a field Shopify "
         "calculates for them. Each one ended up outside the platform or inside a query "
         "someone else had to debug for them."),
  ]},

 {"h": "What a quiet late order actually costs",
  "blocks": [
   ("p", "It is tempting to file this under tidiness. It is not, for three reasons that "
         "compound."),
   ("p", "The first is that the promise is already made. The fulfillment time you set is "
         "quoted at checkout and repeated in the confirmation email, so a missed deadline is "
         "not an internal slip. It is a published commitment that did not hold, and the "
         "customer has it in writing in their inbox."),
   ("p", "The second is the feedback loop. Automated delivery dates use your fulfillment "
         "history to predict arrival, so a quarter of quietly late shipping does not stay "
         "quiet. It comes back as slower dates quoted to every future shopper at the moment "
         "they are deciding whether to buy. Lateness you never measured still gets priced in."),
   ("p", "The third is who finds out first. If the deadline passes with no alert, the next "
         "event in the sequence is a customer email, which arrives in support rather than in "
         "fulfillment, costs a reply and usually a discount, and converts an operations "
         "problem into a service problem at roughly ten times the price. Every store already "
         "pays this. Almost none of them have the number."),
  ]},
]

PLAYBOOK_TRIGGER = ["On order created,", "and every ten minutes after"]

PLAYBOOK_STEPS = [
    ("Stamp", "Stamp the promise on the order",
     ["Stamp the promise on", "the order"],
     "Do not infer the deadline later from the order date. Write it down when the order "
     "arrives, as a date you own, derived from the slowest line on the order rather than "
     "from the store default. A made to order item with a ten day window and a stocked "
     "item with a one day window in the same cart have one honest deadline between them, "
     "and it is the later one. Where you can, write it back to the fulfillment order with "
     "the deadline mutation so the admin and your monitor agree on the same number."),

    ("Start", "Start the clock in business hours, not wall hours",
     ["Start the clock in", "business hours, not", "wall hours"],
     "Two business days from four on Friday is Tuesday, not Sunday. Your store's timezone, "
     "your weekends, your holidays and your carrier cutoff all belong in this calculation, "
     "and this is the step every hand written query gets wrong. The warning attached to the "
     "2023 community answer, that timezones may mean you need to adjust the time part, is "
     "the whole of it: a cutoff written in UTC against a store that closes at five local "
     "is wrong twice a year and quietly wrong the rest of the time."),

    ("Escalate", "Escalate before the deadline, not after",
     ["Escalate before the", "deadline, not after"],
     "A report of yesterday's misses is a post mortem. The useful alert fires while the "
     "order can still make it, which means a ladder rather than a single threshold: a "
     "nudge at seventy five percent of the window, a named owner at ninety, a page at the "
     "deadline itself. Anything that only tells you after the fact is measuring your "
     "failure rate rather than reducing it."),

    ("Name", "Name the reason it is late",
     ["Name the reason it", "is late"],
     "Late is not a cause. The order is on hold, the item is out of stock at the assigned "
     "location, the fulfillment request went to a third party service that has not accepted "
     "it, the payment is still pending, the address failed validation, or nobody picked it. "
     "Those six go to six different people. An alert that says order 10492 is late goes to "
     "nobody in particular, which in practice means it goes nowhere."),

    ("Tell", "Tell the customer before they ask",
     ["Tell the customer", "before they ask"],
     "The deadline you are about to miss is the one you quoted them. A short message sent "
     "before the date passes, naming the new date, costs you nothing and removes the "
     "support ticket, the discount and the review. Sent after, the same message is an "
     "apology. The order of those two events is most of the difference in what lateness "
     "costs you."),

    ("Survive", "Survive the day that breaks the report",
     ["Survive the day that", "breaks the report"],
     "Whatever you build has to hold when the late queue is four hundred rather than four, "
     "because that is the day it matters. That rules out anything capped at a hundred "
     "items, anything that pages by hand, and any digest that a human has to read all of. "
     "Rank by how much of the window is left and by order value, cap what you send to a "
     "person, and keep the full list somewhere that does not need to be read to be acted on."),

    ("Count", "Count the late orders every week",
     ["Count the late orders", "every week"],
     "One number, weekly: orders shipped after their own deadline, as a percentage, split "
     "by cause and by location. That is the figure your checkout promise is implicitly "
     "claiming, and until you measure it you are quoting a number nobody has checked. Most "
     "stores that start measuring find the rate is concentrated in two SKUs and one day of "
     "the week, which is a fixable shape rather than a staffing problem."),
]

AI_SECTION = {"h": "Where AI earns its place",
  "blocks": [
   ("p", "The clock itself is plumbing, and it should be said plainly: a scheduled job, a "
         "stored deadline and a comparison is a week of work for a competent developer and "
         "there is no intelligence in it. The reason almost no store has one is not "
         "difficulty. It is that the two ends of the job are judgment, and judgment is what "
         "nobody had an afternoon for."),
   ("p", "The first end is the deadline itself. What you actually promised a given customer "
         "lives in more places than one setting: the fulfillment time on the store, the "
         "processing note on a made to order product, the cutoff in your shipping policy, "
         "the line in a B2B agreement, the reply somebody sent in support saying we will get "
         "it out Monday. A model reads those together and proposes one deadline per order, "
         "which is a different thing from a rule that applies the store default to everything "
         "and is wrong on half your catalog."),
   ("p", "The second end is the reason. Deciding why an order is sitting means reading the "
         "hold reason, the staff note, the fulfillment service's last response, the inventory "
         "position at the assigned location, and the thread with the customer, and then "
         "routing it to the one person who can move it. That is a reading problem rather than "
         "a rules problem, and it is the step that turns an alert into something that gets "
         "done."),
   ("p", "There is a third thing a model does that a threshold cannot, which is see the "
         "pattern. A count tells you forty orders shipped late last month. It does not tell "
         "you that thirty one of them contained one engraved product whose real turnaround "
         "has been four days since spring, while its deadline is still computed from the "
         "store default of two. That observation is worth more than the forty, because it is "
         "the one that fixes the next forty."),
   ("p", "The limits are worth stating. No automation ships the order, and an alert ladder "
         "pointed at a team that is genuinely at capacity is just a louder way to be late. "
         "Nothing makes Fulfill by filterable in the admin, because only Shopify can add a "
         "filter. Nothing should move a deadline without recording who moved it and why, or "
         "the number you report at the end of the quarter is one your own automation has been "
         "quietly editing."),
  ]}

CLOSING = {"h": "Do this before you close the laptop",
  "blocks": [
   ("p", "Three checks, about fifteen minutes, nothing to install."),
   ("p", "Open your orders page and look at the Fulfill by column. Count how many of the "
         "unfulfilled orders on the first screen are already past it. If the column is not "
         "there, add it, and note that you have been running without the number entirely."),
   ("p", "Then open your fulfillment settings and read the fulfillment time out loud. That "
         "is the promise being quoted at your checkout right now. Ask the person who packs "
         "whether it has been true this month. The gap between those two answers is the "
         "whole problem, and in most stores somebody already knows the number and has never "
         "been asked for it."),
   ("p", "Last, take your five most recent orders that shipped late and find out how you "
         "learned each one was late. If the answer for three of them is that the customer "
         "emailed, you do not have a monitoring gap. You have outsourced your monitoring to "
         "your customers, who are doing it accurately and charging you for it in tickets."),
  ]}

READING_CALLOUT = {
  "lead": "Two companion pieces if this one landed:",
  "links": [
    ("how-to-ship-shopify-orders-by-requested-delivery-date.html",
     "the order you ship three weeks early",
     "on shipping the queue in promise order rather than arrival order, and"),
    ("how-to-notify-customers-of-shipping-delays-on-shopify.html",
     "the delayed order no one tells your customer about",
     "on the email Shopify never sends when an order stalls."),
  ]}

RELATED = [
    ("how-to-ship-shopify-orders-by-requested-delivery-date.html", "research", 11,
     "The order you ship three weeks early",
     "The date your customer picked lands in a field the orders page cannot filter or sort. The AI playbook that ships the queue in promise order.",
     "NOV&nbsp;29"),
    ("how-to-catch-shopify-orders-stuck-in-progress.html", "research", 10,
     "The order your 3PL accepted and never shipped",
     "Shopify says In progress, your fulfillment service said yes, and nothing ships. The AI playbook that finds the stall before your customer does.",
     "NOV&nbsp;20"),
    ("how-to-notify-customers-of-shipping-delays-on-shopify.html", "research", 10,
     "The delayed order no one tells your customer about",
     "Shopify emails your customer when the order ships, never when it stalls, and Flow only alerts your staff. The AI playbook that sends the delay email itself.",
     "JUL&nbsp;22"),
]

FAQ = [
 ("Does Shopify show a Fulfill by date on orders?",
  "Yes, and most merchants have it switched on without realizing it. The fulfillment time "
  "you set in your fulfillment settings, chosen from same business day, next business day, "
  "two business days, or a custom window of three to forty business days or one to eight "
  "weeks, is used for three things, and Shopify's own overview page names the third as "
  "setting the Fulfill by date in the order index and order details page. The same number "
  "also feeds the estimated delivery information your customer sees at checkout, in "
  "accelerated checkouts such as Shop Pay, in the order confirmation email, and on the "
  "thank you and order details pages. So the deadline is real, it is computed per order, "
  "and it is visible in two places in your admin. What it is not is actionable: nothing in "
  "Shopify watches it, and nothing happens when it passes."),

 ("Can you filter Shopify orders by how long they have been unfulfilled?",
  "Not on the deadline, and not directly on age. The orders page offers twenty four "
  "filters: order status, payment status, fulfillment status, delivery status, return "
  "status, label status, chargeback and inquiry status, order total, delivery method, "
  "destination, address validation, number of items, total product weight, product, "
  "discount code, app, channel, B2B, payout action required, fraud risk, credit card last "
  "four digits, tagged with, not tagged with, and date. The date filter offers today, the "
  "last seven, thirty, ninety days, the last twelve months, or a custom range, and Shopify "
  "describes it as filtering orders by when they were placed. Fulfill by appears as a "
  "column, not as a filter, and Shopify's page on searching orders lists it among the "
  "columns rather than among the searchable fields. The nearest workable approximation is "
  "to combine the Unfulfilled fulfillment status with a custom date range that ends before "
  "today, which gives you order age rather than the promise, and is only the same thing "
  "while every product in your catalog has the same fulfillment time."),

 ("Can Shopify Flow alert you when an order is not fulfilled on time?",
  "Not from an event, because there is no such event. Flow's trigger reference runs to "
  "eighty four triggers and seventeen of those concern fulfillment orders: placed on hold, "
  "holds released, canceled, merged, split, moved, rescheduled, ready to fulfill, line "
  "items prepared for pickup, line items prepared for local delivery, the three "
  "cancellation request states, the three fulfillment request states, and fulfillment "
  "service failed to complete fulfillment. None of them is a deadline passing, because "
  "every one of them fires on something happening and lateness is the absence of something "
  "happening. The route that does exist is the Scheduled time trigger, which starts a "
  "workflow on a clock rather than on a commerce event. Shopify's documentation on advanced "
  "workflows says it can run as frequently as every ten minutes, with hourly, daily, weekly "
  "or monthly recurrence. When it launched in January 2023 it ran at most once an hour and "
  "was limited to the Plus and Advanced plans. Pair it with a get order data action and you "
  "have a scheduled sweep, which is a real answer with one real limit, described in the next "
  "question."),

 ("How do I get a daily report of unfulfilled Shopify orders?",
  "Build it on the Scheduled time trigger with a get order data action, filtering the orders "
  "query for unfulfilled orders created before a cutoff, and send yourself the result. That "
  "is the pattern Shopify's own community has been recommending since 2023, and for a store "
  "doing twenty orders a day it is the right amount of machinery. Two cautions. First, "
  "Shopify's advanced workflows documentation states that get data actions can only run on "
  "lists up to 100 items long, so the report truncates on the busy day that produced the "
  "backlog, which is the one day you needed it to be complete. Second, the cutoff is a "
  "timestamp and your promise is a business day calculation, so the two drift: the community "
  "answer that first supplied this query came with the warning that timezones may mean you "
  "need to adjust the time part, and advice to test it against expected results first. A "
  "single created_at cutoff also treats a made to order item with a ten day window exactly "
  "like stock that ships same day, so it raises orders that are fine and stays quiet about "
  "orders that are not."),

 ("What is the fulfillBy field in the Shopify API?",
  "It is the deadline, and it is the field most merchants do not know exists. On the "
  "FulfillmentOrder object in the GraphQL Admin API, fulfillBy is described as the latest "
  "date and time by which all items in the fulfillment order need to be fulfilled. Its "
  "sibling fulfillAt is the date and time at which the fulfillment order will be "
  "fulfillable, which is how scheduled fulfillment orders hold themselves back. You can "
  "write the deadline yourself with the fulfillmentOrdersSetFulfillmentDeadline mutation, "
  "which sets the latest date and time by which the fulfillment orders need to be "
  "fulfilled, takes a required fulfillmentDeadline and a list of fulfillment order IDs, and "
  "requires a write fulfillment orders scope plus the fulfill_and_ship_orders permission. "
  "The changelog that introduced fulfill_by in September 2021 gives the reasoning: a three "
  "to five day processing time on an order placed September 1 produces a fulfill by date of "
  "September 6, so the order reaches the buyer inside the estimated delivery window. The "
  "catch is that the orders query accepts forty two filter fields and fulfill_by is not one "
  "of them, so the deadline is readable one fulfillment order at a time and not queryable "
  "across your queue."),

 ("Can AI monitor Shopify fulfillment deadlines?",
  "Yes, and it is worth separating the part that needs intelligence from the part that does "
  "not. The clock is ordinary engineering: store a deadline per order, compare it to the "
  "time, raise what is over. Any competent developer builds that in a week and there is "
  "nothing clever in it. What has never been worth a person's afternoon is the judgment at "
  "either end. Working out what you actually promised for a given order means reading the "
  "store fulfillment time, the processing note on a made to order product, the shipping "
  "policy cutoff, the line in a B2B agreement, and the reply somebody sent in support saying "
  "it will go out Monday, then proposing one deadline rather than applying the store default "
  "to a catalog it does not fit. Working out why an order is sitting means reading the hold "
  "reason, the staff note, the fulfillment service's last response, the inventory position "
  "at the assigned location and the customer thread, and then routing it to the one person "
  "who can move it. A model does both, and it also spots the pattern a threshold never "
  "shows, such as thirty one of last month's forty late orders all containing the same "
  "engraved product whose real turnaround has been four days since spring. What it cannot do "
  "is ship the order, add a Fulfill by filter to the admin, or make an alert useful to a team "
  "that is genuinely at capacity. And it should never move a deadline without recording who "
  "moved it and why, or the lateness figure you report is one your automation has been "
  "quietly editing."),
]

# One-line summary, used verbatim in the feed description and the llms.txt
# "Articles" list, so the two renditions cannot drift.
SUMMARY = (
 "Shopify calculates a fulfillment deadline for every order and then does nothing with it. "
 "The fulfillment time set in a store's fulfillment settings, chosen from same business day, "
 "next business day, two business days, or a custom window of three to forty business days or "
 "one to eight weeks, is used for three things, and Shopify's own overview page names the "
 "third as setting the Fulfill by date in the order index and order details page; the same "
 "number feeds the estimated delivery information shown at checkout, in accelerated checkouts "
 "such as Shop Pay, in the order confirmation email, and on the thank you and order details "
 "pages. On automated delivery dates the predictions use your fulfillment history to "
 "calculate when orders will arrive, and on a late, damaged or incorrect order the "
 "documentation's position is that it is your responsibility to resolve the issue directly "
 "with the customer. The deadline is properly modelled in the API: FulfillmentOrder.fulfillBy "
 "is the latest date and time by which all items in the fulfillment order need to be "
 "fulfilled, fulfillAt is the date and time at which the fulfillment order will be "
 "fulfillable, and fulfillmentOrdersSetFulfillmentDeadline writes the deadline, taking a "
 "required fulfillmentDeadline and a list of fulfillment order IDs and requiring a write "
 "fulfillment orders scope plus the fulfill_and_ship_orders permission. The changelog that "
 "introduced fulfill_by in September 2021 explains it with a three to five day processing time "
 "on an order placed September 1 giving a fulfill by date of September 6. None of that is "
 "reachable from the queue: the orders page offers twenty four filters, order status, payment "
 "status, fulfillment status, delivery status, return status, label status, chargeback and "
 "inquiry status, order total, delivery method, destination, address validation, number of "
 "items, total product weight, product, discount code, app, channel, B2B, payout action "
 "required, fraud risk, credit card last four, tagged with, not tagged with and date, whose "
 "only date filter covers when orders were placed, and Shopify's page on searching orders "
 "lists order date and Fulfill by among the columns rather than the searchable fields. The "
 "orders query accepts forty two filter fields, including created_at, updated_at, processed_at, "
 "fulfillment_status and fulfillment_location_id, and no fulfill_by. Flow publishes eighty "
 "four triggers, seventeen of them about fulfillment orders, covering placed on hold, holds "
 "released, canceled, merged, split, moved, rescheduled, ready to fulfill, the pickup and "
 "local delivery preparations, the three cancellation request states, the three fulfillment "
 "request states and fulfillment service failed to complete fulfillment, and not one fires "
 "when a deadline passes, because every trigger fires on something happening and lateness is "
 "the absence of something happening. The route that exists is the Scheduled time trigger, "
 "which launched in January 2023 at most once an hour on the Plus and Advanced plans and which "
 "Shopify now documents as running as frequently as every ten minutes, paired with a get order "
 "data action; the documented cap is that get data actions can only run on lists up to 100 "
 "items long, so the report truncates on the busy day that produced the backlog. The community "
 "record is consistent: a merchant in November 2022 wanting a daily alert of orders that do "
 "not have the order status of fulfilled was told scheduling and unfulfilled order retrieval "
 "were in limited release for Plus merchants and went to Zapier four weeks later; a merchant "
 "in August 2023 wanting an email at the end of the day for orders that are not sent within "
 "the shipping period got a hand built created_at query with the warning that timezones may "
 "mean you need to adjust the time part; a merchant in February 2024 wanting to sort the order "
 "list by fulfillment date was told Shopify does not have a built in feature for this. The "
 "playbook: stamp the promise on the order, start the clock in business hours rather than wall "
 "hours, escalate before the deadline rather than after, name the reason it is late, tell the "
 "customer before they ask, survive the day that breaks the report, and count the late orders "
 "every week. By Priya Singh, 2026-12-05."
)
