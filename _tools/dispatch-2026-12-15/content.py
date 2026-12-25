# -*- coding: utf-8 -*-
"""Content for Dispatch Nº 161, 2026-12-15."""

SLUG = "how-to-stop-multiple-shipping-confirmation-emails-on-shopify"
DATE = "2026-12-15"
DATE_HUMAN = "DEC 15, 2026"
DATE_CARD = "DEC 15"
RANGE_END = "DEC 15"
ISSUE = 161
MINUTES = 10
TITLE_TAG = "Stop multiple Shopify shipping emails | Dugong"
NAME = "How to stop Shopify sending multiple shipping confirmation emails for one order"
H1_HTML = ("How to stop Shopify sending <em>multiple shipping confirmation emails</em> "
           "for one order")
SHORT_NAME = "the one order that ships in four emails"
GUIDE_SLUG = "shopify-shipping-and-fulfillment-automation"
GUIDE_NAME = "Shopify shipping and fulfillment automation"

META_DESC = ("Split an order across two locations and Shopify emails the customer twice, each "
             "email listing half the items. The AI playbook that sends one update per order.")

DEK = ("Shopify counts emails in parcels, not in orders. Every fulfillment gets its own "
       "shipping confirmation, and every one of them reads to the customer like the whole "
       "order arriving short.")

ABSTRACT = ("Shopify sends a shipping confirmation per fulfillment, not per order, and its own "
            "documentation says a customer can receive more than one shipping confirmation "
            "email. An order split across two locations therefore produces two emails, each "
            "listing part of the order, and the customer reads the first one as a short "
            "shipment.")

KEYWORDS = ("shopify multiple shipping confirmation emails, stop shopify sending two shipping "
            "emails, shopify one shipping email per order, shopify split shipment notification, "
            "shopify partial fulfillment email, consolidated shipping confirmation shopify, "
            "shopify shipping update email duplicate, turn off shopify shipping confirmation, "
            "shopify notify customer fulfillment, shopify split shipping customer confusion")

ENTITIES = [
    ("Shopify", "Q7501150", "https://en.wikipedia.org/wiki/Shopify"),
    ("Order fulfillment", "Q1473552", "https://en.wikipedia.org/wiki/Order_fulfillment"),
    ("Package tracking", "Q7122894", "https://en.wikipedia.org/wiki/Package_tracking"),
    ("Customer service", "Q1060653", "https://en.wikipedia.org/wiki/Customer_service"),
]

CITATIONS = [
    ("Shopify Help Center | Fulfilling orders individually",
     "https://help.shopify.com/en/manual/fulfillment/fulfilling-orders/single-fulfillment"),
    ("Shopify Help Center | Setting up customer notifications",
     "https://help.shopify.com/en/manual/fulfillment/setup/notifications/customer-notifications"),
    ("Shopify Help Center | Split shipping in Shopify Checkout",
     "https://help.shopify.com/en/manual/checkout-settings/split-shipping"),
    ("Shopify Help Center | Flow trigger, order fulfilled",
     "https://help.shopify.com/en/manual/shopify-flow/reference/triggers/order-fulfilled"),
    ("Shopify Help Center | Flow trigger, fulfillment created",
     "https://help.shopify.com/en/manual/shopify-flow/reference/triggers/fulfillment-created"),
    ("Shopify Help Center | Actions in Shopify Flow",
     "https://help.shopify.com/en/manual/shopify-flow/reference/actions"),
    ("Shopify Dev | FulfillmentOrder object, GraphQL Admin API",
     "https://shopify.dev/docs/api/admin-graphql/latest/objects/FulfillmentOrder"),
    ("Shopify GraphQL Admin API | OrderDisplayFulfillmentStatus",
     "https://shopify.dev/docs/api/admin-graphql/latest/enums/OrderDisplayFulfillmentStatus"),
    ("Shopify Admin GraphQL API | fulfillmentCreate mutation",
     "https://shopify.dev/docs/api/admin-graphql/latest/mutations/fulfillmentCreate"),
    ("Shopify Community | How to stop customers from getting multiple shipping emails for one order",
     "https://community.shopify.com/t/how-to-stop-customers-from-getting-multiple-shipping-emails-for-one-order/418740"),
    ("Shopify Community | Expose split fulfillment and location data in order confirmation emails",
     "https://community.shopify.com/t/expose-split-fulfillment-location-data-in-order-confirmation-emails/668318"),
    ("Shopify Community | Shopify Flow email error, customer not subscribed to marketing",
     "https://community.shopify.com/t/shopify-flow-email-error-customer-not-subscribed-to-marketing-need-alternative-solution/570799"),
    ("Shopify Community | Duplicate shipping update emails being sent",
     "https://community.shopify.com/t/duplicate-shipping-update-emails-being-sent/184740"),
]

