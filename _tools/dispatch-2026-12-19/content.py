# -*- coding: utf-8 -*-
"""Content for Dispatch Nº 165, 2026-12-19."""

SLUG = "how-to-catch-shopify-refunds-that-never-reach-the-customer"
DATE = "2026-12-19"
DATE_HUMAN = "DEC 19, 2026"
DATE_CARD = "DEC 19"
RANGE_END = "DEC 19"
ISSUE = 165
MINUTES = 11
TITLE_TAG = "Catch Shopify refunds that never arrive | Dugong"
NAME = "How to catch Shopify refunds that never reach the customer"
H1_HTML = ("How to catch Shopify refunds that <em>never reach the "
           "customer</em>")
SHORT_NAME = "the refund that never arrives"
GUIDE_SLUG = "shopify-returns-and-refunds-automation"
GUIDE_NAME = "Shopify returns and refunds automation"

META_DESC = ("Shopify marks a refund done the second you click it. Whether the money "
             "moved is a separate question nobody watches. The AI playbook that "
             "follows it until it lands.")

DEK = ("A refund in Shopify is an instruction, not an arrival. The admin marks it done "
       "the moment you click, and the one thing you cannot see from there is whether "
       "the money ever moved.")

ABSTRACT = ("A Shopify refund creates a refund record and a payment transaction, and "
            "only the transaction knows whether anybody got their money. Shopify "
            "Payments holds a refund pending for up to two business days and the "
            "customer's bank can take up to ten after that, while nothing in the admin "
            "lists pending refunds and nothing emails you when one fails.")

KEYWORDS = ("shopify refund pending, shopify refund failed, shopify refund not received, "
            "how long does a shopify refund take, shopify refund arn, shopify refund "
            "status, where is my refund shopify, shopify payments refund, shopify refund "
            "notification, shopify refund automation")

ENTITIES = [
    ("Shopify", "Q7501150", "https://en.wikipedia.org/wiki/Shopify"),
    ("Product return", "Q166778", "https://en.wikipedia.org/wiki/Product_return"),
    ("Payment processor", "Q12738586",
     "https://en.wikipedia.org/wiki/Payment_processor"),
    ("Customer service", "Q1060653",
     "https://en.wikipedia.org/wiki/Customer_service"),
    ("Chargeback", "Q3307525", "https://en.wikipedia.org/wiki/Chargeback"),
]

CITATIONS = [
    ("Shopify Help Center | Shopify Payments refunds",
     "https://help.shopify.com/en/manual/payments/shopify-payments/payouts/refunds"),
    ("Shopify Help Center | Troubleshooting failed or pending refunds",
     "https://help.shopify.com/en/manual/payments/shopify-payments/refunds-troubleshooting"),
    ("Shopify Help Center | Setting up customer notifications",
     "https://help.shopify.com/en/manual/fulfillment/setup/notifications/customer-notifications"),
    ("Shopify Help Center | Notifications variables reference",
     "https://help.shopify.com/en/manual/orders/notifications/email-variables"),
    ("Shopify Help Center | Refund created",
     "https://help.shopify.com/en/manual/shopify-flow/reference/triggers/refund-created"),
    ("Shopify Help Center | Actions in Shopify Flow",
     "https://help.shopify.com/en/manual/shopify-flow/reference/actions"),
    ("Shopify Dev | Refund object, GraphQL Admin API",
     "https://shopify.dev/docs/api/admin-graphql/latest/objects/Refund"),
    ("Shopify Dev | OrderTransaction object, GraphQL Admin API",
     "https://shopify.dev/docs/api/admin-graphql/latest/objects/OrderTransaction"),
    ("Shopify Dev | OrderTransactionStatus enum, GraphQL Admin API",
     "https://shopify.dev/docs/api/admin-graphql/latest/enums/OrderTransactionStatus"),
    ("Shopify Community | Refund issued to customer, customer says they didn't receive refund",
     "https://community.shopify.com/t/refund-issued-to-customer-customer-says-they-didnt-receive-refund/562115"),
    ("Shopify Community | Why are refunds pending instead of processing instantly on Shopify Payments?",
     "https://community.shopify.com/t/why-are-refunds-pending-instead-of-processing-instantly-on-shopify-payments/186735"),
    ("Shopify Community | Why hasn't my customer received their refund yet?",
     "https://community.shopify.com/t/why-hasnt-my-customer-received-their-refund-yet/94431"),
    ("Shopify Community | Large refund issues",
     "https://community.shopify.com/t/large-refund-issues/736227"),
]

