# How to verify COD orders on Shopify before you ship

> Shopify will take a cash on delivery order, mark it unpaid and tell you nothing else about it. No risk level, no phone check, no way to pause it while you find out whether the buyer meant it. The courier finds out for you, and charges you both ways.

- Canonical: https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html
- Author: Priya Singh (https://blog.dugong.live/priya-singh.html)
- Published: 2026-11-24
- Section: Research
- Word count: 2467
- Dispatch: Nº 149 · Research · 8 min read
- Full headline on page: How to *verify COD orders* on Shopify before you ship
- Keywords: verify cod orders shopify, cash on delivery verification shopify, fake cod orders shopify, reduce rto on cod orders, disable cod for risky customers shopify, hide cash on delivery at shopify checkout, shopify flow cod orders, cod order confirmation automation, shopify cod fraud, cod refused at delivery
- Entities: Shopify (https://www.wikidata.org/wiki/Q7501150); Cash on delivery (https://www.wikidata.org/wiki/Q1365416); Order fulfillment (https://www.wikidata.org/wiki/Q1473552); Business process automation (https://www.wikidata.org/wiki/Q5001911)
- Section anchors: The short answer (https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html#h-the-short-answer); Fraud analysis reads cards, so COD ships unscored (https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html#h-fraud-analysis-reads-cards-so-cod-ships-unscored); What Shopify thinks a COD order is (https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html#h-what-shopify-thinks-a-cod-order-is); Flow fires too early or too late (https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html#h-flow-fires-too-early-or-too-late); Hiding COD at checkout is a function, not a setting (https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html#h-hiding-cod-at-checkout-is-a-function-not-a-setting); Asked for a year, answered by apps (https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html#h-asked-for-a-year-answered-by-apps); What the automation actually has to do (https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html#h-what-the-automation-actually-has-to-do); Do this before you close the laptop (https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html#h-do-this-before-you-close-the-laptop); Common questions (https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html#faq-heading); Read next (https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html#related-heading)
- Sources: Shopify Help Center | Manual payment methods (https://help.shopify.com/en/manual/payments/manual-payments); Shopify Help Center | Reviewing orders with fraud analysis (https://help.shopify.com/en/manual/fulfillment/managing-orders/protecting-orders/fraud-analysis); Shopify Help Center | Fraud Control app (https://help.shopify.com/en/manual/payments/fraud-prevention/fraud-control-app); Shopify Help Center | Supported countries for Shopify Payments (https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries); Shopify Help Center | Triggers in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/triggers); Shopify Help Center | Order risk analyzed (Shopify Flow) (https://help.shopify.com/en/manual/shopify-flow/reference/triggers/order-risk-analyzed); Shopify Help Center | Order paid (Shopify Flow) (https://help.shopify.com/en/manual/shopify-flow/reference/triggers/order-paid); Shopify Help Center | Actions in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/actions); Shopify Help Center | Cancel order (Shopify Flow) (https://help.shopify.com/en/manual/shopify-flow/reference/actions/cancel-order); Shopify Help Center | Customizing payment methods and delivery options at checkout (https://help.shopify.com/en/manual/checkout-settings/checkout-customization); Shopify Help Center | Editing the checkout form options (https://help.shopify.com/en/manual/checkout-settings/checkout-form-options); Shopify.dev | Create the payments function (https://shopify.dev/docs/apps/build/checkout/payments/create-payments-function); Shopify.dev | OrderRiskAssessment object, Admin GraphQL API (https://shopify.dev/docs/api/admin-graphql/latest/objects/OrderRiskAssessment); Shopify.dev | OrderCancelReason enum, Admin GraphQL API (https://shopify.dev/docs/api/admin-graphql/latest/enums/OrderCancelReason); Shopify Community | How to disable Cash on Delivery (COD) for customers with more than one active order (https://community.shopify.com/t/how-to-disable-cash-on-delivery-cod-for-customers-with-more-than-one-active-order/569730); Shopify Community | Automating fraud detection and restricting COD for tagged orders (https://community.shopify.com/t/automating-fraud-detection-and-restricting-cod-for-tagged-orders-using-shopify-flow-and-scripts/362132)
- Publisher: Dugong Field Notes, https://blog.dugong.live/ (Dugong, https://dugong.live)

---

A cash on delivery order came in at eleven at night. You packed it, the courier took it, and nine days later it came back to you unopened with a return leg on the invoice.

Nobody stole anything. Nobody disputed anything. The buyer just did not want it by the time the van arrived, or never meant to buy it at all.

Shopify let that order through with no score, no check, and no way to pause it, because as far as the platform is concerned a COD order is a note saying the money will turn up later.

## The short answer

Shopify does not assess a COD order at all. Its fraud analysis works with online credit card orders that Shopify can verify, and a cash on delivery order is a [manual payment method](https://help.shopify.com/en/manual/payments/manual-payments): Shopify records that money is owed and waits for you to mark it paid. No risk level, no verification, no hold.

Which leaves the checks that actually matter for COD to you. Is this phone number real. Has this buyer refused a parcel from you before. Is this the third order to the same address tonight. Shopify holds most of those answers in fields on the order and reads none of them.

The fix is one step inserted between the order and the label: score every COD order on your own signals, reach the buyer where they answer, hold fulfillment while you wait, and offer prepaid before you cancel anything.

## Fraud analysis reads cards, so COD ships unscored

This is the part most merchants assume is covered, and it is worth reading Shopify's own wording.

[Fraud analysis](https://help.shopify.com/en/manual/fulfillment/managing-orders/protecting-orders/fraud-analysis) works with online credit card orders that Shopify can verify. That is the whole scope. Look at what the indicators measure and you can see why: whether the credit card used for the order passes Address Verification System (AVS) checks, whether the customer provided the correct Card Verification Value (CVV) code, whether the customer's location matches the payment method, whether there's unusual device or network activity, and whether the customer tried to use more than one credit card.

Every one of those is a property of a card. A COD order presents no card, so there is nothing to score and no recommendation to hand you.

Shopify does publish a list of orders that don't receive a fraud recommendation: test orders, free orders, orders paid in full with a gift card, Point of Sale orders, B2B orders, and subscription renewal orders. COD is not on it, which is easy to misread as good news. It is on no list because it never qualified for analysis to begin with.

The tooling that works before checkout is out of reach for most COD stores too. [Fraud Control](https://help.shopify.com/en/manual/payments/fraud-prevention/fraud-control-app) checkout rules are only available for merchants using Shopify Payments, which quietly excludes the places COD actually sells. The [supported country list](https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries) runs to 41 entries today, and India, Egypt, Indonesia, Malaysia, Thailand, the Philippines and Vietnam are not among them. If that is where your volume sits, the rules engine, the checkout blocking and the risk score are features of a product you cannot switch on.

## What Shopify thinks a COD order is

Not a risk. An accounting state.

Shopify's manual payments page puts COD in plain company: common types of manual payments include cash on delivery (COD), money orders, and bank transfers. The workflow it describes is bookkeeping from end to end. After you receive payment for a customer's order, you can mark the order as paid on the order details page and fulfill the order as you would if they had made an online payment.

Even the status is unsettled. The same help page says in one place that orders which accept manual payments are marked as unpaid on the Orders page, and in another that the order is marked as Pending. Whichever label you see, it carries no judgment about whether the order is any good.

There is one real upside, and it is why COD keeps growing: you aren't charged third-party transaction fees for manual payments. You pay in freight and failed deliveries instead, which is a cost that does not show up on a payments dashboard at all.

One small sign of how little attention this flow gets: Cash on Delivery (COD) is a reserved name, so you cannot even reuse the wording for a custom manual method of your own. The feature exists, it is named, and nothing in the platform asks whether a given COD order is likely to be collected.

## Flow fires too early or too late

If you automate on Shopify Flow, this is where the timing gets awkward, and it is worth knowing before you design anything.

The [trigger](https://help.shopify.com/en/manual/shopify-flow/reference/triggers) you would reach for first is [Order risk analyzed](https://help.shopify.com/en/manual/shopify-flow/reference/triggers/order-risk-analyzed), which starts a workflow when an order's fraud analysis is complete, and is only invoked for Shopify risk assessments and not for third-party assessments. For a COD order no analysis runs, so nothing ever completes and the workflow never starts.

[Order paid](https://help.shopify.com/en/manual/shopify-flow/reference/triggers/order-paid) is worse timed than it looks. An order is in paid status after a credit card payment has been captured, or when an order using a manual payment method is marked as paid. For COD that moment arrives after the courier has handed over the goods and collected the cash, which is after every decision you wanted to make.

So you are left with Order created, which fires on everything and knows nothing, and you assemble the rest yourself.

The [action](https://help.shopify.com/en/manual/shopify-flow/reference/actions) side is better than its reputation. You can add order tags, hold a fulfillment order, and [cancel the order](https://help.shopify.com/en/manual/shopify-flow/reference/actions/cancel-order), an action that cancels the order that triggers the workflow, and voids the authorization, with a required Reason, an optional Staff note, a Restock items option and a Send a notification to the customer checkbox. Note one line in that documentation: it doesn't void shipping labels that were already purchased for the order. Cancel before you buy the label, not after.

What is missing is the one thing the decision rests on. There is no native Flow action that sends an SMS, a WhatsApp message or a call, and Send internal email is described as best used to send emails to staff. Flow can tag, hold and cancel a COD order. It cannot ask the buyer a single question. For that you are on Send Admin API request, which can use most mutations, including those not yet available as actions in Flow, or on an app.

## Hiding COD at checkout is a function, not a setting

The other half of the job is stopping the worst COD orders from being placed at all, and that lives in a different part of the platform.

A [payment method customization](https://help.shopify.com/en/manual/checkout-settings/checkout-customization) allows you to sort, reorder, hide, rename payment methods and set payment terms on a checkout. The entry price is lower than merchants expect, since your store must be subscribed to at least the Basic plan, but it is not a settings screen: to implement these customizations, install a payment customization app from the Shopify App Store.

Shopify's [own developer tutorial](https://shopify.dev/docs/apps/build/checkout/payments/create-payments-function) for this uses COD as the worked example. The function hides a payment method with a name containing Cash on Delivery when the cart total purchase amount is above 100. You can activate a maximum of twenty-five payment customization functions on each store, and in Point of Sale they do not currently run.

Two things follow for anyone planning around it. The method is matched by display name, so renaming COD in your admin can switch your own rule off silently. And the function reads the cart, not the customer. It can hide COD above a basket value. It cannot hide COD from the buyer who refused two parcels last month, which is the rule every COD merchant actually wants.

## Asked for a year, answered by apps

The public record here is thin, and the shape of it is the finding.

In October 2025 a merchant asked the community [how to disable COD for customers with more than one active order](https://community.shopify.com/t/how-to-disable-cash-on-delivery-cod-for-customers-with-more-than-one-active-order/569730). The ask was precise: if a customer already has one pending or unfulfilled order, they should not be able to place another order using COD. Seven replies arrived over the following ten months, the last in August 2026. Every one is an app, a Plus-only script, or a manual tagging routine. One says it flatly: this isn't possible with Shopify settings alone. Another, ten months later, says Shopify will not do this out of the box on standard plans.

The sentence worth carrying away is about timing: Shopify Flow runs post-order, so it can't prevent COD selection at checkout. That is the same wall from the other side.

One reply in that thread claims the opposite, that Shopify now lets you hide payment methods based on customer order history using standard settings or Flow. Nothing in the thread supports it and nothing in the documentation does either. A year-old question with seven answers that contradict each other is what a thin public record looks like, and it is why most stores end up buying an app before they have worked out what their own rule should be.

A Plus merchant hit the same wall from the inside in September 2024, asking how to [restrict COD for orders Flow had already tagged](https://community.shopify.com/t/automating-fraud-detection-and-restricting-cod-for-tagged-orders-using-shopify-flow-and-scripts/362132). The tagging half, in his words, seems to work well. The part he wanted, to automatically remove the COD payment method from the available payment options during checkout, never arrived. No Shopify employee has posted in either thread.

## What the automation actually has to do

As a Dugong playbook, in plain prose:

```
# trigger
On every COD order, before
a label exists

# steps
1. Score it on your own
   signals
2. Rank by what refusal
   costs
3. Ask on the channel they
   answer
4. Hold fulfillment while
   you wait
5. Offer prepaid before you
   refuse
6. Write the verdict on the
   order
7. Cancel late, and feed it
   back
```

Step one is made of fields you already have. A phone number no courier can dial in the destination country. An address with no building number and no landmark. A first order, at two in the morning, at three times your median COD value. Four orders to one address in one evening under four different names. None of that is a score anywhere in Shopify, and all of it is sitting on the order.

Step two is what keeps the policy alive past week two. Verifying every COD order by hand is a full-time job nobody is going to staff. Rank by what a refusal would cost, which is the round trip plus the handling plus the stock sitting in a van for a week, and verify the slice where that number is worth a message. Auto-approve the rest. A store doing two hundred COD orders a day usually finds the worthwhile slice is fifteen of them.

Step three is the step Shopify cannot do for you, and the one buyers respond to. COD buyers often give a phone number and no email, because the courier needs the phone anyway. One message on the channel they use, one reply, and the answer timestamped on the order. Confirmation has to be as easy as ignoring it, or you have just invented a second reason for the order to fail.

Step four is a real hold, not a note. Hold the fulfillment order so it drops out of the pick list, instead of leaving it in the queue looking identical to a prepaid order that somebody will pack by mistake, and release it automatically the moment the buyer confirms.

Step five is the one that makes money rather than saving it. Somebody choosing COD is telling you they do not trust the transaction yet. A prepaid alternative with a small incentive, offered in the same message as the confirmation, converts a decent share of the orders you would otherwise have cancelled. Refusal is the last option, not the first.

Step six puts the verdict where people look. The Admin API treats an [order risk assessment](https://shopify.dev/docs/api/admin-graphql/latest/objects/OrderRiskAssessment) as a first-class thing: a risk assessment for an order, carrying a risk level, facts whose values are specific to the provider, and a provider that is null if the assessment was provided by Shopify. You can write your own. Unverified COD orders start at the level Shopify calls NONE, meaning the risk assessment will not provide a recommendation for the order, which is an honest description of where every one of them begins. Tag the order as well, because tags are what Flow conditions can read.

Step seven is the feedback loop, and it starts with an annoyance. The [six cancellation reasons](https://shopify.dev/docs/api/admin-graphql/latest/enums/OrderCancelReason) Shopify accepts are CUSTOMER, DECLINED, FRAUD, INVENTORY, OTHER and STAFF. None of them says the buyer never answered. Pick one, write the real reason in the staff note, and keep the signal, because this month's refusals are the only training data your scoring will ever get.

## Do this before you close the laptop

Three things, about half an hour, nothing to install.

Export your last fifty refused or returned COD orders, and fifty that delivered cleanly, and put them side by side. Look for one field that separates the two piles: order value, hour of day, repeat customer or not, phone number shape, city. Most stores find a usable signal before they reach the bottom of the sheet.

Then open your [checkout form options](https://help.shopify.com/en/manual/checkout-settings/checkout-form-options). The customer contact method is either Phone number or email, or Email, and Email is selected by default on new stores, which for a COD store is the wrong default. There is also no option to require both an email address and a phone number as the contact method, so if your courier needs a number, set the shipping address phone number to Required as well.

Last, pick your COD orders above the median value for one week and confirm them by hand before they are packed. It is a tedious week and it gives you the two numbers that decide everything else: how many buyers answer, and how many of the ones who answer actually take the parcel.

> **◆ READING** Two companion pieces if this one landed: [the high-risk flag that makes you guess](https://blog.dugong.live/how-to-handle-high-risk-orders-on-shopify.html), on the orders Shopify does score and still leaves you guessing, and [return to sender orders](https://blog.dugong.live/how-to-handle-return-to-sender-orders-on-shopify.html), on what to do with the parcel once it is already coming back.

If you run COD volume and have a version of this story, the week your refusals doubled, the address that ordered four times in one night, the courier invoice nobody could explain, the inbox is open: `field-notes@dugong.live`. We are collecting case studies for the next issue.

---

## Common questions

### Does Shopify's fraud analysis score cash on delivery orders?

No. Shopify's help center is explicit about the scope: fraud analysis works with online credit card orders that Shopify can verify. A COD order has no card in it, so there is nothing to verify and no recommendation to give. Look at what the indicators actually measure and the reason is obvious. They are whether the credit card used for the order passes Address Verification System (AVS) checks, whether the customer provided the correct Card Verification Value (CVV) code, whether the customer's location matches the payment method, whether there's unusual device or network activity, and whether the customer tried to use more than one credit card. Every one of those is a property of a card. Shopify does publish a list of orders that don't receive a fraud recommendation, including test orders, free orders, orders paid in full with a gift card, Point of Sale orders, B2B orders, and subscription renewal orders. COD is not on that list because it never qualified in the first place.

Permalink: https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html#faq-1

### Can you stop a customer placing a second COD order while the first one is unfulfilled?

Not with anything Shopify ships. A merchant asked for exactly this in October 2025: if a customer already has one pending or unfulfilled order, they should not be able to place another order using COD. Seven replies arrived over the next ten months and every one of them was an app, a Plus-only script, or a workaround. One reply states it plainly: this isn't possible with Shopify settings alone. Another, in August 2026, says Shopify will not do this out of the box on standard plans. The reason given in the thread is the one that matters for anyone building this: Shopify Flow runs post-order, so it can't prevent COD selection at checkout. You can stop the second order from shipping. You cannot stop it from being placed without a payment customization function or an app.

Permalink: https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html#faq-2

### Can Shopify Flow cancel an unverified COD order?

Yes, and that is the easy half. The Cancel order action cancels the order that triggers the workflow, and voids the authorization, with a required Reason field, an optional Staff note, a Restock items option and a Send a notification to the customer checkbox. It does not void shipping labels that were already purchased for the order, so cancel before you buy the label. The hard half is the question whose answer decides the cancellation. Flow has no native action that sends an SMS, a WhatsApp message or a phone call, and the Send internal email action is described as best used to send emails to staff. So Flow can tag the order, hold the fulfillment order and cancel it, but it cannot ask the buyer anything. Reaching the buyer means the Send Admin API request action, which can use most mutations, including those not yet available as actions in Flow, or an app.

Permalink: https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html#faq-3

### Which Shopify Flow trigger fires on a COD order?

In practice, Order created, and that is the problem. The trigger you would want, Order risk analyzed, starts a workflow when an order's fraud analysis is complete, and it is only invoked for Shopify risk assessments and not for third-party assessments. For a COD order no Shopify analysis runs, so nothing completes. Order paid is worse timed than it looks: an order is in paid status after a credit card payment has been captured, or when an order using a manual payment method is marked as paid, which for COD means after the courier has already handed over the goods and collected the cash. So the only trigger that fires early enough is the one that knows the least. Everything useful has to be assembled after it.

Permalink: https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html#faq-4

### How do you hide cash on delivery at Shopify checkout?

Through a payment customization, which needs a function or an app rather than a setting. Shopify's own description is that a payment method customization allows you to sort, reorder, hide, rename payment methods and set payment terms on a checkout, and the requirements are that your store must be subscribed to at least the Basic plan and that you install a payment customization app from the Shopify App Store. Shopify's developer tutorial for this uses COD as its worked example: the function hides a payment method with a name containing Cash on Delivery when the cart total purchase amount is above 100. Two things are worth knowing before you plan around it. The method is identified by its display name, so renaming it in your admin can quietly switch your rule off. And the function sees the cart, not the buyer's history, so it can hide COD above a value but it cannot hide COD from the person who refused two parcels last month.

Permalink: https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html#faq-5

### Where should an automation record its COD verdict on the order?

On the order's own risk assessment, not only in a tag. The Admin API describes an OrderRiskAssessment as a risk assessment for an order, carrying a riskLevel, a set of facts whose values are specific to the provider, and a provider that is null if the assessment was provided by Shopify. The matching mutation creates a risk assessment for a specific order using the provided risk level and facts. That means your COD verdict, and the facts behind it, can sit where your staff and your other tooling already look instead of in a tag nobody reads. One detail to plan for: the risk levels are HIGH, MEDIUM, LOW, NONE and PENDING, and NONE means the risk assessment will not provide a recommendation for the order, which is exactly the state every unverified COD order starts in. Write a tag too, because tags are what Flow conditions read.

Permalink: https://blog.dugong.live/how-to-verify-cod-orders-on-shopify.html#faq-6

---

## Read next

- [The high-risk flag that makes you guess](https://blog.dugong.live/how-to-handle-high-risk-orders-on-shopify.html): Shopify stamps an order high-risk and hands the call back to you with half the evidence hidden, a coin-flip between a chargeback and a false decline. The AI playbook that investigates each one instead of guessing.
- [How to stop shipping Shopify orders that say Payment pending](https://blog.dugong.live/how-to-stop-shipping-shopify-orders-with-payment-pending.html): The order looks like every other order in your queue, it gets picked, packed and shipped, and nine days later the payment status quietly turns to Expired. The AI playbook that holds every one until the money lands.
- [How to handle return to sender orders on Shopify](https://blog.dugong.live/how-to-handle-return-to-sender-orders-on-shopify.html): The carrier turned the parcel around and the order still reads Fulfilled, because Shopify has no status for it. The AI playbook that catches every return to sender.
