# -*- coding: utf-8 -*-
"""Content for Dispatch Nº 156, 2026-12-06."""

SLUG = "how-to-stop-staff-refunding-shopify-orders-without-approval"
DATE = "2026-12-06"
DATE_HUMAN = "DEC 6, 2026"
DATE_CARD = "DEC 6"
RANGE_END = "DEC 06"
ISSUE = 156
MINUTES = 10
TITLE_TAG = "Require approval for Shopify staff refunds | Dugong"
NAME = "How to stop staff refunding Shopify orders without approval"
H1_HTML = "How to stop staff refunding Shopify orders <em>without</em> approval"
SHORT_NAME = "The refund nobody approved"
GUIDE_SLUG = "shopify-returns-and-refunds-automation"
GUIDE_NAME = "Shopify returns and refunds automation"

META_DESC = ("Shopify's refund permission is on or off. No amount cap, no approval step, no "
             "export. The AI playbook that moves the refund button behind a policy.")

DEK = ("Shopify asks one question before it lets somebody refund an order: is this account "
       "allowed to refund. Not how much, not how old the order is, and not whether a second "
       "person looked.")

ABSTRACT = ("Shopify's Orders permissions are grants rather than limits. Refund to original "
            "payment method, Refund to store credit and Cancel are each on or off for a staff "
            "account, with no amount cap and no approval step anywhere in the admin.")

KEYWORDS = ("shopify limit staff refund permission, shopify refund approval workflow, "
            "restrict staff refunds shopify, shopify refund orders permission, "
            "shopify pos approval required refunds, shopify staff discount limit, "
            "who issued this refund shopify, shopify store activity log refunds, "
            "shopify flow refund created trigger, prevent staff cancelling orders shopify")

ENTITIES = [
    ("Shopify", "Q7501150", "https://en.wikipedia.org/wiki/Shopify"),
    ("Product return", "Q166778", "https://en.wikipedia.org/wiki/Product_return"),
    ("E-commerce", "Q484847", "https://en.wikipedia.org/wiki/E-commerce"),
    ("Business process automation", "Q5001911", "https://en.wikipedia.org/wiki/Business_process_automation"),
]

CITATIONS = [
    ("Shopify Help Center | Store permissions",
     "https://help.shopify.com/en/manual/your-account/users/roles/permissions/store-permissions"),
    ("Shopify Help Center | POS permissions",
     "https://help.shopify.com/en/manual/your-account/users/roles/permissions/pos-permissions"),
    ("Shopify Help Center | Refund, cancel, or archive orders",
     "https://help.shopify.com/en/manual/fulfillment/managing-orders/refunding-orders"),
    ("Shopify Help Center | Canceling orders",
     "https://help.shopify.com/en/manual/fulfillment/managing-orders/canceling-orders"),
    ("Shopify Help Center | Store activity log",
     "https://help.shopify.com/en/manual/shopify-admin/activity-logs"),
    ("Shopify Help Center | POS activity log",
     "https://help.shopify.com/en/manual/sell-in-person/shopify-pos/staff-management/pos-activity-log"),
    ("Shopify Help Center | Refund created trigger in Shopify Flow",
     "https://help.shopify.com/en/manual/shopify-flow/reference/triggers/refund-created"),
    ("Shopify Help Center | Triggers in Shopify Flow",
     "https://help.shopify.com/en/manual/shopify-flow/reference/triggers"),
    ("Shopify.dev | refundCreate mutation, Admin GraphQL API",
     "https://shopify.dev/docs/api/admin-graphql/latest/mutations/refundCreate"),
    ("Shopify Changelog | New permission to refund orders",
     "https://changelog.shopify.com/posts/new-permission-to-refund-orders"),
    ("Shopify Changelog | Flow: new triggers, action and templates for managing returns",
     "https://changelog.shopify.com/posts/flow-new-triggers-action-and-templates-for-managing-returns"),
    ("Shopify Community | Get approval for refunds and cancel orders",
     "https://community.shopify.com/t/get-approval-for-refunds-and-cancel-orders/421684"),
    ("Shopify Community | Customer service refunds",
     "https://community.shopify.com/t/customer-service-refunds/391894"),
    ("Shopify Community | How can I set maximum discount limits by user or brand?",
     "https://community.shopify.com/t/how-can-i-set-maximum-discount-limits-by-user-or-brand/197677"),
    ("Shopify Community | How to prevent a return from processing on POS system after X days?",
     "https://community.shopify.com/t/how-to-prevent-a-return-from-processing-on-pos-system-after-x-days/288284"),
]