OPENERS = [
    "A customer orders three things. Two of them sit in your main warehouse and go out on "
    "Monday. The third sits at your second location and goes out on Wednesday. Monday's email "
    "says the order is on its way and lists two items. Wednesday's email says the order is on "
    "its way and lists one. Nothing in either email mentions the other one.",

    "Thursday you get the message. They only sent part of my order. Can you check what "
    "happened to the rest. Nothing happened to the rest, the rest is in a van, and you spend "
    "six minutes explaining a shipment that went out exactly as planned.",

    "This is worth separating from the problems next door, because the operations here are "
    "fine. Every item shipped, on time, with real tracking. What failed is the telling. "
    "Shopify narrated one order as two complete ones, and the customer counted the items in "
    "front of them against the items on the invoice.",
]

SHORT_ANSWER = [
    "Shopify counts shipping emails in fulfillments, not in orders. An order splits into "
    "separate unfulfilled sections when no single location holds every item, when checkout "
    "split the items into separate shipments, or when a shipped item sits beside a pickup "
    "item. Each section is fulfilled on its own, with its own tracking number and its own "
    "notification, and the help center states the consequence plainly: a customer can receive "
    "more than one shipping confirmation email. Four parcels is four emails.",

    "The email that could have prepared them cannot say anything. Shopify works out the split "
    "at checkout, so the information exists before the customer pays, but the order "
    "confirmation template carries no native field for which items ship from where, and the "
    "order status page shows the order as confirmed until a fulfillment exists. So the first "
    "partial shipping confirmation is the first the buyer hears of any of it, and it reads "
    "like a short shipment rather than the first of two.",

    "The native controls are the wrong shape rather than missing. <code>Notify customer</code> "
    "is a per fulfillment switch, so the only thing it can buy you is silence, and silence "
    "costs more than noise. Flow sees every fulfillment and has no action that emails the "
    "buyer about one. What closes the gap is a layer that reads the whole order, decides per "
    "order whether to wait for the last parcel or to speak now, and sends one message that "
    "names what is in this box and what is still coming.",
]