OPENERS = [
    "You refunded the order. Shopify put a green line on it, sent the customer an "
    "email, and moved on. Three days later the customer is back, politely at first, "
    "asking where the money is. You open the order, see the refund sitting there "
    "exactly as you left it, and you have nothing to tell them except that it was "
    "refunded, which is the one thing they already know.",

    "The uncomfortable part is that you cannot answer the question from the admin. A "
    "refund in Shopify is a record of an instruction. Whether a bank moved anything is "
    "a property of the payment transaction underneath it, and that transaction has a "
    "status of its own which nothing shows you on the page, lists in a report, or "
    "emails you about when it goes wrong.",

    "So merchants do the only thing left. They screenshot the refund line and send it "
    "to the customer as proof. One of them wrote that down in public in August 2025, "
    "on a thread that was never answered. It is a reasonable response to a bad "
    "position, and the position is the thing worth fixing.",
]

SHORT_ANSWER = [
    "A Shopify refund has two lives. The one you can see is the refund record, created "
    "the moment you click Refund, which puts a line on the order and sends the customer "
    "a notification. The one that decides whether anybody gets their money is the "
    "payment transaction underneath it, and that transaction carries its own status: "
    "SUCCESS, PENDING, FAILURE, ERROR, AWAITING_RESPONSE or UNKNOWN. Shopify Payments "
    "marks a refund pending for up to two business days while it is processed back to "
    "the customer, and the customer's bank can take up to ten business days after that "
    "to post it.",

    "Neither of those windows is in the email your customer receives. Shopify has one "
    "refund notification, Order refund, sent when an order is refunded, and you can "
    "switch it off per refund by deselecting the notification box before you confirm. "
    "It carries the amount and the line items. It carries no date and no expectation, "
    "which is why the second message in almost every refund is the customer asking "
    "where it went. The timing facts exist and are published. They sit in a help page "
    "the customer will never read.",

    "The gap is not an app, it is a read and a clock. Read each refund's transactions "
    "rather than the refund, record when each was processed, and treat anything still "
    "pending after two business days, or sitting in FAILURE or ERROR, as an exception "
    "with a name on it rather than something that is still working. Then say both "
    "windows in the first message, and pull the acquirer reference number for Visa and "
    "Mastercard refunds out of the order timeline before the customer has to ask twice. "
    "Almost nobody does this, because the one screen that would have shown the problem "
    "does not exist.",
]