OPENERS = [
    "A customer writes in on Saturday about a jacket that arrived with a mark on the "
    "sleeve. Your agent refunds the order in full, 340 dollars, shipping included, and "
    "tells the customer to keep the jacket. Maybe that was the right call. You find out "
    "at the end of the month, in a payouts spreadsheet, next to eleven others like it.",

    "Nobody broke a rule. The rule lived in your head and in a shared doc, and the "
    "software that moved the money had never heard of it. Shopify asked exactly one "
    "question before releasing 340 dollars, and the question was whether that account is "
    "allowed to refund at all.",

    "That is the whole of the control. Not how much. Not how old the order is. Not "
    "whether the item came back. Not whether anyone else agreed. One switch, checked "
    "once, and then an unlimited button on every order in the store.",
]

SHORT_ANSWER = [
    "Shopify's refund controls are grants, not limits. Under Orders you can give or "
    "withhold Refund to original payment method, Refund to store credit, Cancel, Apply "
    "discounts and Waive order balances, and each one is simply on or off for that staff "
    "account. There is no amount cap, no approval step and no request queue in the admin.",

    "Shopify POS has the approval step the admin does not. Return and exchange actions can "
    "be set to Allowed, Denied or Approval required, and a manager clears each one with a "
    "PIN. The gate sits on the action though, not on the amount or the age, so either "
    "every return in the store waits for a manager or none of them does, and it only "
    "covers the till.",

    "Flow sees refunds in the past tense: its Refund created trigger starts a workflow "
    "when a user in your organization or a third party app partially or completely refunds "
    "an order, which is to say after the money has gone. So the working answer is not a "
    "gate in front of the button. It is to move the button. Take the refund grant off the "
    "people who handle refund requests, give it to a playbook that holds your policy, and "
    "let the playbook issue what is inside policy in seconds and route the rest to a named "
    "person with the evidence already attached.",
]