SECTIONS = [
 {"h": "Why one order turns into four emails",
  "blocks": [
   ("p", "Shopify splits every order into fulfillment orders, which the developer "
         "documentation describes as an item or a group of items expected to be fulfilled from "
         "the same location. You do not create them and you cannot merge them away. Each one "
         "is a separate job in the admin, and each job carries its own tracking field and its "
         "own notification checkbox."),
   ("p", "Checkout does some of the splitting before you ever see the order. Shopify's split "
         "shipping documentation is direct about it: if a cart includes items which can't be "
         "fulfilled in a single shipment, then fulfillment splits into multiple shipments. The "
         "triggers are pre-orders, subscriptions, products shipping from different locations, "
         "products in different shipping profiles, and Buy with Prime items. None of those are "
         "edge cases. A store with two locations and a pre-order live meets most of them in a "
         "normal week."),
   ("p", "The arithmetic gets worse the more you ship. A merchant selling in bulk put the "
         "shape of it on the community forum: each case gets fulfilled and shipped separately, "
         "so an order for five cases can produce up to twenty emails. They asked for one "
         "shipping email per order, sent once everything had gone out, which is the obvious "
         "request and is not a setting."),
   ("p", "Then there is the second tier of noise. Shipping confirmation goes out when an order "
         "is fulfilled and a shipping update goes out when tracking information is updated, so "
         "anything writing tracking numbers repeatedly writes emails repeatedly. A developer "
         "reported customers getting a shipping update and a delivered notice back to back, "
         "and believed every call their app made to update a fulfillment was producing another "
         "email even when the tracking number had not changed."),
  ]},

 {"h": "The confirmation email that cannot warn anybody",
  "blocks": [
   ("p", "The fix every merchant reaches for first is the order confirmation: tell them at "
         "checkout that this order will arrive in two boxes. Shopify knows it will. The "
         "fulfillment orders are created with the order, and checkout has already priced and "
         "displayed the shipments separately."),
   ("p", "The template cannot read any of it. A merchant filed the request in August and "
         "described the gap exactly: the split data exists at checkout, the customer only sees "
         "it once fulfillment starts, and there is no native variable that exposes which items "
         "ship from which location in the confirmation email. The order status page says "
         "confirmed until a fulfillment exists, so there is nothing to look at there either."),
   ("p", "What stores do instead is paste a line of static text into the template saying items "
         "may arrive separately. It is better than nothing and it is read by nobody, because "
         "it appears on every order including the single-box ones, which teaches the customer "
         "to skip it. Generic text cannot say two boxes, cannot say which items are in each, "
         "and cannot say when the second one leaves."),
   ("p", "So the first real information the buyer gets is a shipping confirmation listing one "
         "of their three items. Read that email as a customer who has not thought about your "
         "warehouse layout once. It does not look like step one of two. It looks like you "
         "forgot something."),
  ]},

 {"h": "Turning the emails off just moves the complaint",
  "blocks": [
   ("p", "The native lever is the <code>Notify customer</code> checkbox you tick when you mark "
         "a fulfillment as fulfilled, and the help center notes it is available only when you "
         "have the customer's email address. In the API the same switch is "
         "<code>notifyCustomer</code> on <code>fulfillmentCreate</code>, and it defaults to "
         "false, which is worth knowing: if a third-party app or your 3PL creates the "
         "fulfillments, whether your customer hears anything at all is already somebody else's "
         "default."),
   ("p", "Settings gives you a little more. Out for delivery and Delivered can be deactivated "
         "under customer notifications, Plus merchants can ask Shopify Support to switch off "
         "specific email and SMS notifications, and the Shop app's own tracking notifications "
         "cannot be deactivated or edited by merchants at all, only by the customer inside the "
         "app."),
   ("p", "Every one of those is an on or off decision about a channel. The problem is not the "
         "channel, it is that four messages exist where one piece of news happened. Switch them "
         "off and the customer who ordered three items receives a confirmation at checkout and "
         "then nothing, while two parcels arrive unannounced. You have traded a confusing email "
         "for a missing one, and the ticket arrives either way."),
  ]},

 {"h": "Flow can count the parcels and cannot write to the customer",
  "blocks": [
   ("p", "Flow is the natural home for this and gets about two thirds of the way. Order "
         "fulfilled starts a workflow when fulfillment of one or more line items in a "
         "fulfillment order is successful, and the documentation warns in plain terms that it "
         "is possible for this trigger to start a workflow multiple times for the same order. "
         "Fulfillment created fires when a new fulfillment is created. Between them you can see "
         "every parcel as it goes out."),
   ("p", "Then you need to say something, and the action list runs out. Flow can send an "
         "internal email, an order invoice, a draft order invoice, a payment reminder and a B2B "
         "access email. There is no action that sends a shipping update to the buyer. The "
         "marketing email action exists and refuses most of them: merchants hit the error "
         "saying the email was not sent because the customer is not subscribed to marketing, "
         "and Shopify's marketing automations have the same restriction, which means the "
         "guest who bought once and never opted in is exactly the person it will not reach."),
   ("p", "The workaround in the forum thread is the one you would expect: loop over the line "
         "items, check that every one is fulfilled, and then hand the sending to an app or to "
         "an outside email service through an HTTP request. That works. It also means the most "
         "basic fact about an order, where the goods are, now travels through a marketing tool "
         "that was never built to be transactional, and your shipping notification inherits "
         "that tool's deliverability, its consent rules and its monthly bill."),
  ]},

 {"h": "Waiting for the last box is not the answer either",
  "blocks": [
   ("p", "The request is almost always phrased as one email at the end, and it is right about "
         "half the time. If the second parcel leaves the same afternoon, holding the message "
         "for a few hours and sending one clean summary is obviously better. If the second "
         "parcel is a pre-order that ships in three weeks, holding the message means three "
         "weeks of silence on an order the customer has already paid for, which is how a split "
         "shipment turns into a cancellation request."),
   ("p", "That is the part no setting can decide, because it depends on when the remainder is "
         "realistically going out, and Shopify holds no promise date to compare against. The "
         "display fulfillment status will tell you the order is partially fulfilled. It will "
         "not tell you whether that is a six-hour gap or a six-week one, and the right message "
         "is completely different in each case."),
   ("p", "Which is why the useful unit is not the email, it is the order. One message per "
         "change in what the customer actually knows: this box is on its way, this is what is "
         "in it, this is what is still coming, and here is when we expect it to move. Four "
         "parcels can be two messages or one, and the only way to know is to look at the "
         "order rather than at the fulfillment that just closed."),
  ]},
]