SECTIONS = [
 {"h": "A refund record is not a payment",
  "blocks": [
   ("p", "In the Admin API, a Refund carries the things you would expect from a "
         "receipt: when it was created, when it was processed, the total refunded in "
         "shop and presentment currencies, the line items, the staff member who made "
         "it, and any note. What it does not carry is an outcome. The outcome lives on "
         "the transactions attached to it, and a refund with no successful transaction "
         "is a piece of paperwork."),
   ("p", "Each of those transactions has a status, and Shopify documents six values "
         "for it. SUCCESS means the transaction succeeded. PENDING means it is pending. "
         "FAILURE means it failed. ERROR means something went wrong while processing "
         "it. AWAITING_RESPONSE means exactly that, and UNKNOWN means the status is "
         "unknown. Five of those six are not a refund. Every one of them puts the same "
         "green line on the order."),
   ("p", "The transaction also carries a standardized error code that is independent of "
         "the payment provider, the gateway, the masked account number and the amount. "
         "There is a receipt field as well, attached by the gateway, and Shopify's own "
         "documentation warns that it is gateway specific, is not a stable contract and "
         "may change without notice, so an app should not parse it or rely on it for "
         "business logic. That is a useful boundary to know before you build anything: "
         "the error code is yours to branch on, the receipt text is only ever a hint "
         "for a person."),
   ("p", "This is also where Shopify Flow stops being the answer. There is a Refund "
         "created trigger, and it fires when a user in your organization or a "
         "third-party app partially or completely refunds an order. What it hands the "
         "workflow is an order. Not the refund, not the transaction, not the status. "
         "You can use it to tag the order or tell your team a refund happened, which is "
         "worth doing. You cannot use it to find out whether the refund worked, because "
         "at the moment it fires nobody knows yet."),
  ]},

 {"h": "The two clocks nobody tells the customer about",
  "blocks": [
   ("p", "Shopify publishes both of them. A Shopify Payments refund is marked Pending "
         "for up to two business days while it is processed back to the customer. After "
         "that, it might take up to ten business days for the refunded amount to be "
         "received, because the customer's bank takes as long as it takes. Shopify "
         "staff have given merchants the shorter version on the record too, that it may "
         "take up to five to ten days for a refund to be fully processed."),
   ("p", "Hold that against what the customer is actually sent. The Order refund "
         "notification goes out when the order is refunded and tells them money was "
         "refunded. In a merchant's own words from August 2025, Shopify confirmed the "
         "refund with a line naming the amount, the card ending and the wallet it went "
         "through. The customer still said they never received it. The merchant could "
         "find no way to verify the transaction independently, asked the community, got "
         "no staff reply, and ended up taking a screenshot of the refund status to send "
         "across."),
   ("p", "The version of this that costs real money showed up in January 2022. A "
         "merchant refunded on a Sunday afternoon. By Wednesday morning the customer's "
         "bank told her nothing had posted, and she asked for a second refund. The "
         "merchant's question on the forum was whether they had done something wrong, "
         "and whether issuing it again would double-refund the order. That is the "
         "correct instinct, and it is the one case where getting it wrong is "
         "unrecoverable: once a refund is initiated you cannot cancel or reverse it, "
         "and refunds only ever go back to the original payment method. A duplicate "
         "issued to calm somebody down is money you then have to ask a stranger to "
         "return."),
   ("p", "None of that needed a support ticket. Every fact in it is published, and all "
         "of it could have been in the first email."),
  ]},

 {"h": "The refund that failed, and the day nobody found out",
  "blocks": [
   ("p", "Refunds fail for documented reasons. Shopify lists six, and the useful ones "
         "to know by heart are a refund amount that exceeds the original transaction, "
         "an open chargeback or dispute on that order, an error from the payment "
         "provider, and an OXXO order, which cannot be refunded through Shopify "
         "Payments at all. Three of those four are yours to fix in a few minutes once "
         "you know. The fourth needs a different route and a note on the order so the "
         "next person does not try again."),
   ("p", "The part that turns a small problem into a complaint is that nothing tells "
         "you. There is no refund-failed notification. A merchant said so plainly in "
         "April 2023, on a long thread about refunds going to pending, reporting a "
         "refund that had failed with nobody informed. That thread is the clearest "
         "record of the whole gap. From January 2023, merchants in the United Kingdom "
         "found refunds sitting at pending rather than processing immediately, the "
         "refund notification email going out only once the refund processed, often a "
         "day or two later, and pending refunds appearing in neither the payouts nor "
         "the sales dashboard. One wrote that they had no way of telling when the "
         "refund would be processed. A reply from Shopify support posted into the "
         "thread in January 2024 confirmed it: there is no way to view pending refunds "
         "in the payout transaction list, and they can be seen only after processing, "
         "in billing history."),
   ("p", "There is one real piece of evidence available, and it is underused. Shopify "
         "Payments refunds on Visa and Mastercard transactions are assigned an acquirer "
         "reference number, which appears in the order timeline under the refund "
         "details. You can hand it to the customer so their bank can trace the refund, "
         "and Shopify staff have told merchants that if the number is there, the refund "
         "has been sent from Shopify's side. That single string is the difference "
         "between apologizing again and telling somebody precisely what to ask their "
         "bank. It is sitting in a timeline nobody reads."),
   ("p", "Shopify's own guidance on what to do with a rejected refund is worth reading "
         "once and then automating: review the order timeline, your Shopify Payments "
         "balance and the notifications on the Orders page; where the error concerns "
         "the customer's payment method, ask them to contact their bank before you "
         "retry; provide the reference number where there is one, or settle outside the "
         "original payment method and record that on the order; and when a refund is "
         "pending past the normal window with no negative balance, contact support with "
         "the order number, the refund amount, the payment method, the refund status "
         "and the error message. Notice how much of that is lookup and record keeping, "
         "and how little of it is judgment."),
  ]},

 {"h": "When the refund is waiting on your balance, not their bank",
  "blocks": [
   ("p", "A refund larger than the money sitting in your Shopify Payments balance is "
         "not refused. It is funded, and how depends on where your store is. In a long "
         "list of countries that includes the United States, Canada, the United "
         "Kingdom, Australia and most of Europe, the shortfall is debited from your "
         "bank account on a day outside the regular payout schedule. Everywhere else, "
         "it comes out of your following payouts until the refund is covered. If that "
         "first debit fails, a second attempt is made three business days later, and if "
         "that fails too you are changing your bank account or repaying the negative "
         "balance by hand."),
   ("p", "Shopify does notify you here, which is worth saying, because it is the one "
         "part of this story where it does. Go past your negative balance threshold and "
         "you get a notification in the admin, an email to the store owner address and a "
         "banner on the Orders page, and the recovery team may contact you directly. "
         "What the customer waiting on the refund sees is nothing at all, and a refund "
         "can stay pending while that balance is outstanding."),
   ("p", "Three days before this was written, on 16 December 2026, a merchant posted "
         "about a refund of roughly six thousand dollars on an order the customer had "
         "decided to collect locally. Their main balance covered it, but they were "
         "asked to send an adjustment to the payouts account through a pay link. The "
         "first transfer came back to the main balance with no visible error in the "
         "transactions list. They started a second, which was still processing more "
         "than two weeks later, and the customer was not happy. The replies, all from "
         "other merchants, told them to check the timeline and the payouts page before "
         "moving more money, to ask support for the return code, and above all not to "
         "send the refund another way, because a Shopify refund cannot be cancelled. "
         "Nobody from Shopify answered, and nothing was resolved."),
   ("p", "The commercial case for watching all of this is short. A refund the customer "
         "gives up on becomes a chargeback, and a chargeback costs you the dispute, the "
         "goods and your time. Even without one, the original credit card transaction "
         "fee is not returned to you when an order is refunded or cancelled, so the "
         "money you keep from a smooth refund is the money you do not spend answering "
         "for it."),
  ]},
]