SECTIONS = [
 {"h": "Shopify gives you grants, not limits",
  "blocks": [
   ("p", "Open Users and permissions and read what is actually on offer under Orders. "
         "View. Manage order information. Edit orders. Apply discounts. Set payment terms. "
         "Charge credit card. Charge vaulted card. Record payments. Capture payments. "
         "Waive order balances. Fulfill and ship. Buy shipping labels. Return. Refund to "
         "original payment method. Refund to store credit. Cancel. Export. Delete."),
   ("p", "Eighteen switches, and every one of them has the same shape: this account may do "
         "this thing, to any order, for any amount, at any hour. The closest Shopify comes "
         "to a limit is the optional Over-refund orders previously refunded to store credit "
         "permission, and look at what that is. Another grant, sitting on top of the first, "
         "widening what an account can do rather than narrowing it."),
   ("p", "The refund grant did not always stand on its own. Shopify split it out on 15 "
         "August 2022, and the changelog is worth quoting because it draws the boundary of "
         "the whole feature. Now staff can initiate refunds only if the Refund orders "
         "permission is explicitly granted to their staff account. Then comes the sentence "
         "that undoes half of it: the new permission applies in the Shopify admin and "
         "mobile app, but not in other Shopify or third party apps."),
   ("p", "So the permission guards one door. Your returns portal, your helpdesk, your "
         "subscription app and anything else holding a token with the orders scope walk "
         "through a different one. The refundCreate mutation asks for the orders scope and "
         "nothing else. It takes an order ID, line items, transactions, an optional "
         "shipping amount, refund methods and an optional note. There is no approver field, "
         "no ceiling field, and no state between requested and done."),
  ]},

 {"h": "The till has the approval step your admin does not",
  "blocks": [
   ("p", "Shopify POS, on a Pro subscription, has the thing merchants keep asking the admin "
         "for. Return and exchange orders, Return ineligible items, Create unverified "
         "returns, Complete in-progress returns, Manage item restock, Remove unfulfilled "
         "items, Apply custom discounts and Apply discount codes can each be set to "
         "Allowed, Denied or Approval required, and a separate Manager approval permission "
         "is what lets a staff member clear somebody else's action with a PIN."),
   ("p", "That is a real control and it is worth knowing it exists before you go shopping "
         "for an app. It is also narrow in two ways that decide whether it helps you. It "
         "stops at the till, so it does nothing about the agent refunding from a laptop. "
         "And the gate is per action, never per amount."),
   ("p", "A merchant ran into the second one on 24 January 2024. Thirty day return window, "
         "some items not eligible for return at all, staff missing the receipt date and "
         "processing returns that should have been refused. Their words: they don't see a "
         "way to enforce return and refund policies on the POS device. The community answer "
         "was accurate and useless, set refunds to Approval required for those staff. The "
         "reply is the whole problem with an all or nothing gate: an approver with "
         "permissions would need to be on site at all times, which they cannot staff."),
   ("p", "Approval required on everything is not a policy, it is a queue, and a queue at a "
         "till gets switched off inside a week."),
  ]},

 {"h": "Flow watches returns closely and money loosely",
  "blocks": [
   ("p", "Flow publishes eighty four Shopify-built triggers. Returns got six of them on 16 "
         "August 2024: Return requested, Return approved, Return declined, Return "
         "cancelled, Return closed and Return reopened, plus a Cancel return action. That "
         "is a properly modeled lifecycle and you can build real automation on it."),
   ("p", "Money out has one trigger. Refund created starts a workflow when a user in your "
         "organization or a third party app partially or completely refunds an order. It "
         "hands your workflow the order. It does not hand you a decision, because by the "
         "time it fires there is nothing left to decide."),
   ("p", "There is a second reason not to lean on it. Shopify's own note on that trigger is "
         "that returns can't be created after an order is refunded, so a workflow reacting "
         "to a refund cannot open the return that the refund should have gone through. "
         "The record of what came back is already gone when your automation wakes up."),
   ("p", "None of the eighty four fires before an action, because that is not what a "
         "trigger is. Flow is an observer. Asking it to hold a refund is asking the smoke "
         "alarm to put the fire out."),
  ]},

 {"h": "The audit trail you would review cannot be exported",
  "blocks": [
   ("p", "Suppose you accept that refunds will go out unchecked and decide to review them "
         "every Monday instead. Shopify keeps two logs and neither one is a report."),
   ("p", "The store activity log covers changes made in the admin, with the date, the "
         "actor, the surface, the action and the resource, and it holds eighteen months. It "
         "says plainly that not every action in your Shopify admin is recorded, and it "
         "sends order actions somewhere else, to the order's own Timeline. You can filter "
         "by actor and action but you cannot search by keyword, you can page through only "
         "the first ten thousand matching entries, and entries can't be exported."),
   ("p", "The POS activity log is better aimed and smaller. It records voids, refunds, "
         "manual discounts and customer record access, each with the date, the location and "
         "the staff member, and it keeps one year. Manager approvals do not appear as "
         "events of their own, they sit inside an event's details. It cannot be exported "
         "either."),
   ("p", "A merchant asking for exactly this report got the honest answer. They wanted to "
         "see the partial refunds their support team hands out as goodwill, separated from "
         "ordinary returns and from checkout discounts, and said they can't seem to figure "
         "out a way to isolate those in reporting. The suggestions were a note prefix "
         "typed by hand on every refund, and an app whose own description says staff "
         "attribution begins on the day you install it."),
   ("p", "The discount half of the admin has the same hole, and a merchant trying to cap "
         "what staff could give away put it best: anyone can give any discount up to 100 "
         "percent which is basically losing money. The reply confirmed that Shopify's "
         "built-in discount system does not offer user-based limits."),
  ]},

 {"h": "Cancel is the button with no undo",
  "blocks": [
   ("p", "One of these switches is worse than the others, and it is not the refund one."),
   ("p", "A Plus merchant working with outsourced support agents asked in public whether "
         "those agents should hold refund and cancel rights at all, and what happens when "
         "it goes wrong: if someone were to mass cancel dozens of orders would we be able "
         "to undo it. The thread drifted into tagging suggestions and never answered the "
         "question."),
   ("p", "Here is the answer. Cancelling an order whose payment was never captured voids "
         "that payment, and Shopify's own page is unambiguous: if the payment wasn't "
         "captured, then the payment status changes to Voided. Restock inventory is "
         "selected by default, so stock moves too. And nowhere on that page is there a way "
         "to reverse a cancellation, because there is not one. A voided authorization "
         "cannot be captured later. You go back to the customer and ask them to pay again, "
         "and on a store that captures at fulfillment that is every open order in the "
         "queue."),
   ("p", "So the action that is hardest to walk back carries the least protection in the "
         "admin. That is usually the fact that moves this up a founder's list."),
  ]},

 {"h": "The only lever you have is who holds the button",
  "blocks": [
   ("p", "You cannot put a condition in front of a button Shopify ships, and no app can "
         "either. What you can change is who the button belongs to."),
   ("p", "Take Refund to original payment method and Cancel off every staff account that "
         "does not need them, which is most of them, and give them to one credential that a "
         "playbook holds. Your agents stop issuing refunds and start requesting them, "
         "inside the ticket they were already working in."),
   ("p", "Speed is what makes this survive contact with a support team. If a request takes "
         "four hours to come back, agents will route around it within a week and you are "
         "back where you started. If a request inside policy comes back approved and "
         "already issued in ten seconds, the new path is faster than opening the order in "
         "the admin, and the policy holds because it is the easy route rather than the rule "
         "nobody likes."),
   ("p", "Write the policy down first, as numbers rather than sentiments. Full refund under "
         "60 dollars on a damaged item with a photo, automatic. Store credit after the "
         "return window closes unless the item was faulty. Shipping never refunded on a "
         "change of mind. Anything over 300 dollars, any second refund to the same customer "
         "inside ninety days, and any cancellation of a captured order, to a person with a "
         "name."),
  ]},
]