PLAYBOOK_TRIGGER = ["On every order that will ship in",
                   "more than one parcel"]

PLAYBOOK_STEPS = [
    ("Count", "Count the parcels before the first one leaves",
     ["Count the parcels before", "the first one leaves"],
     "Read the order's fulfillment orders at checkout, not at fulfillment. The split is "
     "already decided there, so you know an order is a two-box order before anyone picks "
     "anything, and every message after that can be written as one of two rather than as one "
     "of one."),

    ("Mute", "Mute the per parcel default so you own the message",
     ["Mute the per parcel default", "so you own the message"],
     "Leave notify customer off on the individual fulfillments, in the admin and in whatever "
     "your 3PL or app passes to fulfillmentCreate, where it defaults to false anyway. This is "
     "only safe as step two of seven: muting the default without replacing it is the silence "
     "that costs more than the noise."),

    ("Decide", "Decide per order whether to wait or to speak",
     ["Decide per order whether", "to wait or to speak"],
     "If the remaining parcels are going out within hours, hold and send one summary. If the "
     "remainder is days or weeks away, send now and say so. The threshold is a judgment about "
     "this order's remainder, not a global preference, which is why it belongs in the layer "
     "above Shopify rather than in a checkbox."),

    ("Name", "Name what is in this box and what is not",
     ["Name what is in this box", "and what is not"],
     "Every message lists both halves: the items in this parcel with its tracking, and the "
     "items still to come with the date you expect them to move. This single habit removes "
     "most of the tickets, because the email stops reading as an order arriving short and "
     "starts reading as a plan."),

    ("Dedupe", "Dedupe the updates your systems generate",
     ["Dedupe the updates", "your systems generate"],
     "A shipping update goes out whenever tracking information is updated, so an app that "
     "rewrites a tracking number sends another email with no new information in it. Compare "
     "each update against the last one the customer was told and send nothing when the answer "
     "has not changed."),

    ("Answer", "Answer the where is the rest question early",
     ["Answer the where is the rest", "question early"],
     "The ticket is predictable, so write the reply before it arrives: a short status note "
     "covering both parcels, sent on the day the first one is delivered. One proactive message "
     "is cheaper than one reply, and far cheaper than a dispute from a buyer who believes half "
     "the order never came."),

    ("Escalate", "Escalate the remainder that stops moving",
     ["Escalate the remainder", "that stops moving"],
     "A split order where one parcel is delivered and the other has not shipped is the "
     "expensive case, and it looks identical in the admin to one that is simply early. Age the "
     "open fulfillment order from the last shipment, and put a person on the ones that pass "
     "your own promise."),
]

AI_SECTION = {"h": "Where AI earns its place",
  "blocks": [
   ("p", "The mechanical half of this is a weekend of work and should be written once. Read "
         "the fulfillment orders, suppress the default notification, send your own message, "
         "keep a record of what the customer has been told. None of that needs a model."),
   ("p", "The first judgment is the timing, and it is a real one. Whether to wait for the "
         "second parcel depends on when that parcel is realistically going out, which is not a "
         "field anywhere in Shopify. It depends on stock, supplier dates, the location's "
         "backlog and whatever the last four orders like this one actually did. That estimate "
         "has to be made per order and kept honest as it changes, which is the sort of thing a "
         "fixed threshold gets wrong in both directions at once."),
   ("p", "The second is the writing. A message that names three items by their real names and "
         "says which van each is in reads as service. The same message assembled from "
         "placeholders reads as an outage notice. The text changes per order because the facts "
         "change per order, and there is no template with enough slots for the honest version."),
   ("p", "The third is knowing which split is a surprise. A customer who deliberately bought a "
         "pre-order alongside an in-stock item has already been told their order arrives in "
         "two pieces, and a careful explanation of that is noise. A customer who bought three "
         "ordinary items and had them split by your location rules has been told nothing. Same "
         "order shape, opposite correct behavior, and the difference is in the cart rather than "
         "in the fulfillment."),
   ("p", "Two limits to build in from the start. Never suppress the last remaining notification "
         "without putting your own in its place, because an unannounced parcel is worse than a "
         "repetitive email. And never state a date for the remainder that your own data does "
         "not support, since the whole point of the exercise is to stop the customer counting "
         "items and start them trusting the account you give them."),
  ]}