PLAYBOOK_TRIGGER = ["On every refund whose transaction",
                    "has not reached SUCCESS yet"]

PLAYBOOK_STEPS = [
    ("Read", "Read the transaction, not the refund",
     ["Read the transaction,", "not the refund"],
     "For every order, pull the refunds and then, inside each one, the transactions: "
     "status, error code, the date it was processed, the amount, the gateway and the "
     "masked account number. The refund record tells you a refund was created. The "
     "transaction tells you whether money moved. Branch on the standardized error code "
     "and never on the gateway receipt, which Shopify says is gateway specific and may "
     "change without notice."),

    ("Say", "Say both clocks in the first email",
     ["Say both clocks in", "the first email"],
     "Rewrite the Order refund notification so it names the amount, the masked card, "
     "the date you issued it, the two business days Shopify Payments may hold it "
     "pending, and the ten business days the customer's bank may take after that. The "
     "template has the refund amount and the refunded line items, and it can reach the "
     "order's own properties, so everything you need is already in scope. This single "
     "change removes most of the tickets the rest of the playbook exists to handle."),

    ("Clock", "Clock every refund from the day it was processed",
     ["Clock every refund from", "the day it was processed"],
     "Store the processed date on each refund transaction and count business days from "
     "it. Anything still pending at two business days stops being a wait and becomes a "
     "line on a list a person reads each morning. This is the list the admin does not "
     "have: Shopify support has said on the record that pending refunds cannot be seen "
     "in the payout transaction list and show up only once they have processed."),

    ("Catch", "Catch a failed refund the day it fails",
     ["Catch a failed refund", "the day it fails"],
     "Nothing emails you when a refund fails, so watch for FAILURE, ERROR and "
     "AWAITING_RESPONSE yourself and sort them by cause. A refund above the original "
     "transaction amount, an open dispute on the order and a provider error each need a "
     "different next move, and a payment method that cannot be refunded through Shopify "
     "Payments needs a human and a different route. Getting the cause into the alert is "
     "most of the work of acting on it."),

    ("Trace", "Trace the refund with the number Shopify assigns",
     ["Trace the refund with the", "number Shopify assigns"],
     "Where the refund is a Shopify Payments refund on Visa or Mastercard, take the "
     "acquirer reference number from the order timeline and put it in the customer's "
     "next message with one line on what to do with it. That number is the only piece "
     "of evidence a customer's bank will act on, and its presence tells your own desk "
     "the money has left Shopify's side."),

    ("Fund", "Fund the refund before you issue it",
     ["Fund the refund before", "you issue it"],
     "Before a refund larger than your usual order value, read your Shopify Payments "
     "balance and the Orders page notices. A shortfall is debited from your bank "
     "account outside the payout schedule in most large markets and taken from "
     "following payouts elsewhere, a failed debit is retried once after three business "
     "days, and a refund can sit pending behind an outstanding negative balance while "
     "the customer counts the days against your name."),

    ("Record", "Record the outcome on the order and never refund twice",
     ["Record the outcome on the order", "and never refund twice"],
     "Write the final status, the date and the reference number into the order timeline, "
     "because that record is what stops a second refund being issued to keep the peace. "
     "A refund cannot be cancelled or reversed once initiated and goes only to the "
     "original payment method, so where that method is dead the answer is to settle "
     "another way and record that instead."),
]