PLAYBOOK_TRIGGER = ["On refund requested,", "and on every refund that lands anyway"]

PLAYBOOK_STEPS = [
    ("Write", "Write the policy down as numbers",
     ["Write the policy down", "as numbers"],
     "An approval workflow cannot be built on a policy nobody has written. Thresholds by "
     "amount, by order age, by reason code, by how many refunds that customer has already "
     "had, and by who is asking. Most teams discover at this step that three people have "
     "three different policies and that the generous one has been winning."),

    ("Move", "Move the button behind the playbook",
     ["Move the button behind", "the playbook"],
     "Remove Refund to original payment method and Cancel from the accounts that request "
     "refunds, and hold them in one credential the playbook uses. This is the only real "
     "gate available, because Shopify checks the grant and nothing else. Leave the grant in "
     "place for two or three named people so a human can always act when the automation is "
     "down."),

    ("Decide", "Decide inside policy in seconds",
     ["Decide inside policy", "in seconds"],
     "A request that satisfies the policy is approved, issued and written back to the "
     "ticket without waiting for anybody. This step is not a convenience, it is what keeps "
     "the rest of the design alive. An approval process slower than the admin button gets "
     "bypassed, and the bypass is somebody quietly keeping their old permission."),

    ("Send", "Send exceptions up with the evidence attached",
     ["Send exceptions up with", "the evidence attached"],
     "Anything outside policy goes to a named approver with the work already done: order "
     "value, what the customer has spent and returned before, the photo, the carrier scan, "
     "the clause it breaches and the amount being asked for. An approver who has to go and "
     "look things up approves on instinct, which is the same as no approver."),

    ("Watch", "Watch the doors the permission misses",
     ["Watch the doors the", "permission misses"],
     "The 2022 changelog says the refund permission applies in the admin and the mobile "
     "app, not in other Shopify or third party apps, so your returns portal, your helpdesk "
     "and your POS are separate doors with separate rules. Reconcile every refund that "
     "landed against the requests that were approved, and treat the difference as the real "
     "finding rather than noise."),

    ("Keep", "Keep a ledger you can export",
     ["Keep a ledger you", "can export"],
     "One row per refund: amount, order, customer, who asked, who or what approved it, "
     "which clause applied, and the reason in plain words. Shopify's two logs cannot be "
     "exported and the store log does not record order actions at all, so if you do not "
     "write this down it does not exist. This is also the file your accountant and your "
     "payment processor will eventually ask for."),

    ("Read", "Read the refund rate by agent every week",
     ["Read the refund rate by", "agent every week"],
     "Refunds as a percentage of orders, split by agent, by reason and by product. The "
     "point is not to catch anybody. It is that the number is usually concentrated: one "
     "agent who was never told the policy, one SKU that keeps arriving damaged, one week "
     "after a packaging change. All three are fixable, and none of them is visible in a "
     "total."),
]