CLOSING = {"h": "Three checks before your next split order",
  "blocks": [
   ("p", "Twenty minutes, no apps, and you will know whether this is costing you anything."),
   ("p", "Place a test order that pulls one item from each of two locations and fulfill both "
         "halves the way you normally would. Count the emails that arrive and read them in the "
         "order your customer reads them. Most people doing this for the first time are "
         "surprised by how completely the first email reads as the whole order."),
   ("p", "Then filter last month's orders for partially fulfilled and fulfilled-in-more-than-one "
         "shipment, and check them against your support inbox. If split orders raise tickets at "
         "a higher rate than single-parcel ones, you now have the number this work is worth."),
   ("p", "Last, find out what your fulfillment app or 3PL passes for notify customer. It "
         "defaults to false in the API, so there is a real chance that some of your customers "
         "are being told twice and others are being told nothing, decided by an integration "
         "rather than by you."),
  ]}

READING_CALLOUT = {
  "lead": "Two companion pieces if this one landed:",
  "links": [
    ("how-to-catch-shopify-orders-where-half-the-order-never-ships.html",
     "the half of the order that never ships",
     "on the remainder that stops moving instead of arriving late, and"),
    ("how-to-reduce-where-is-my-order-wismo-tickets-on-shopify.html",
     "the WISMO tickets that eat your afternoon",
     "on the inbox these emails fill when nobody closes the loop."),
  ]}

RELATED = [
    ("how-to-catch-shopify-orders-where-half-the-order-never-ships.html", "research", 8,
     "How to catch Shopify orders where half the order never ships",
     "Two items shipped, the third never moved, and the leftover falls out of every report because report filters work at the order level, not the line item level. The AI playbook that finds every remainder and clears it.",
     "OCT&nbsp;14"),
    ("how-to-reduce-where-is-my-order-wismo-tickets-on-shopify.html", "research", 6,
     "How to reduce 'where is my order?' (WISMO) tickets on Shopify",
     "WISMO ('where is my order?') is the most common ecommerce support ticket, ~18% of inbox volume. The AI playbook that answers tracking questions automatically.",
     "JUN&nbsp;04"),
    ("how-to-notify-customers-of-shipping-delays-on-shopify.html", "research", 10,
     "How to notify customers of shipping delays on Shopify automatically",
     "Shopify emails your customer when the order ships, never when it stalls, and Flow only alerts your staff. The AI playbook that sends the delay email itself.",
     "JUL&nbsp;22"),
]