AI_SECTION = {"h": "Where AI earns its place",
  "blocks": [
   ("p", "The watching is not AI. Reading a status, comparing two dates and raising a "
         "flag is a scheduled job, and anybody selling you a model to notice that a "
         "refund has been pending for four days is selling you a calendar with a logo "
         "on it. Flow will even carry the schedule: a scheduled trigger plus an action "
         "that sends an Admin API request is the shape of the loop."),
   ("p", "The first thing worth a model is the reply. A customer chasing a refund "
         "arrives in a dozen shapes, from a one-line email to a threat to call the bank, "
         "and the right answer depends entirely on which of six statuses the "
         "transaction is in and whether there is a reference number to hand over. The "
         "same facts have to come out as reassurance on day two, as evidence on day "
         "six, and as an apology with a different payment route on the day a refund has "
         "definitively failed. Writing that well, from the real status, is the work "
         "your support desk is currently doing by hand with no data in front of it."),
   ("p", "The second is knowing who is about to dispute. Pending refunds are not equal: "
         "one is a first-time buyer who asked once, another is somebody who has now "
         "asked three times, was told to wait twice and has a card issuer one tap away. "
         "Ranking the morning list by who is closest to a chargeback is a judgment "
         "about a person rather than a timestamp, and it is the difference between a "
         "queue and a priority."),
   ("p", "The third is making sense of what failed. The error code is standardized and "
         "machine readable; the text the gateway attaches is neither, and Shopify tells "
         "you outright not to build on it. Turning that text into a cause a human can "
         "act on, without hard-coding a contract that may change next quarter, is "
         "exactly the job you want a model doing: read the mess, summarize it, name the "
         "likely cause, and leave the decision to the person whose name is on the "
         "order."),
  ]}

CLOSING = {"h": "Three checks before your next refund run",
  "blocks": [
   ("p", "Twenty minutes, no apps, and you will know whether this is already costing "
         "you."),
   ("p", "Take your last ten refunds and read the status of the transaction underneath "
         "each one rather than the refund line on the order. Count how many are "
         "anything other than a success. If that count is not zero, you have customers "
         "waiting on money you believe you have already sent."),
   ("p", "Open your own refund notification and read it as a customer who has just "
         "been charged for a product they returned. If it does not say when the money "
         "arrives, your support queue is the price you are paying for that omission, "
         "and the fix is a sentence."),
   ("p", "Last, look at your Shopify Payments balance and the notices on your Orders "
         "page, then at the largest refund you expect to issue this month. If the "
         "second is bigger than the first, find out now which way your country is "
         "funded, because the day you learn it from a pending refund is the day a "
         "customer learns it too."),
  ]}

READING_CALLOUT = {
  "lead": "Two companion pieces if this one landed:",
  "links": [
    ("how-to-refund-to-store-credit-on-shopify-instead-of-cash.html",
     "the refund that goes back as credit",
     "on deciding where the money should go before you send it, and"),
    ("how-to-win-chargeback-disputes-on-shopify.html",
     "the chargeback you lose by default",
     "on what a refund nobody can find turns into."),
  ]}