AI_SECTION = {"h": "Where AI earns its place",
  "blocks": [
   ("p", "The gate itself is plumbing. Holding a credential, comparing a number to a "
         "threshold and calling a mutation is two weeks of work for a competent developer "
         "and there is no intelligence in any of it. The reason almost no store has one is "
         "that the interesting part is not the threshold."),
   ("p", "Your real refund policy is prose, and it is prose on purpose. Full refund if it "
         "arrived damaged and the photo shows it. Store credit after the window unless the "
         "fault is ours. Never refund shipping on a change of mind, unless the customer has "
         "spent four figures with us, in which case use judgment. A rules engine needs all "
         "of that rewritten as fields that do not exist on the order. A model reads the "
         "policy as written, reads the ticket, the photos, the carrier scan and the "
         "customer's history, and returns one line saying which clause applies and why."),
   ("p", "That one line is what makes the approval step survivable. The approver is not "
         "being asked to investigate, they are being asked to agree or disagree with a "
         "stated reason, which takes seconds and leaves a record of the disagreement when "
         "they say no. Collect a few hundred of those disagreements and you have the policy "
         "your team actually runs, which is rarely the one on the page."),
   ("p", "The third thing a model does that a threshold cannot is see the shape. A report "
         "says your team refunded 9,400 dollars in November. It does not say that nineteen "
         "of those refunds were the same engraved product, all since the packaging changed "
         "in September, and that the agents have been absorbing it one ticket at a time "
         "because no single one of them looked big. That observation is worth more than the "
         "9,400, because it is the one that stops the next 9,400."),
   ("p", "The limits are worth stating. A model should not be the last word on money: it "
         "proposes, the written policy decides, and a person signs anything outside it. "
         "Nothing holding the refund credential should run without a kill switch and a "
         "complete log, because you have concentrated a risk that used to be spread across "
         "eight accounts into one. And no amount of this fixes the apps, because only "
         "Shopify can put the permission check inside them."),
  ]}

CLOSING = {"h": "Do this before you close the laptop",
  "blocks": [
   ("p", "Three checks, about fifteen minutes, nothing to install."),
   ("p", "Open Users and permissions and write down every account holding Refund to "
         "original payment method and Cancel. Count them. Most stores find the honest "
         "answer is everybody, including two people who left and one agency that finished "
         "in the spring."),
   ("p", "Then pull last month's refunds, sort by amount, and take the top five. For each "
         "one, find out who approved it. If the answer for four of them is nobody, that is "
         "not a trust problem with your team. It is a missing field in your software, and "
         "your team has been covering for it."),
   ("p", "Last, open your returns app and your helpdesk and see who can refund from inside "
         "them. The changelog is clear that the Shopify permission does not reach there. "
         "That is the door most merchants have never checked, and it is usually the one "
         "standing open."),
  ]}

READING_CALLOUT = {
  "lead": "Two companion pieces if this one landed:",
  "links": [
    ("how-to-automate-returns-and-exchanges-on-shopify.html",
     "the return that will not approve itself",
     "on the approval step Shopify does make you do by hand, and"),
    ("how-to-refund-to-store-credit-on-shopify-instead-of-cash.html",
     "refunding to store credit instead of cash",
     "on deciding what form the money goes back in."),
  ]}

