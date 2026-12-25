# How to stop gift card fraud on Shopify before the card is spent

> Gift card fraud runs as two orders. Shopify scores the first one and is documented not to score the second, which is the one that walks out with your stock.

- Canonical: https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html
- Author: Priya Singh (https://blog.dugong.live/priya-singh.html)
- Published: 2026-12-14
- Section: Research
- Word count: 3036
- Dispatch: Nº 160 · Research · 11 min read
- Full headline on page: How to stop *gift card fraud* on Shopify before the card is spent
- Keywords: shopify gift card fraud, gift card bought with stolen credit card, shopify gift card chargeback, deactivate shopify gift card, fraudulent gift card orders shopify, shopify gift card redeemed fraud, stop gift card fraud shopify, shopify gift card risk, gift card order no fraud analysis, shopify protect gift card
- Entities: Shopify (https://www.wikidata.org/wiki/Q7501150); Gift card (https://www.wikidata.org/wiki/Q554910); Credit card fraud (https://www.wikidata.org/wiki/Q83873); Business process automation (https://www.wikidata.org/wiki/Q5001911)
- Section anchors: The short answer (https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#h-the-short-answer); The fraud is two orders and only one of them is scored (https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#h-the-fraud-is-two-orders-and-only-one-of-them-is-scored); Shopify Protect was never going to cover this (https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#h-shopify-protect-was-never-going-to-cover-this); Everything the admin will tell you, and the one thing it will not (https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#h-everything-the-admin-will-tell-you-and-the-one-thing-it-will-not); Flow can read a gift card and cannot stop one (https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#h-flow-can-read-a-gift-card-and-cannot-stop-one); What merchants do instead, and why it is expensive (https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#h-what-merchants-do-instead-and-why-it-is-expensive); The playbook worth building this week (https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#h-the-playbook-worth-building-this-week); Where AI earns its place (https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#h-where-ai-earns-its-place); Do this before your next gift card sells (https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#h-do-this-before-your-next-gift-card-sells); Common questions (https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#faq-heading); Read next (https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#related-heading)
- Sources: Shopify Help Center | Reviewing orders with fraud analysis (https://help.shopify.com/en/manual/fulfillment/managing-orders/protecting-orders/fraud-analysis); Shopify Help Center | Managing purchased gift cards (https://help.shopify.com/en/manual/products/gift-card-products/manage-purchased-gift-cards); Shopify Help Center | Gift card products (https://help.shopify.com/en/manual/products/gift-card-products); Shopify Help Center | Protect an order with Shopify Protect (https://help.shopify.com/en/manual/payments/shop-pay/shopify-protect/protect-order-with-shopify-protect); Shopify Help Center | Preventing fraud (https://help.shopify.com/en/manual/payments/fraud-prevention/preventing-fraud); Shopify Help Center | The chargeback process (https://help.shopify.com/en/manual/payments/chargebacks/chargeback-process); Shopify Help Center | Triggers in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/triggers); Shopify Help Center | Actions in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/actions); Shopify Admin GraphQL API | GiftCard object (https://shopify.dev/docs/api/admin-graphql/latest/objects/GiftCard); Shopify Admin GraphQL API | giftCardDeactivate mutation (https://shopify.dev/docs/api/admin-graphql/latest/mutations/giftCardDeactivate); Shopify.dev | Gift Card resource, Admin REST API (https://shopify.dev/docs/api/admin-rest/latest/resources/gift-card); Shopify Community | Suspected fraudulent orders using giftcards (https://community.shopify.com/t/suspected-fraudulent-orders-using-giftcards/244872); Shopify Community | Gift Card and Paypal Fraud (https://community.shopify.com/t/gift-card-and-paypal-fraud/397003); Shopify Community | How to prevent refund fraud in gift card sales (https://community.shopify.com/t/how-to-prevent-refund-fraud-in-gift-card-sales/188796); Shopify Community | Experiences with gift card security breach on online stores (https://community.shopify.com/t/experiences-with-gift-card-security-breach-on-online-stores/200775)
- Publisher: Dugong Field Notes, https://blog.dugong.live/ (Dugong, https://dugong.live)

---

Somebody buys a gift card for ninety dollars at two in the morning. It is paid, it is digital, and Shopify emails the code straight to the address on the order. Six hours later a second order comes in, paid in full with that card, shipping to an address you have never sold to. It arrives with no warning symbol on it, because Shopify does not put one there.

Three weeks after that, the chargeback lands on the first order. You lose the ninety dollars and the fee. You have already lost the stock. Both halves were visible in your admin the whole time and nothing in your admin ever connected them.

This is the shape worth understanding, because it is not a card-testing attack and it is not an ordinary high-risk order. It is one piece of fraud split across two orders, and Shopify's risk tooling is documented to look at one of them and to skip the other.

## The short answer

The gap is written down. Shopify's fraud analysis works with online credit card orders that Shopify can verify, and its own documentation lists what is excluded from a fraud recommendation: test orders, free orders, orders paid in full with a gift card, Point of Sale orders, B2B orders, subscription renewals and certain draft orders. The redemption order is the one on that list. The order that takes your goods is the order with no score.

The second structural fact is that nothing will make you whole afterwards. Shopify Protect covers only orders made up entirely of physical items that require shipping, so a gift card order is never eligible, whatever else is in the cart. And a gift card is spendable the moment it is issued: the customer receives the full code in their notification, the admin keeps only the last four characters, and codes can't be retrieved after they're created.

So the only working control is time, and you have hours. The purchase carries a risk level you can act on. The gap between issue and first redemption is a number you can watch. Deactivating is a real and immediate action, through the admin or `giftCardDeactivate`, and it is also permanent, since a deactivated card can't be reactivated, reloaded, or refunded onto. Catch it inside that window and you lose nothing. Miss it and you are arguing with a bank about a code that has already been spent.

## The fraud is two orders and only one of them is scored

Write the sequence out and the design problem is obvious. Order one is a gift card bought with a stolen credit card. That order does get fraud analysis, which runs on online credit card orders Shopify can verify, returns a level of low, medium or high, and flags medium and high orders on the Orders page with a warning symbol. Shopify also says the analysis typically happens immediately, though in rare cases it can take a few minutes.

Order two is the redemption, and it is paid in full with the gift card. Shopify's documentation puts orders paid in full with a gift card on the list of orders excluded from a fraud recommendation, alongside test orders, free orders, Point of Sale orders, B2B orders and subscription renewals. The reasoning is defensible: there is no card to check. The consequence is that the order shipping real stock to a stranger is the one order in the pair that reaches your fulfillment queue with nothing attached to it at all.

Merchants describe exactly this. One thread opens with a single shopper making a series of gift card purchases, each for a different amount and each charged to a different credit card, then using the cards to buy products, with the orders going through and nothing flagged. Another merchant found a shipping address already flagged as a known scam, and a gift card purchase followed about six hours later by a redemption to that same address.

Six hours is the number to hold on to. It is shorter than a fulfillment cycle in most stores, which means the control cannot live in your morning order review. It has to live on the purchase, at the moment the card is issued.

## Shopify Protect was never going to cover this

The usual comfort after a fraudulent order is that chargeback protection will absorb it. It will not, and the eligibility rules say so before you read a word about gift cards. Shopify Protect applies to orders made up entirely of physical items that require shipping. An order containing any digital product is not protected, even when it also contains physical items that ship.

A gift card is the digital product. So order one, the purchase, is outside protection by construction. Order two is paid with a gift card rather than through Shop Pay, so it is outside the payment requirement as well. Both halves of this fraud sit in the gap, and the gap is not an oversight in your settings that a support ticket will fix.

The timing of the dispute is the other half of why this hurts. A chargeback on the purchase arrives long after the card has been spent, and once it arrives the clock is short: merchants usually have about seven to twenty-one days to respond, some disputes are accepted automatically when the evidence window is judged unwinnable, and the card company's review can take up to seventy-five days after evidence goes in. Some disputes have no response option at all.

What you are defending is also the weakest case a merchant can bring. The strongest evidence in a dispute is proof of delivery to the cardholder's address. A gift card was delivered to an email address, by your own store, instantly, to whoever asked for it.

## Everything the admin will tell you, and the one thing it will not

The gift card record itself is better instrumented than most merchants realize. In the Admin API a `GiftCard` carries `balance` and `initialValue`, `enabled` and `deactivatedAt`, `expiresOn`, `order` for the order that created it, `customer` for the person it was sold to, `recipientAttributes` for the person it was sent to, and `transactions`, which is the full history of what has been taken off it and when.

That last field is the detector. A legitimate gift card has a quiet life: it is bought, and then nothing happens for days or weeks because somebody is waiting for a birthday. A card issued at 02:14 and debited to zero at 08:30, in one transaction, on an order going somewhere the buyer has never shipped, is not a birthday. You do not need a model to see that difference, you need something awake at 08:30.

What the admin will not give you is the code. The customer receives the full code in their gift card notification, the admin shows only the last four characters, and the API is explicit that gift card codes cannot be retrieved after they're created, with the `code` field available only upon creation. `maskedCode` and `lastCharacters` are what you get afterwards. Whoever holds the email holds the money.

Deactivation is the lever, and it is a one-way lever. The help center is blunt that deactivating a gift card is permanent, that a deactivated card can't be reactivated, reloaded, or refunded onto, and that the fix for a mistake is to issue a new card. The REST resource says the same in developer terms: you can't delete gift cards, but you can disable them, and you can't enable gift cards that were previously disabled. This is why the detection has to be good. Every false positive is a real customer whose present you destroyed.

One more thing worth knowing before you build: refunding a purchased gift card automatically deactivates it. If you catch the fraudulent purchase and refund it, the card dies with the refund, which is the cleanest possible outcome and the reason speed is worth so much here.

## Flow can read a gift card and cannot stop one

The instinct is Shopify Flow, and Flow gets part of the way. Order created, Order paid and Order risk analyzed are all real triggers, so the purchase side is available. On the action side there is Get gift card data, Cancel order, Hold fulfillment order, Add order tags and Add customer tags.

What is missing is the whole gift card half. There is no trigger for a gift card being created, issued or redeemed. There is no action that deactivates or disables a gift card. Flow can read a card and tag an order about it, and it cannot take the money back off the card, which is the only action that actually stops the loss.

A merchant worked through this in public in February 2025 and the thread is worth reading as a specification. They were hit by fraudsters buying the store's lowest-value gift cards with stolen PayPal accounts, always naming one of three recipient email addresses, then redeeming them. They turned off automatic gift card fulfillment, set up Flow alerts for manual review, and built a Flow to auto-cancel orders tied to those three addresses.

Two walls came up. First, by the merchant's account of what support told them, the recipient data is treated as protected because those people never visited the site, so it is not usable in Flow conditions. Second, the Get gift card data workaround another member suggested does return recipient email for recently created cards, but only with automatic fulfillment switched off, because Flow errors when it tries to cancel gift cards that are already fulfilled. As one reply put it, a fulfilled gift card is "basically cash" by then.

That trade is the real cost of the native tooling. Automatic fulfillment is how you sell gift cards at 2am in December. Turning it off is how you stop this. Nobody wants to choose, and Shopify currently makes you.

If you plan to automate the deactivation yourself, budget for the paperwork too. `giftCardDeactivate` requires the `write_gift_cards` access scope, and the REST resource notes that you need to contact Shopify Support to request the `write_gift_cards` and `read_gift_cards` scopes. That is a conversation with a lead time, not a checkbox, and it is worth starting before the quarter you need it.

## What merchants do instead, and why it is expensive

Read enough of these threads and the same ending keeps appearing. One merchant stopped offering gift cards after finding the six-hour purchase-to-redemption pattern. Another canceled two high-risk transactions and removed gift cards from the store. A third, hit by six attempts in fifteen minutes using codes with balances above anything the store had ever sold, removed the gift card feature and said they no longer had confidence in it. A fourth saw eight consecutive attempts using amounts far above their limits and stopped using native gift cards.

That is four separate merchants in four separate threads choosing to delete a revenue line rather than keep watching it. Gift cards are usually sold at full margin, they bring in cash before the goods leave, and a meaningful share is never redeemed at all. Turning them off to avoid a fraud you cannot see is a rational decision and a very costly one.

The other common answer is manual review of every gift card order, which works and does not scale. It delays genuine buyers, it falls apart in the exact week when gift card volume peaks, and it asks a human to spot a pattern that only becomes visible when you line up two orders placed hours apart by two different-looking people.

## The playbook worth building this week

Seven steps. The first three catch the pair while the card still has money on it, the next two decide and act inside the window, and the last two keep you defensible and keep real customers out of it.

```
# trigger
On every gift card your store issues,
and every order that spends one

# steps
1. Hold the code,
   not the whole order
2. Watch the gap between
   issue and first redemption
3. Link the purchase
   to the redemption
4. Score the redemption
   Shopify refuses to score
5. Deactivate before
   it is spent, once
6. Keep the evidence
   the dispute will ask for
7. Tune the rule against
   real buyers weekly
```

**Hold the code, not the whole order.** Split the decision. A gift card purchase that scores medium or high, or that matches your own pattern list, should have its code held rather than emailed, while the rest of the store keeps fulfilling automatically. This is the one change that buys you the whole window, and it is cheaper than the blanket switch merchants reach for, which is turning automatic fulfillment off for everybody.

**Watch the gap between issue and first redemption.** Read each card's transactions and record the hours from creation to the first debit. Real gift cards sit. A card drained in a single transaction within a day of issue is the signal, and it is a number rather than a judgment, so it can run unattended overnight when this fraud actually happens.

**Link the purchase to the redemption.** The gift card is the only object that knows both orders: order for the one that created it, transactions for the ones that spent it. Join them and write the pair onto both orders as a tag. Shopify leaves these two rows unrelated in every view you have, and one join turns an unexplained good order into an obvious continuation of a flagged one.

**Score the redemption Shopify refuses to score.** Orders paid in full with a gift card get no fraud recommendation, so give them one of your own: the risk level of the purchase that funded them, whether the shipping address has ever bought from you, the distance between buyer and recipient, and how much of the card's value is leaving in one order. None of it needs a card network, because all of it is your own data.

**Deactivate before it is spent, once.** When the pair is clear, kill the card with giftCardDeactivate or refund the purchase, which deactivates it automatically. Do it as a single irreversible step with a human approval on it, because there is no undo, no reactivation and no reload, and a wrong call lands on a real customer's gift.

**Keep the evidence the dispute will ask for.** The chargeback arrives weeks later and you get about seven to twenty-one days to answer it. Store the issue time, the delivery of the code, the redemption chain, the addresses and your risk reasoning at the time, so the response is assembled rather than reconstructed. Expect to lose some of these anyway and file it as a cost of selling digital value.

**Tune the rule against real buyers weekly.** Review every held card each week, including the ones you released. A rule that holds grandparents buying for grandchildren is worse than the fraud it prevents, and the honest measure is the share of holds that turned out to be real, tracked over time rather than argued about once.

## Where AI earns its place

The plumbing here is ordinary. Reading a card's transactions, measuring hours, calling a mutation: that is a script, and it should be written once and left alone. What is hard is the decision, and it is hard in a specific way that explains why rules alone keep failing merchants in these threads.

The first job is the join. Fraud that is deliberately split across two orders, two payment methods and two identities is invisible to anything that looks at one order at a time, which is what a rule in Flow does and what a person scanning the Orders page does. Reading the purchase, the card, the recipient, the redemption and the shipping history as one object is the entire difference between seeing this and not seeing it.

The second is the false positive, and it is why the threshold cannot be a constant. December gift cards are bought at odd hours, for strangers, by people who have never ordered before and will spend the card the same week. Every signal that describes the fraud also describes a last-minute present. What separates them is the combination against your own history of real buyers, which is a comparison that has to be relearned as your store changes rather than written into a condition in March.

The third is what a model should hand a person. Not a score. A pair of order numbers, the hours between them, what the shipping address has bought before, and the one sentence that says why this looks like the pattern. The decision takes ten seconds when it arrives in that shape, which matters when the window is six hours and it is the middle of the night.

Two limits that should stay in the design. Deactivation is irreversible, so it waits for a person every time, however confident the detection is. And nothing in this should touch a gift card's balance to "test" it, because a card is a customer's property and the only safe automated action on a suspect card is to stop it, not to spend from it.

## Do this before your next gift card sells

Three checks, twenty minutes, no apps.

Open your gift cards in the admin and sort by the date they were issued. For each one that is already at zero, look at how long it took to get there. If you find anything emptied inside a day by somebody who is not the buyer, you have had this happen and you did not know, and the orders that spent those cards are the ones to read next.

Then take your last three months of gift card purchases and check the risk level on each. If any sit at medium or high and the card was issued anyway, that is the hold you do not currently have. The code goes out on payment unless something stops it.

Last, look up whether your store or your app has the write_gift_cards scope at all. It is requested through Shopify Support rather than toggled, so the day you need to deactivate a card programmatically is the wrong day to find out. Ask for it while nothing is on fire.

> **◆ READING** Two companion pieces if this one landed: [the gift card that never arrives](https://blog.dugong.live/how-to-automate-gift-card-delivery-and-reminders-on-shopify.html) on the delivery side of the same product, including the risk hold that quietly keeps a code from going out, and [the high-risk flag that makes you guess](https://blog.dugong.live/how-to-handle-high-risk-orders-on-shopify.html) on what to do with the one order in this pair that Shopify does score.

If you have a version of this story, the card issued at two in the morning and emptied before breakfast, the three recipient addresses you learned by heart, the month you switched gift cards off and counted what it cost, the inbox is open: `field-notes@dugong.live`. We are collecting case studies for the next issue.

---

## Common questions

### Why do fraudsters target gift cards on Shopify?

Because a gift card is instant, anonymous and non-recoverable value, and because the fraud splits into two orders that Shopify treats differently. The purchase is an online credit card order and does get fraud analysis. The redemption is paid in full with a gift card, and Shopify's documentation lists orders paid in full with a gift card among those excluded from a fraud recommendation, alongside test orders, free orders, Point of Sale orders, B2B orders and subscription renewals. The order that takes your stock is the one with no risk level on it. The code is also delivered the moment the purchase is paid, the customer receives the full code in their gift card notification, and the admin keeps only the last four characters afterwards.

Permalink: https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#faq-1

### Does Shopify Protect cover a fraudulent gift card order?

No. Shopify Protect applies to orders made up entirely of physical items that require shipping, and an order containing any digital product is not protected even if it also contains physical items that ship. A gift card is that digital product, so the purchase is ineligible by construction. The redemption order fails the other condition anyway, because coverage requires the order to be processed through Shop Pay. Both halves of this fraud sit outside protection, which is why the money has to be saved before the card is spent rather than claimed back afterwards.

Permalink: https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#faq-2

### Can I cancel or deactivate a Shopify gift card after the code has been sent?

Yes, and you should understand that it is final. You can deactivate a gift card from the admin or with the giftCardDeactivate mutation, which requires the write_gift_cards access scope, and a deactivated card cannot be used by a customer and cannot be re-enabled. The help center puts it the same way: deactivating is permanent, and a deactivated card can't be reactivated, reloaded, or refunded onto, so the remedy for a mistake is to issue a new card. The REST resource adds that you can't delete gift cards, but you can disable them, and you can't enable gift cards that were previously disabled. Refunding a purchased gift card also deactivates it automatically, which is often the cleaner move when you catch the purchase early.

Permalink: https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#faq-3

### Can Shopify Flow stop a fraudulent gift card order?

Only partly. Flow has Order created, Order paid and Order risk analyzed as triggers, and on the action side Get gift card data, Cancel order, Hold fulfillment order and the tagging actions. It has no trigger for a gift card being created, issued or redeemed, and no action that deactivates or disables a card, so it cannot take value back off a code that is already out. A merchant working this through in February 2025 found two further limits: by their account of support's answer, gift card recipient data is treated as protected and so is not usable in Flow conditions, and the Get gift card data workaround returns recipient email only when automatic gift card fulfillment is switched off, because Flow errors when it tries to cancel cards that are already fulfilled.

Permalink: https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#faq-4

### How quickly does gift card fraud move on Shopify?

Fast enough that a daily order review will not catch it. One merchant reported a gift card purchase followed about six hours later by a redemption to a shipping address already flagged as a known scam. Another reported six purchase attempts inside fifteen minutes using codes with balances above anything their store sold, and a third reported eight consecutive attempts using amounts far above their limits. The chargeback on the funding purchase then arrives weeks later, when merchants usually have about seven to twenty-one days to respond and the card company's review can take up to seventy-five days after evidence is submitted. The detection window is hours and the consequence window is months.

Permalink: https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#faq-5

### Can AI tell a fraudulent gift card order from a real one?

It is a good fit for the part that defeats rules, which is the join and the threshold. The fraud is deliberately split across two orders, two payment methods and two identities, so anything that evaluates one order at a time cannot see it, while reading the purchase, the card, its transactions, the recipient and the shipping history together makes the pattern plain. The threshold matters just as much, because in December every signal that describes the fraud also describes a genuine last-minute present bought at a strange hour for a stranger, and only a comparison against your own history of real buyers separates them. Two rules should survive into any build: deactivation is irreversible so it always waits for a person, and no automation should ever spend from a suspect card to test it.

Permalink: https://blog.dugong.live/how-to-stop-gift-card-fraud-on-shopify.html#faq-6

---

## Read next

- [How to automate gift card delivery and reminders on Shopify](https://blog.dugong.live/how-to-automate-gift-card-delivery-and-reminders-on-shopify.html): Shopify sends the gift card and then stops. The AI playbook that follows a gift card from minted to spent.
- [How to handle high-risk orders on Shopify](https://blog.dugong.live/how-to-handle-high-risk-orders-on-shopify.html): Shopify flags the order and leaves the decision to you. The AI playbook that decides, with the evidence attached.
- [How to stop card testing attacks on Shopify](https://blog.dugong.live/how-to-stop-card-testing-attacks-on-shopify.html): Bots run stolen cards through your checkout in minutes. The AI playbook that shuts the test window before your fees do.