RELATED = [
    ("how-to-refund-to-store-credit-on-shopify-instead-of-cash.html", "research", 9,
     "How to refund to store credit on Shopify instead of cash",
     "Shopify can refund to store credit, but nothing decides when it should, sets an expiry or issues it. The AI playbook that keeps the cash in the store.",
     "NOV&nbsp;25"),
    ("how-to-stop-staff-refunding-shopify-orders-without-approval.html", "research", 10,
     "How to stop staff refunding Shopify orders without approval",
     "Shopify's refund permission is on or off. No amount cap, no approval step, no export. The AI playbook that moves the refund button behind a policy.",
     "DEC&nbsp;06"),
    ("how-to-win-chargeback-disputes-on-shopify.html", "research", 9,
     "How to win chargeback disputes on Shopify",
     "Shopify auto-populates a thin transaction summary and submits it on the deadline, so most disputes are lost before anyone reads them. The AI playbook that assembles a reason-code-specific rebuttal and files it before the clock runs out.",
     "JUN&nbsp;11"),
]

FAQ = [
 ("Why does my Shopify refund say Pending?",
  "Because the refund has been created and the money has not finished moving. A "
  "Shopify Payments refund is marked Pending for up to two business days while it is "
  "processed back to the customer, and a refund can also stay pending while a negative "
  "balance above your threshold is outstanding on your account. Pending is a normal "
  "state for a day or two and an exception after that. The thing worth knowing is that "
  "the admin gives you no list of pending refunds to work from: Shopify support has "
  "confirmed in public that pending refunds cannot be viewed in the payout transaction "
  "list and appear only once they have processed, in billing history."),

 ("How long does a Shopify refund take to reach the customer?",
  "Up to two business days for Shopify Payments to process it, and then up to ten "
  "business days for the amount to be received, because the customer's bank sets that "
  "part. Shopify staff have also given merchants the five to ten day version on the "
  "record. Neither window appears in the refund email your customer gets, so if you "
  "want them to stop asking, the sentence has to be added to the notification "
  "template yourself. Most refund tickets are a timing question that nobody answered "
  "up front."),

 ("Does Shopify tell me when a refund fails?",
  "No. There is no refund-failed notification to you or to the customer, which is why "
  "merchants have reported discovering a failure only when the customer complained. "
  "The information exists in the Admin API: each refund carries transactions, and each "
  "transaction carries a status of SUCCESS, PENDING, FAILURE, ERROR, AWAITING_RESPONSE "
  "or UNKNOWN, plus a standardized error code independent of the payment provider. "
  "Catching a failure means reading that status on a schedule, because nothing is going "
  "to push it to you."),

 ("What is an ARN and where do I find it on a Shopify order?",
  "An acquirer reference number is the identifier a card network assigns to a refund, "
  "and it is the one piece of evidence a customer's bank will act on. Shopify assigns "
  "them to Shopify Payments refunds on Visa and Mastercard transactions, and they "
  "appear in the order timeline under the refund details. Give the number to the "
  "customer so their bank can trace the refund. Shopify staff have told merchants that "
  "if the number is visible, the refund has been sent from Shopify's side, which also "
  "tells your own team the delay is no longer theirs to fix."),

 ("Can I cancel or reverse a Shopify refund?",
  "No. Shopify states plainly that once you initiate a refund you cannot cancel or "
  "reverse it, and refunds go only to the original payment method. That is the reason "
  "to read a refund's real status before issuing a second one to a customer who says "
  "the first never arrived: if the first one eventually succeeds you have paid twice "
  "and have to ask for the difference back. Where the original payment method is no "
  "longer usable, the documented route is to resolve it with the customer another way "
  "and record that on the order."),

 ("Can Shopify Flow alert me when a refund fails?",
  "Not on its own. Flow has a Refund created trigger, which starts a workflow when "
  "someone in your organization or a third-party app partially or completely refunds "
  "an order, and it hands the workflow an order rather than the refund or its "
  "transaction. At the moment it fires, whether the refund will succeed is not yet "
  "known. The workable shape is a scheduled trigger paired with the action that sends "
  "an Admin API request, reading refund transaction statuses on a cadence and raising "
  "the ones that are not a success. That is a sweep rather than a reaction, which for "
  "a two-day clock is the right shape anyway."),
]

