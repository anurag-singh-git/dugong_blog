# How to recover Shopify checkouts where the payment was declined

> She filled in the address, typed a card number and pressed Pay. The bank said no. Shopify filed her as an abandoned checkout and then, by its own documented rules, left her out of the recovery email.

- Canonical: https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html
- Author: Priya Singh (https://blog.dugong.live/priya-singh.html)
- Published: 2026-11-29
- Section: Research
- Word count: 2880
- Dispatch: Nº 153 · Research · 11 min read
- Full headline on page: How to recover Shopify checkouts where the payment was *declined*
- Keywords: shopify declined payment recovery, shopify abandoned checkout payment error, shopify card declined at checkout, shopify abandoned cart email not sending, recover failed payment shopify, shopify payment processing error abandoned checkout, shopify checkout decline reason, abandoned checkout timeline payment event, shopify failed checkout automation
- Entities: Shopify (https://www.wikidata.org/wiki/Q7501150); Payment processor (https://www.wikidata.org/wiki/Q12738586); Credit card (https://www.wikidata.org/wiki/Q161380); Business process automation (https://www.wikidata.org/wiki/Q5001911)
- Section anchors: The short answer (https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#h-the-short-answer); Shopify's own list says it will not send (https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#h-shopifys-own-list-says-it-will-not-send); The thread that has been open since 2023 (https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#h-the-thread-that-has-been-open-since-2023); The reason is in the timeline, and nowhere else (https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#h-the-reason-is-in-the-timeline-and-nowhere-else); The API knows every decline code, for orders you never got (https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#h-the-api-knows-every-decline-code-for-orders-you-never-got); What this leak is worth (https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#h-what-this-leak-is-worth); What Flow can do, and where it stops (https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#h-what-flow-can-do-and-where-it-stops); The playbook worth building this week (https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#h-the-playbook-worth-building-this-week); Where AI earns its place (https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#h-where-ai-earns-its-place); Do this before you close the laptop (https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#h-do-this-before-you-close-the-laptop); Common questions (https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#faq-heading); Read next (https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#related-heading)
- Sources: Shopify Help Center | Troubleshooting checkout and payment issues (https://help.shopify.com/en/manual/checkout-settings/troubleshooting-checkout-payments); Shopify Help Center | Recovering abandoned checkouts (https://help.shopify.com/en/manual/promoting-marketing/create-marketing/abandoned-checkouts); Shopify Help Center | Triggers in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/triggers); Shopify Help Center | Customer abandons checkout (Shopify Flow) (https://help.shopify.com/en/manual/shopify-flow/reference/triggers/customer-abandons-checkout); Shopify Dev | abandonedCheckouts query, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/queries/abandonedCheckouts); Shopify Dev | AbandonedCheckout object, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/objects/AbandonedCheckout); Shopify Dev | Abandonment object, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/objects/Abandonment); Shopify Dev | AbandonmentEmailState enum, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/enums/AbandonmentEmailState); Shopify Dev | OrderTransaction object, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/objects/OrderTransaction); Shopify Dev | OrderTransactionErrorCode enum, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/enums/OrderTransactionErrorCode); Shopify Dev | OrderTransactionStatus enum, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/enums/OrderTransactionStatus); Shopify Dev | WebhookSubscriptionTopic enum, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/enums/WebhookSubscriptionTopic); Shopify Community | Automation, failure to send abandonment emails for orders with payment declined (https://community.shopify.com/t/automation-failure-to-send-abandonment-emails-for-orders-with-payment-declined/240810); Shopify Community | Why isn't my abandoned cart automation triggering for all customers? (https://community.shopify.com/t/why-isnt-my-abandoned-cart-automation-triggering-for-all-customers/253545); Shopify Community | Why aren't my abandoned cart emails sending? (https://community.shopify.com/t/why-arent-my-abandoned-cart-emails-sending/145240); Shopify Community | Payment fails on store, best strategy to recover abandoned cart or checkout (https://community.shopify.com/t/payment-fails-on-store-best-strategy-to-recover-abandoned-cart-checkout/414913)
- Publisher: Dugong Field Notes, https://blog.dugong.live/ (Dugong, https://dugong.live)

---

A customer spends nine minutes on your store, picks two things, fills in a shipping address, types a card number and presses Pay.

The bank says no. She tries the same card once more, gets the same answer, and closes the tab.

By every measure you would use, she was the most committed buyer who visited your store that hour. She did not browse and drift. She got to the last field and was stopped by something that had nothing to do with wanting the order. Shopify files her as an abandoned checkout, and then, by its own documented rules, leaves her out of the recovery email.

## The short answer

A payment that fails at checkout usually does not create an order. Shopify records the attempt as an abandoned checkout and lists each attempt in that checkout's timeline.

But Shopify's own list of cases where the recovery email is not sent includes exactly this one: a payment processing error occurred when the customer tried to complete their checkout. The same list excludes payments that Shopify Payments blocked as high risk.

So the abandonment with the most intent behind it is the one that gets no follow-up. The working answer is to pull abandoned checkouts yourself, read the decline message off the timeline, and send a reply that matches the reason, because insufficient funds and a mistyped ZIP are two completely different conversations.

## Shopify's own list says it will not send

Start with the mechanism, because it is more sympathetic than it looks. A checkout counts as abandoned once it has been incomplete for more than ten minutes after the customer gave their email. The automation then sends after a delay you choose, to the online store and Buy Button channels only.

And then there is the exclusion list. Shopify is upfront about it. The recovery email is not sent when the customer completes a sale first, when a payment processing error occurred as they tried to complete their checkout, when you do not ship to their address, when they entered a phone number instead of an email, when the products are no longer available, when everything in the cart is free with no shipping fee, or when Shopify Payments blocked the payment as high risk.

Read that second item again. Every other case on the list is a good reason not to email: they already bought, you cannot ship it, there is nothing to sell them, there is no address to send to. The payment failure is the odd one out. Nothing about it says do not contact this person. It says this person tried to give you money.

One caveat on wording, because precision matters here. Shopify's page does not define whether every issuer decline counts as a payment processing error, so the exact boundary is not something you can quote with confidence. What merchants report is a good deal less ambiguous.

## The thread that has been open since 2023

In August 2023 a merchant opened a community thread saying the automated abandonment emails were not going out to customers who experience payment failures of any kind, a card declined situation being the obvious example, and that the automation was overlooking these scenarios.

June 2024, a second merchant: customers whose card payments are declined enter the abandoned checkout process but the email is not triggered, and because they had not reattempted the payment, all those customers were lost. August 2024, a third adds the detail that stings: you cannot manually trigger the abandoned checkout flow for that particular customer. October 2024, a fourth asks for a workaround. Nobody answers. Four posts, fourteen months, no Shopify staff reply, no solution.

Meanwhile, the merchants who open a different thread, the ones asking why their abandoned cart emails are not sending at all, get a prompt and useful reply listing the reasons, including this sentence: if a payment processing error occurred, then the email will not be sent. One of those threads ran from August 2022 to August 2023, seven posts, with an opening complaint that the automation had not sent for the last four weeks and every status reading scheduled. It ends with no confirmed cause.

So the behavior is known, the documentation is public, and the request to do something about it has been sitting in the open for three years. That is normally the shape of a problem worth automating around rather than waiting out.

## The reason is in the timeline, and nowhere else

Here is the part most merchants never find. Each time a customer tries to pay, a payment event is written into the timeline of the abandoned checkout. Orders, then Abandoned checkouts, open the checkout, expand the event, read the message.

The messages are specific and they are commercially different from each other. The card was declined by the payment processor. Card was declined. The 3-D Secure authentication failed. Blocked due to high risk of fraud. Inventory has run out. Plus the small mechanical ones: a card number in the wrong format, a CVV that did not match, a ZIP that did not match.

Treating those as one bucket is the mistake. Inventory has run out is a merchandising problem and a retry link is actively insulting. A failed 3-D Secure check means the customer's bank asked for a confirmation they did not finish, which almost always works second time and needs nothing but a nudge and an explanation. A mismatched ZIP is a typo you can fix in one sentence. Insufficient funds is the only one where the honest answer is to wait a few days.

Two things to know before you go looking. A checkout is only considered abandoned after more than ten minutes of being incomplete, so an attempt from the last few minutes may not show up there yet. And a card decline is the issuing bank refusing the transaction, which is why the timeline tells you what happened and never why. The bank makes that call, not Shopify, and it does not explain itself.

## The API knows every decline code, for orders you never got

If you plan to build this, the first instinct is to query it. That instinct runs into a wall quickly.

The `AbandonedCheckout` object holds the recovery URL, the customer, both addresses, the line items, discount codes, custom attributes, the note, the totals and tax lines, and the created, updated and completed timestamps. There is no payment field on it. No transaction, no gateway, no decline reason, nothing about the attempt at all.

The `Abandonment` object, which is what Shopify Flow hands you, adds the marketing side and no more: `emailState` with three values, NOT_SENT, SCHEDULED and SENT, plus `emailSentAt`, `daysSinceLastAbandonmentEmail`, `hoursSinceLastAbandonedCheckout`, `inventoryAvailable`, `customerHasNoOrderSinceAbandonment`, and flags for whether the visit came from the online store, the Shop app or Shop Pay. Useful for bookkeeping. Silent on payments.

Now the irony. Shopify models payment declines in considerable detail, one step too late. An `OrderTransaction` carries a status of SUCCESS, FAILURE, ERROR, PENDING, AWAITING_RESPONSE or UNKNOWN, and an `errorCode` described as a standardized error code independent of the payment provider. There are 51 of those codes, and they are exactly the vocabulary this job needs: CARD_DECLINED, INSUFFICIENT_FUNDS, EXPIRED_CARD, INCORRECT_CVC, INCORRECT_ZIP, AUTHENTICATION_REQUIRED, CARD_TESTING, RETRY_DECLINED, CALL_ISSUER for when the issuer declined and the customer should contact them, and DO_NOT_HONOR for when the issuer declined without giving a reason.

And that object represents a payment transaction associated with an order. The decline you are trying to recover is the reason no order exists. So the structured, machine-readable reason is available for every payment that worked, and a line of human prose in a timeline is what you get for the ones that did not.

The `abandonedCheckouts` query is still where you start. It needs read_orders plus the abandoned checkout permission, and it filters by recovery state, email state, status and dates, which is enough to pull the set and then go read the timelines. One date worth noting if an app will be doing this for you: from 1 December 2026 for public apps and 1 January 2027 for custom apps, the recovery URL requires approval for all four protected customer fields, and partial approval is not enough. Sort the data access before you build on it.

## What this leak is worth

Nobody can give you an industry number for this that means anything, because it depends entirely on your payment mix, your markets and your average order value. What you can do is read your own.

A merchant posting in May 2025 about a Shop Pay store put it plainly: more than half of their checkouts failed that day, about a fifth of them on insufficient funds, and the rest just failed. Whatever the real split is on your store, the arithmetic is the same shape. Take last month's abandoned checkouts, open the ones with a payment event, count them, multiply by your average order value, and then subtract nothing at all, because none of them received an email.

There is also a deadline on the evidence. Abandoned checkouts older than three months are deleted automatically, and the record, the recovery link and the timeline message go together. A decline you never looked at is not sitting in a backlog you can work later. It is gone in ninety days, and so is the proof of how much it cost.

## What Flow can do, and where it stops

Flow does have a Customer abandons checkout trigger, and it is better than it sounds in one respect: card testing and bot checkout attempts do not create abandoned checkouts, so the junk stays out of your queue without you filtering for it. The default template sends an email ten hours after a customer reaches checkout and does not order, and by default it sends to customers subscribed to marketing.

Two walls, though. The actions documented on that trigger are adding and removing customer tags, removing or updating a customer metafield, and updating the customer note. And no trigger in Flow's list fires on a failed or declined checkout payment. The payment-shaped triggers are order transaction created, tender transaction created, payment schedule is due, dispute created, refund created, and subscription billing attempt failure, which is subscription billing and nothing else. The webhooks agree: the checkout topics are described only as occurring whenever a checkout is created, updated or deleted.

Which leaves Flow doing the bookkeeping. It can tag the customer, and through `emailState` it can tell you whether an abandonment was emailed, scheduled or skipped. That is genuinely worth having, because it is how you separate the abandonments the automation handled from the ones it quietly excluded. Reading the reason and writing the right reply has to happen somewhere else.

One decision to make deliberately rather than by default: Shopify's template sends to customers subscribed to marketing. A message about a purchase somebody just attempted is a different kind of message from a promotion, and where you are allowed to send it depends on your jurisdiction and on what your consent record actually says. Decide that with whoever owns it, and write the rule down, rather than inheriting a default that was built for a newsletter.

## The playbook worth building this week

Seven steps. The first two are retrieval, the third is the one that earns the money, and the last four are the loop.

```
# trigger
On checkout abandoned
after a failed payment

# steps
1. Separate the declines
   from the browsers
2. Read the reason off the
   timeline
3. Match the reason to the
   fix
4. Send the message the
   reason earns
5. Make the retry one tap
6. Escalate the orders
   worth a call
7. Count the declines you
   recovered
```

**Separate the declines from the browsers.** Pull abandoned checkouts on a schedule and split them in two: the ones whose timeline carries a payment event, and everything else. Those two groups want different messages, different timing and different reporting, and most stores have never looked at them apart. Do this first and the rest of the playbook has a queue to work on.

**Read the reason off the timeline.** It is prose, not a code, and it is worded differently by each gateway, so this is parsing rather than a lookup. Record what you read against the checkout, because the reason is the only thing that makes the next step possible and it disappears with the checkout in ninety days.

**Match the reason to the fix.** Five buckets cover almost everything. A bank refusal with no detail. Insufficient funds. A details mismatch, meaning the ZIP, the CVV or the card number. A failed bank confirmation step. And not a payment problem at all, which is where inventory has run out lands. Each bucket gets its own message and its own timing, decided once, up front, by a person.

**Send the message the reason earns.** This is where one generic nudge throws away the work. A details mismatch wants a single line naming the field to check. A failed confirmation wants a plain explanation of what their bank asked for. Insufficient funds wants no urgency and no discount tonight, and a quiet return in a few days. An out of stock line wants an apology and an alternative, never a link back to a thing you cannot sell.

**Make the retry one tap.** The recovery URL restores the cart, the addresses and the shipping choice. Use it. Asking somebody who has already filled in a checkout once to do the whole thing again is how you lose the ones you just worked to reach.

**Escalate the orders worth a call.** Above whatever threshold matters in your business, a declined checkout deserves a person. High value orders fail on card limits and bank fraud holds more often than small ones, and those are the exact cases a human solves in four minutes and an email never solves at all.

**Count the declines you recovered.** Declines seen, messages sent, orders completed afterwards, revenue recovered, split by reason bucket. Without it you cannot tell whether the insufficient funds message is worth sending, and that is the one most likely to be noise.

## Where AI earns its place

The mechanical half of this is ordinary engineering: a scheduled query, a filter, a template. The half that has never been worth building is the judgment, and it sits in two places.

The first is the reading. The timeline message is a sentence written for a human to glance at, phrased differently by every gateway, and sometimes several of them on one checkout as the customer tried again. A model reads those and tells you which bucket this is, including the cases a regular expression gets wrong, like a message that names fraud screening rather than the issuer.

The second is the wording. The difference between a decent recovery message and a bad one is almost entirely whether it speaks to the actual reason. There is also a judgment about repetition: one decline and four declines on the same card are not the same customer, and the fourth is sometimes a signal to stop rather than a sales opportunity.

The limits are worth stating plainly, because this is a payments problem and payments problems have hard edges. No automation can make an issuer approve a card. None can tell you why the bank said no, because the bank does not say. None can recover an attempt Shopify never filed, which includes the card testing and bot attempts that never become abandoned checkouts in the first place. And the question of whether a decline ever justifies a discount should stay with a person, because somebody whose card was refused has already decided to buy and paying them to decide again is a strange way to spend margin.

## Do this before you close the laptop

Three things, about twenty minutes, nothing to install.

Open Orders, then Abandoned checkouts, and take the five most recent. Expand the timeline on each one and count how many carry a payment event. That number out of five is the share of your abandonment reporting that is not abandonment at all.

For those, check what left your store afterwards. If the email column reads scheduled or not sent on a checkout where somebody typed a card number, you have found the leak and the evidence on the same screen.

Then do the arithmetic once. Declines with a payment event last month, times your average order value. Write the number down. It is the budget for fixing this, and in most stores that run any volume it is larger than the thing people are arguing about in the marketing meeting.

> **◆ READING** Two companion pieces if this one landed: [the payment that never became an order](https://blog.dugong.live/how-to-catch-shopify-payments-with-no-order.html), on the opposite failure where the money goes through and no order appears, and [the abandoned cart that gets one email](https://blog.dugong.live/how-to-set-up-an-abandoned-cart-email-sequence-on-shopify.html), on the recovery sequence Shopify does send and where it runs out.

If you have a version of this story, the Black Friday hour where half the checkouts failed, the customer who emailed to ask why their card would not work, the abandoned checkout report you stopped trusting, the inbox is open: `field-notes@dugong.live`. We are collecting case studies for the next issue.

---

## Common questions

### Does Shopify send an abandoned cart email when the payment is declined?

No, and it is documented rather than broken. Shopify's own list of cases where the recovery email is not sent includes a payment processing error occurring when the customer tried to complete their checkout, alongside the customer completing a sale first, a shipping address you do not ship to, a checkout where only a phone number was entered, products that are no longer available, an order that is entirely free with no shipping fee, and a payment Shopify Payments blocked as high risk. The page does not spell out whether every issuer decline counts as a payment processing error, so treat the exact boundary as unconfirmed. What merchants report is consistent. A thread opened in August 2023 and still being answered in October 2024, four posts, no Shopify staff reply and no solution, says the emails are not going out to customers who experience payment failures of any kind. One merchant in June 2024 added that those customers had not reattempted the payment, so they were all lost, and another in August 2024 pointed out that you cannot manually trigger the abandoned checkout flow for a single customer. If you want these people contacted, you have to do it yourself.

Permalink: https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#faq-1

### Where can I see why a Shopify checkout payment failed?

In the abandoned checkout's timeline. A payment that fails at checkout usually does not create an order; the attempt is recorded as an abandoned checkout instead, and each attempt is listed in that checkout's timeline. Go to Orders, then Abandoned checkouts, open the customer's checkout, expand the payment event and read the message. The wording you will see includes the card was declined by the payment processor, card was declined, the 3-D Secure authentication failed, blocked due to high risk of fraud and inventory has run out, plus card number format and CVV or ZIP errors. Two caveats worth knowing before you go looking. A checkout is only considered abandoned after it has been incomplete for more than ten minutes, so an attempt from the last few minutes may not be listed there yet. And a card decline is the issuing bank rejecting the transaction, which is why the message tells you what happened and never why: the bank makes that decision, not Shopify.

Permalink: https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#faq-2

### Can I get a Shopify checkout's decline reason from the API?

Not from the abandoned checkout. The AbandonedCheckout object carries the recovery URL, the customer, the billing and shipping addresses, line items, discount codes, custom attributes, the note, the totals and tax lines, and the created, updated and completed timestamps. There is no payment field, no transaction, no gateway and no decline reason. The Abandonment object that Shopify Flow hands you is the same story with marketing fields bolted on: emailState, whose three values are NOT_SENT, SCHEDULED and SENT, plus emailSentAt, daysSinceLastAbandonmentEmail, hoursSinceLastAbandonedCheckout, inventoryAvailable, customerHasNoOrderSinceAbandonment, and flags for whether the visit came from the online store, the Shop app or Shop Pay. Shopify does model declines in detail, one step too late. OrderTransaction carries a status of SUCCESS, FAILURE, ERROR, PENDING, AWAITING_RESPONSE or UNKNOWN and an errorCode described as a standardized error code independent of the payment provider, with 51 values including CARD_DECLINED, INSUFFICIENT_FUNDS, EXPIRED_CARD, INCORRECT_CVC, INCORRECT_ZIP, CALL_ISSUER and DO_NOT_HONOR. That object represents a payment transaction associated with an order, which is exactly the thing the decline stopped from existing. So the structured reason exists for the payments that worked, and a line of prose exists for the ones that did not.

Permalink: https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#faq-3

### Can Shopify Flow react to a declined payment at checkout?

Not to the decline itself. Flow has a Customer abandons checkout trigger, and the API objects it exposes are Customer and Abandonment, neither of which carries a payment attempt. The actions documented on that trigger are adding and removing customer tags, removing or updating a customer metafield, and updating the customer note. Nothing in the trigger list fires on a failed or declined checkout payment either: the payment-shaped triggers are order transaction created, tender transaction created, payment schedule is due, dispute created, refund created, and subscription billing attempt failure, which covers subscription billing and nothing else. The webhook side matches. The checkout topics are described only as occurring whenever a checkout is created, updated or deleted, with no mention of payment status. What Flow genuinely helps with is bookkeeping: it can tag the customer, and through emailState it can tell you whether Shopify emailed that abandonment or not, which is how you separate the ones the automation handled from the ones it skipped. Reading the reason and writing the right reply has to happen somewhere else.

Permalink: https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#faq-4

### How long do I have to recover a declined Shopify checkout?

Technically ninety days, commercially a few hours. Abandoned checkouts older than three months are deleted automatically, which takes the record, the recovery link and the timeline message with them, so a backlog nobody has looked at cannot be worked later. The useful window is far shorter than that. Shopify's own abandoned checkout automation sends ten hours after the customer reaches checkout without ordering, and ten hours is tuned for someone who wandered off, not for someone whose bank refused a card while they were holding it. Insufficient funds is the one reason with a natural delay built in, because the answer may honestly be different after payday, so it earns a second attempt days later rather than minutes. Everything else is best answered the same hour, while the customer still remembers trying: a mistyped billing ZIP, a bank confirmation step they did not finish, an expired card they can replace in thirty seconds. Waiting ten hours on those converts a fixable typo into a lost sale.

Permalink: https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#faq-5

### Can AI recover Shopify checkouts that failed on a card decline?

Most of it, and the honest version is clear about the rest. An agent can query abandoned checkouts on a schedule, pull out the ones carrying a payment event, read the timeline message, which is prose written for a human and worded differently by each gateway, and map it to a cause. Then it writes what that cause earns: wait and retry for insufficient funds, one line about the billing ZIP for an address mismatch, a plain explanation of the bank confirmation step for a 3-D Secure failure, and an apology with an alternative rather than a retry link when the real reason was that inventory ran out. It can count repeat attempts, which is what separates a customer having a bad evening from a pattern worth a second look. What it cannot do: make an issuer approve a card, tell you why the bank declined, because the bank does not say, or recover an attempt Shopify never filed, which includes the card testing and bot attempts that do not create abandoned checkouts at all. The discount question should stay with a person, because a decline is not by itself a reason to pay someone to buy from you.

Permalink: https://blog.dugong.live/how-to-recover-shopify-checkouts-where-the-payment-was-declined.html#faq-6

---

## Read next

- [The payment that never became an order](https://blog.dugong.live/how-to-catch-shopify-payments-with-no-order.html): Shopify files the checkout as abandoned while the money settles in your gateway. The AI playbook that reconciles both sides daily.
- [The abandoned cart that gets one email](https://blog.dugong.live/how-to-set-up-an-abandoned-cart-email-sequence-on-shopify.html): Shopify sends one generic abandoned checkout email and stops: no sequence, no personalization, often no contact saved. The AI playbook that recovers more carts.
- [The card-testing attack that floods your store overnight](https://blog.dugong.live/how-to-stop-card-testing-attacks-on-shopify.html): Bots run stolen cards through your Shopify checkout in tiny overnight orders and you eat the fees. The AI playbook that spots the attack and shuts it down.