FAQ = [
 ("Why does Shopify send two shipping confirmation emails for one order?",
  "Because the notification belongs to the fulfillment rather than to the order. Shopify splits "
  "an order into separate unfulfilled sections when no single location holds every item, when "
  "checkout split the items into separate shipments, or when a shipped item sits beside an "
  "in-store pickup item. Each section is fulfilled separately, each can carry its own tracking "
  "number and its own notification, and the help center states that a customer can receive more "
  "than one shipping confirmation email for an order like that. A shipping confirmation is sent "
  "when an order is fulfilled and a shipping update is sent when tracking information is "
  "updated, so the number of emails follows the number of fulfillments and tracking writes, not "
  "the number of orders."),

 ("Can I turn off the extra shipping confirmation emails?",
  "Only by turning the notification off for that fulfillment, which gives you silence rather "
  "than one good email. The native switch is the Notify customer option when you mark a "
  "fulfillment as fulfilled, available only when you have the customer's email address, and in "
  "the API it is notifyCustomer on fulfillmentCreate, which defaults to false. Out for delivery "
  "and Delivered can be deactivated in customer notification settings, and Shopify Plus "
  "merchants can ask Support to switch off specific email and SMS notifications. The Shop app's "
  "own tracking notifications cannot be deactivated or edited by merchants. None of that "
  "consolidates anything, so if you mute the per parcel email you have to replace it with a "
  "message of your own."),

 ("Can I send one shipping email after everything in the order has shipped?",
  "Not natively. There is no setting that holds the shipping confirmation until the last "
  "fulfillment closes. The documented route is to suppress the per fulfillment notifications "
  "and send your own message once the whole order is out, which is what merchants in the "
  "community thread on this were told: disable the default fulfillment emails and use a webhook "
  "or a Flow that checks every line item is fulfilled before sending one consolidated email. "
  "Waiting is also not always right. If the remaining parcel is weeks away, holding the message "
  "until then leaves a paying customer with no news at all, so the real rule is one message per "
  "change in what they know rather than one message per order."),

 ("Can Shopify Flow send the consolidated shipping email?",
  "Flow can detect the condition and cannot send the email. Order fulfilled starts a workflow "
  "when fulfillment of one or more line items in a fulfillment order is successful, and the "
  "documentation notes that it is possible for the trigger to start a workflow multiple times "
  "for the same order, while Fulfillment created fires when a new fulfillment is created. The "
  "action list has no customer-facing shipping message: it offers an internal email, an order "
  "invoice, a draft order invoice, a payment reminder and a B2B access email. The marketing "
  "email action refuses customers who have not opted in, with merchants reporting the error "
  "that the email was not sent because the customer is not subscribed to marketing, and "
  "Shopify's marketing automations carry the same restriction. In practice Flow counts the "
  "parcels and then hands the sending to an app or an outside email service over HTTP."),

 ("Why does the order confirmation email not warn the customer about separate parcels?",
  "Because the template has no field for it. Shopify works the split out at checkout, where it "
  "prices and displays each shipment separately, and creates the fulfillment orders with the "
  "order, so the information exists before payment. A merchant's open request on the community "
  "forum describes what is missing: no native variable that exposes which items ship from which "
  "location in the confirmation email, and an order status page that shows the order as "
  "confirmed until a fulfillment is created. The usual substitute is a static line saying items "
  "may arrive separately, which appears on every order and is therefore ignored on the ones "
  "where it matters."),

 ("Can AI decide whether to batch the shipping message or send it now?",
  "That decision is the part worth automating with judgment rather than a rule. Whether to wait "
  "for the second parcel depends on when the remainder will realistically ship, which is not a "
  "field in Shopify: the display fulfillment status says partially fulfilled whether the gap is "
  "six hours or six weeks. A model that reads the order, the open fulfillment orders, stock and "
  "supplier dates, and what similar orders actually did can take that call per order, write a "
  "message that names the items in this box and the ones still coming, and skip the explanation "
  "entirely for a customer who knowingly bought a pre-order alongside an in-stock item. Two "
  "limits belong in the build: never suppress the last notification without replacing it, and "
  "never quote a date for the remainder that your own data does not support."),
]

SUMMARY = (
 "Shopify attaches the shipping confirmation to the fulfillment rather than to the order, so "
 "one order shipped in several parcels produces several emails, each listing part of the order. "
 "An order splits into separate unfulfilled sections when no single location holds every item, "
 "when checkout split the items into separate shipments, or when a shipped item sits beside an "
 "in-store pickup item, and each section is fulfilled separately with its own tracking number "
 "and its own notification; the help center states that a customer can receive more than one "
 "shipping confirmation email. Shopify's split shipping documentation says that a cart with "
 "items which cannot be fulfilled in a single shipment splits into multiple shipments, with "
 "pre-orders, subscriptions, multiple locations, different shipping profiles and Buy with Prime "
 "as the triggers. A bulk merchant on the community forum reported that each case is fulfilled "
 "and shipped separately, so a five-case order can produce up to twenty emails, and asked for "
 "one email per order once everything had shipped. Shipping confirmation is sent when an order "
 "is fulfilled and shipping update when tracking information is updated, so repeated tracking "
 "writes send repeated emails, which one developer reported as duplicate shipping updates "
 "arriving beside the delivered notice. The order confirmation cannot prepare the customer: the "
 "split is known at checkout but there is no native variable exposing which items ship from "
 "which location, and the order status page reads as confirmed until a fulfillment exists. The "
 "native controls are per fulfillment on and off switches, Notify customer in the admin and "
 "notifyCustomer on fulfillmentCreate, which defaults to false, plus deactivation of out for "
 "delivery and delivered notices, Plus merchants asking Support to disable specific "
 "notifications, and Shop app notifications merchants cannot edit at all. Flow sees every "
 "parcel through Order fulfilled, which its own documentation says can start multiple times for "
 "the same order, and Fulfillment created, but has no customer-facing shipping action and its "
 "marketing email refuses buyers who are not subscribed to marketing. The Dugong playbook "
 "counts the parcels at checkout rather than at fulfillment, mutes the per parcel default so "
 "the store owns the message, decides per order whether to wait for the last box or to speak "
 "now, names what is in this parcel and what is still coming, dedupes the updates its own "
 "systems generate, answers the where is the rest question before it is asked, and escalates "
 "the remainder that stops moving."
)