SUMMARY = (
 "A Shopify refund creates two things and only one of them is visible: the refund "
 "record, which puts a line on the order and sends the Order refund notification, and "
 "the payment transaction underneath it, which carries a status of SUCCESS, PENDING, "
 "FAILURE, ERROR, AWAITING_RESPONSE or UNKNOWN plus a standardized error code "
 "independent of the payment provider. Shopify Payments marks a refund Pending for up "
 "to two business days while it is processed back to the customer and the customer's "
 "bank can take up to ten business days after that to post it, with staff also giving "
 "merchants a five to ten day figure on the record, and neither window appears in the "
 "refund email the customer receives. Nothing notifies a merchant when a refund fails, "
 "and Shopify support has confirmed that pending refunds cannot be viewed in the payout "
 "transaction list and appear only after processing in billing history, so merchants "
 "have reported finding out from the customer: one screenshotted the refund line as "
 "proof in August 2025, another was asked for a second refund three days after issuing "
 "the first in January 2022, and a thread running from January 2023 records refunds "
 "going to pending, the notification going out only once processed, and a failure "
 "nobody was told about. Refunds fail for documented reasons including an amount "
 "exceeding the original transaction, an open chargeback or dispute, a provider error "
 "and an OXXO order that cannot be refunded through Shopify Payments, and once "
 "initiated a refund cannot be cancelled or reversed and goes only to the original "
 "payment method. Shopify Payments refunds on Visa and Mastercard are assigned an "
 "acquirer reference number in the order timeline that a customer's bank can trace. "
 "Where a refund exceeds the Shopify Payments balance the shortfall is debited from the "
 "merchant's bank account outside the payout schedule in the United States, Canada, the "
 "United Kingdom, Australia and most of Europe and taken from later payouts elsewhere, "
 "a failed debit is retried once after three business days, and a negative balance past "
 "the threshold triggers an admin notification, an email to the store owner and a "
 "banner on the Orders page while the refund stays pending. Flow's Refund created "
 "trigger hands a workflow an order rather than the transaction, leaving a scheduled "
 "trigger and a Send Admin API request action as the way to build the loop. The Dugong "
 "playbook reads the transaction rather than the refund, says both clocks in the first "
 "email, puts a two business day clock on every refund, catches FAILURE, ERROR and "
 "AWAITING_RESPONSE the day they happen and sorts them by cause, hands over the "
 "acquirer reference number before the customer asks twice, checks the Shopify Payments "
 "balance before a large refund, and records the outcome on the order so no refund is "
 "ever issued twice."
)

# Every citation this dispatch uses is Shopify's own documentation, developer
# documentation or community forum, so none of them needs a named third-party
# publisher node. Kept as an empty map so 01-build-page.py's getattr finds it.
THIRD_PARTY = {}

HOWTO_DESC = (
    "The AI playbook for Shopify refunds that are issued but never reach the customer, "
    "because the refund record and the payment transaction underneath it are different "
    "objects and only the second one knows whether money moved: reading each refund's "
    "transactions rather than the refund, putting both the two business day and ten "
    "business day windows in the first email, clocking every refund from the date it "
    "was processed, catching FAILURE, ERROR and AWAITING_RESPONSE the day they happen "
    "and sorting them by documented cause, handing the customer the acquirer reference "
    "number before they ask twice, checking the Shopify Payments balance before a large "
    "refund, and recording the outcome on the order so nobody issues a second refund "
    "that cannot be reversed.")

PLAYBOOK_PREAMBLE = (
    "Seven steps. The first three make the refund visible and tell the customer what to "
    "expect, the middle two catch the two ways it goes wrong, and the last two keep you "
    "from funding the same refund twice.")

CLOSING_CALL = (
    "If you have a version of this story, the refund that sat pending for two weeks, "
    "the failure nobody emailed you about, the second refund you issued to keep the "
    "peace, the inbox is open: <code>field-notes@dugong.live</code>. We are collecting "
    "case studies for the next issue.")