RELATED = [
    ("how-to-refund-to-store-credit-on-shopify-instead-of-cash.html", "research", 9,
     "How to refund to store credit on Shopify instead of cash",
     "Shopify will refund to store credit, but nothing decides when it should, nothing sets an expiry and no Flow action can issue it. The AI playbook that keeps the money in the store.",
     "NOV&nbsp;25"),
    ("how-to-spot-serial-returners-on-shopify.html", "research", 9,
     "How to spot serial returners on Shopify before you refund them again",
     "Shopify has no per customer return rate and its own returns metric counts size swaps. The AI playbook that scores the customer, not the order.",
     "NOV&nbsp;17"),
    ("how-to-automate-returns-and-exchanges-on-shopify.html", "research", 9,
     "How to automate returns and exchanges on Shopify",
     "Shopify makes you approve every return by hand and won't run a true exchange, so refunds leak revenue you already earned. The AI playbook that automates it.",
     "JUN&nbsp;09"),
]

FAQ = [
 ("Can you limit how much a staff member can refund on Shopify?",
  "No. Shopify's Orders permissions are grants rather than limits: an account either has "
  "Refund to original payment method and Refund to store credit or it does not, and once it "
  "has them it can refund any order for any amount at any time. The only related setting is "
  "the optional Over-refund orders previously refunded to store credit permission, which "
  "widens what an account can do rather than capping it. A merchant asking for per user "
  "caps on the discount side got the same answer, that Shopify's built-in discount system "
  "does not offer user-based limits. If you need a ceiling, the workable approach is to "
  "remove the permission from the accounts that handle requests and hold it in one "
  "credential an automation uses, so the ceiling lives in the automation."),

 ("Can you require approval before a refund on Shopify?",
  "In Shopify POS, yes. Return and exchange orders, Return ineligible items, Create "
  "unverified returns, Complete in-progress returns, Manage item restock, Remove "
  "unfulfilled items, Apply custom discounts and Apply discount codes can each be set to "
  "Allowed, Denied or Approval required, and a separate Manager approval permission lets a "
  "staff member clear another person's action with a PIN. Two limits matter. The setting is "
  "on the action rather than the amount, so it applies to every refund that staff member "
  "touches or none of them, and it covers the till rather than the admin. A merchant on 24 "
  "January 2024 was told to use it and replied that an approver with permissions would need "
  "to be on site at all times. In the Shopify admin there is no approval step at all."),

 ("Does Shopify log who issued a refund?",
  "Per order, yes: the refund appears on that order's Timeline with the staff member's "
  "name. Store wide, not usefully. The store activity log keeps eighteen months of admin "
  "changes with the actor, action and resource, but it states that not every action in your "
  "Shopify admin is recorded and it points order actions at the order Timeline instead, you "
  "cannot search it by keyword, you can page through only the first ten thousand matching "
  "entries, and entries can't be exported. The POS activity log does record voids, refunds "
  "and manual discounts with the staff member and location, keeps one year, shows manager "
  "approvals inside an event's details rather than as events, and also cannot be exported. "
  "A merchant who wanted to isolate goodwill refunds in reporting said they can't seem to "
  "figure out a way to isolate those in reporting, and the answers were a note prefix typed "
  "by hand and an app that only attributes refunds from the day it is installed."),

 ("Can Shopify Flow stop a refund before it goes out?",
  "No. Flow has eighty four Shopify-built triggers and every one of them fires on something "
  "that has already happened. The relevant one is Refund created, which starts a workflow "
  "when a user in your organization or a third party app partially or completely refunds an "
  "order, and by then the money has left. Flow is genuinely good on the return side, where "
  "six triggers landed on 16 August 2024 covering Return requested, approved, declined, "
  "cancelled, closed and reopened, plus a Cancel return action. There is also a trap worth "
  "knowing: returns can't be created after an order is refunded, so a workflow reacting to "
  "a refund cannot retroactively open the return it should have gone through."),

 ("If I remove the refund permission, can staff still refund through an app?",
  "Often, yes, and this is the part most merchants miss. The changelog that introduced the "
  "separate refund permission on 15 August 2022 says the new permission applies in the "
  "Shopify admin and mobile app, but not in other Shopify or third party apps. A returns "
  "portal, a helpdesk integration or any app holding a token with the orders scope can call "
  "refundCreate, which asks for that scope and nothing else and accepts an order ID, line "
  "items, transactions, an optional shipping amount, refund methods and a note, with no "
  "approver field and no limit. So each app is a separate door with its own permissions, and "
  "the only way to know they agree with your policy is to reconcile the refunds that landed "
  "against the requests that were approved."),

 ("Can AI approve Shopify refunds within policy?",
  "It can do the reading and the routing, which is the part that stalls. A model takes your "
  "policy as you wrote it, in prose, reads the ticket, the photos, the carrier scan and the "
  "customer's purchase and return history, and returns one line naming which clause applies "
  "and why, so a request inside policy is issued in seconds and anything outside it reaches "
  "a named approver with the evidence attached. Two things should stay with people. The "
  "written policy, not the model, decides what counts as inside, and a human signs every "
  "exception. Concentrating the refund credential in one automation also concentrates the "
  "risk, so it needs a kill switch, a complete exportable log, and two or three named humans "
  "who keep the permission for the days the automation is down."),
]

# One-line summary, used verbatim in the feed description and the llms.txt
# "Articles" list, so the two renditions cannot drift.
SUMMARY = (
 "Shopify's refund controls are grants rather than limits, so an account that may refund may "
 "refund anything. The Orders permissions include Edit orders, Apply discounts, Waive order "
 "balances, Return, Refund to original payment method, Refund to store credit and Cancel, "
 "each simply on or off, with no amount cap and no approval step anywhere in the admin; the "
 "only adjacent setting, Over-refund orders previously refunded to store credit, is another "
 "grant that widens what an account can do. Shopify split the refund permission out on 15 "
 "August 2022, announcing that staff can initiate refunds only if the Refund orders "
 "permission is explicitly granted to their staff account, and in the same post that the new "
 "permission applies in the Shopify admin and mobile app, but not in other Shopify or third "
 "party apps, which leaves every returns portal and helpdesk holding a token with the orders "
 "scope as a separate door; refundCreate asks for that scope and nothing else and has no "
 "approver or ceiling field. Shopify POS, on Pro, does have the approval step the admin "
 "lacks: Return and exchange orders, Return ineligible items, Create unverified returns, "
 "Complete in-progress returns, Manage item restock, Remove unfulfilled items, Apply custom "
 "discounts and Apply discount codes can each be Allowed, Denied or Approval required, with a "
 "Manager approval permission that clears an action by PIN, but the gate is on the action "
 "rather than the amount, which is why a merchant on 24 January 2024 who could not enforce "
 "return policies on the POS device replied that an approver with permissions would need to "
 "be on site at all times. Flow cannot help before the fact: of eighty four triggers the "
 "money-out one is Refund created, which fires when a user in your organization or a third "
 "party app partially or completely refunds an order, and returns can't be created after an "
 "order is refunded, while the six return triggers added on 16 August 2024 cover the return "
 "lifecycle rather than the refund. Nor can the logs be reviewed: the store activity log "
 "keeps eighteen months, states that not every action in your Shopify admin is recorded, "
 "sends order actions to the order Timeline, has no keyword search, pages only the first ten "
 "thousand entries and cannot be exported, and the POS activity log records voids, refunds "
 "and manual discounts for one year with manager approvals buried inside event details and "
 "also cannot be exported, which is why a merchant wanting to isolate goodwill refunds said "
 "they can't seem to figure out a way to isolate those in reporting. Cancel is worse than "
 "refund, because cancelling an uncaptured order voids the payment and nothing reverses it, "
 "which is what a Plus merchant with outsourced agents was asking when they wanted to know "
 "whether a mass cancellation could be undone and never got an answer. The playbook: write "
 "the policy down as numbers, move the button behind the playbook, decide inside policy in "
 "seconds, send exceptions up with the evidence attached, watch the doors the permission "
 "misses, keep a ledger you can export, and read the refund rate by agent every week. By "
 "Priya Singh, 2026-12-06."
)
