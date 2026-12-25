# How to refund to store credit on Shopify instead of cash

> Shopify put a store credit option in the refund screen and left the decision to whoever clicks it. No rule for credit against cash, no default expiry, and 111 Flow actions that cannot issue a cent of it.

- Canonical: https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html
- Author: Priya Singh (https://blog.dugong.live/priya-singh.html)
- Published: 2026-11-25
- Section: Research
- Word count: 2621
- Dispatch: Nº 150 · Research · 9 min read
- Full headline on page: How to *refund to store credit* on Shopify instead of cash
- Keywords: refund to store credit shopify, store credit instead of refund shopify, shopify store credit automation, shopify store credit expiry date, issue store credit shopify flow, storecreditaccountcredit mutation, refundcreate store credit, shopify returns store credit, credit instead of cash refund, reduce refund cash shopify
- Entities: Shopify (https://www.wikidata.org/wiki/Q7501150); Product return (https://www.wikidata.org/wiki/Q166778); Customer lifetime value (https://www.wikidata.org/wiki/Q1146253); Business process automation (https://www.wikidata.org/wiki/Q5001911)
- Section anchors: The short answer (https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html#h-the-short-answer); Shopify gives you the button, not the rule (https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html#h-shopify-gives-you-the-button-not-the-rule); Store credit is not a gift card (https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html#h-store-credit-is-not-a-gift-card); Flow watches the decision and cannot make it (https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html#h-flow-watches-the-decision-and-cannot-make-it); No default expiry, and nothing to apply one (https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html#h-no-default-expiry-and-nothing-to-apply-one); Asked since 2022, answered by apps (https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html#h-asked-since-2022-answered-by-apps); What the automation actually has to do (https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html#h-what-the-automation-actually-has-to-do); Do this before you close the laptop (https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html#h-do-this-before-you-close-the-laptop); Common questions (https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html#faq-heading); Read next (https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html#related-heading)
- Sources: Shopify Help Center | Store credit (https://help.shopify.com/en/manual/customers/store-credit); Shopify Help Center | Refund, cancel, or archive orders (https://help.shopify.com/en/manual/fulfillment/managing-orders/refunding-orders); Shopify Changelog | Issue refunds to store credit when processing a return or exchange (https://changelog.shopify.com/posts/refund-to-store-credit-when-processing-a-return); Shopify Help Center | Triggers in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/triggers); Shopify Help Center | Actions in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/actions); Shopify Help Center | Send Admin API request (Shopify Flow) (https://help.shopify.com/en/manual/shopify-flow/reference/actions/send-admin-api-request); Shopify.dev | refundCreate mutation, Admin GraphQL API (https://shopify.dev/docs/api/admin-graphql/latest/mutations/refundCreate); Shopify.dev | RefundMethodInput input object, Admin GraphQL API (https://shopify.dev/docs/api/admin-graphql/latest/input-objects/RefundMethodInput); Shopify.dev | StoreCreditRefundInput input object, Admin GraphQL API (https://shopify.dev/docs/api/admin-graphql/latest/input-objects/StoreCreditRefundInput); Shopify.dev | storeCreditAccountCredit mutation, Admin GraphQL API (https://shopify.dev/docs/api/admin-graphql/latest/mutations/storeCreditAccountCredit); Shopify.dev | StoreCreditAccount object, Admin GraphQL API (https://shopify.dev/docs/api/admin-graphql/latest/objects/StoreCreditAccount); Shopify Community | Why can't you provide store credit instead of a full refund to customers? (https://community.shopify.com/t/why-cant-you-provide-store-credit-instead-of-a-full-refund-to-customers/156117); Shopify Community | Store credit and the Shopify Payments 50 cent minimum at checkout (https://community.shopify.com/t/store-credit-shopify-payments-0-50-minimum-creates-checkout-friction-for-small-remaining-balances/417668)
- Publisher: Dugong Field Notes, https://blog.dugong.live/ (Dugong, https://dugong.live)

---

A customer wants to send back a dress that did not fit. You open the order, click refund, and the money goes back to the card it came from.

Nothing went wrong there. You just paid out cash on a sale you had already earned, to a customer who still wanted to buy from you.

Shopify has a store credit option sitting in that same refund screen. Most stores never touch it, and the ones that do use it when somebody happens to remember.

## The short answer

Shopify can refund to store credit. When you refund an order, you can refund to the original payment method, store credit, or both, and if you issue a refund to store credit, then you can optionally set an expiration date for the store credit. On a return it has been there since July 2025.

What Shopify does not give you is the decision. No setting that says offer credit for a change of mind and cash when we got it wrong. No default expiry. No Flow action that issues a cent of it, out of 111 actions.

So the automation worth building is small and lives in one place, between the return arriving and the refund going out. Sort by reason, offer credit with a small uplift where credit is fair, issue it on the refund itself with an expiry, and then watch whether the credit gets spent.

## Shopify gives you the button, not the rule

Worth being precise about what exists, because plenty of advice on this still says it does not.

On the [refund screen](https://help.shopify.com/en/manual/fulfillment/managing-orders/refunding-orders) there is a refund method drop-down in the Summary section. When you refund an order, you can refund to the original payment method, store credit, or both. Both amount fields stay editable, so a 100 refund can leave as 40 in cash and 60 in credit if that is what you agreed on the phone.

Shopify's [changelog](https://changelog.shopify.com/posts/refund-to-store-credit-when-processing-a-return) dates the return version of this to 18 July 2025. Store credit can now be issued as a refund when you are processing a return, selected in the Refund now section. The reason it gives is the commercial one, and it is honest about it: issuing store credit refunds for a return or exchange helps ensure that you keep cash flowing back into your business and improves customer retention.

Two permissions gate it. To refund orders to store credit, you must be the store owner or have the Refund to store credit order permission. Changing your mind later needs its own grant, and it is not really a reversal: you can over-refund to the original payment method afterwards, but that doesn't reverse the store credit refund that was already issued, so somebody has to debit the balance by hand to keep the two from double counting.

None of that is a policy. Whoever opens the refund screen picks from a drop-down, and on a busy Monday the first option wins.

## Store credit is not a gift card

Before you build a policy on it, know the edges, because a few of them will write your rules for you. They are all on Shopify's [store credit](https://help.shopify.com/en/manual/customers/store-credit) page.

Where it spends. Store credit is available as a payment method only on your online store, Point of Sale (POS), and Shop, and it isn't accepted on other sales channels. It also can't be used as a payment method on draft orders or edited orders, so if you take phone or wholesale orders as drafts, your workaround is to send the invoice and let the customer apply the credit at checkout themselves.

How it spends. Customers can't select a partial amount of their store credit to pay for an order. The whole balance applies or none of it does, and that one rule causes more support tickets than everything else on this page put together.

Who can spend it. The balance is redeemable at checkout only when the customer is signed in through customer accounts or using Shop Pay, and store credit isn't available for legacy customer accounts. If you are still on the old accounts, every credit you issue is unspendable, which is a bad thing to discover after a busy returns week.

What it costs. For stores created on or after 12 May 2025, orders that include store credit as a payment method are charged third-party transaction fees. Not free, then. Still a long way cheaper than the cash.

Two more to write on the wall. Customers can use store credit towards the initial purchase of a subscription but not towards recurring bills, and you can only issue store credit amounting to less than 15,000 USD on a single customer account.

## Flow watches the decision and cannot make it

This is the part that surprises people who assume returns are a solved automation problem on Shopify.

The [triggers](https://help.shopify.com/en/manual/shopify-flow/reference/triggers) are all there. Refund created. Return requested. Return approved. Return declined, processed, closed, canceled, reopened. Order canceled. Nine documented moments where a credit against cash decision is being made, and Flow can watch every one of them.

Then read the [actions](https://help.shopify.com/en/manual/shopify-flow/reference/actions). There are 111, running from Add catalog to company location to Wait. Not one issues store credit. Not one debits it. There is no refund action at all, which is the same hole that leaves price adjustments with no native answer either.

The way out is [Send Admin API request](https://help.shopify.com/en/manual/shopify-flow/reference/actions/send-admin-api-request), which can use most mutations in the GraphQL Admin API to make changes to your store, including mutations not yet available as actions in Flow. It will not run queries, deprecated mutations, asynchronous mutations or mutations that return a Job type, so you get one mutation per step and no reading the answer back.

Two mutations do the work, and which one you pick matters. [refundCreate](https://shopify.dev/docs/api/admin-graphql/latest/mutations/refundCreate) creates a refund for an order, and store credit rides in on refundMethods, a list of instructions to process the financial outcome of the refund. Each entry is a [RefundMethodInput](https://shopify.dev/docs/api/admin-graphql/latest/input-objects/RefundMethodInput) holding a [storeCreditRefund](https://shopify.dev/docs/api/admin-graphql/latest/input-objects/StoreCreditRefundInput), which takes the amount to be issued as store credit and an optional expiration date for the store credit being issued. Shopify's own example passes a refund line item, an empty transactions list and one store credit entry, and the transaction comes back carrying the gateway shopify_store_credit.

The other is [storeCreditAccountCredit](https://shopify.dev/docs/api/admin-graphql/latest/mutations/storeCreditAccountCredit), which adds funds to a [StoreCreditAccount](https://shopify.dev/docs/api/admin-graphql/latest/objects/StoreCreditAccount) by creating a StoreCreditAccountCreditTransaction. It takes a credit amount, an optional expiresAt, and a notify flag that defaults to false. Hand that default to an automation and you will issue credit in silence for a month before anyone notices.

Use the first when the credit is a refund, because it ties to the order. Use the second for goodwill and bonuses, which are not refunds of anything. One is accounting and the other is marketing, and keeping them apart is what makes your numbers readable in January.

## No default expiry, and nothing to apply one

Shopify states this outright, and it is the clearest description of the gap anywhere in the documentation. Unlike gift cards, store credit doesn't have a store-wide default expiry setting, and there's no built-in automation that applies a standard expiry to all store credit.

The issuing side says the same thing from the other direction. You choose an expiry date or no expiry date each time you issue store credit or refund to store credit. Every time. Per refund, by hand, which is precisely how a store ends up with half its credit expiring in a year and half of it never.

The mechanics, once you do set one. Store credit expires at the end of the day in your store's timezone, regardless of where your customer is located, and when a customer holds several credits the one expiring first is used first. Shopify also tells you to check your local laws before setting expiry dates, which is sound and genuinely varies by market.

The reporting side is better than you would expect and almost nobody uses it. You can build customer segments on store credit balance, upcoming expiration dates and last credit date, and there are two reports: Store credit transactions, and Outstanding store credit balance under Finances. That is enough to send a reminder before expiry, and enough to know your redemption rate without a spreadsheet.

## Asked since 2022, answered by apps

The public record here is thin in a specific way, and worth reading before you trust anybody's how-to on it.

In September 2022 a merchant asked the obvious thing: [why can't you provide store credit instead of a full refund to customers?](https://community.shopify.com/t/why-cant-you-provide-store-credit-instead-of-a-full-refund-to-customers/156117) Other platforms, they wrote, allow stores to provide customers with a store credit or gift card when cancelling orders, and all they could find in Shopify was the option to cancel and refund to the original payment method.

That thread has two replies in four years and no Shopify staff answer. The first, the same evening, offered the gift card route and named its flaw in the same breath: technically, this would not be a refund since you are selling the gift card to the customer. The second landed in September 2026, from an app developer, who agreed the gift card workaround isn't a real refund-to-credit conversion, it's a separate gift card sale, and then sold their app.

Both are right about the gift card, and it is the reason the native refund method matters. Book a gift card instead of a refund and you have recorded revenue you did not earn, a refund that never happened, and a tax position that does not match the transaction.

The second thread is the operational one. In June 2025 a merchant ran into the full-balance rule head on: 25 in credit against a 25.30 order leaves 30 cents to charge, and Shopify Payments will not process a charge under 50 cents. Since store credit must be used in full, [customers with small remaining balances can't complete their purchase](https://community.shopify.com/t/store-credit-shopify-payments-0-50-minimum-creates-checkout-friction-for-small-remaining-balances/417668). They asked for partial credit, or the option to waive the few cents, or failing both a warning at checkout.

Three replies over the following eleven months, none from Shopify. The floor comes from the payment processor, not Shopify. Apps cannot set a redemption limit on the wallet. Issue credit in round amounts instead. And one merchant made the observation that decides whether any of this matters commercially: customers read it as the checkout being broken, not as a balance limitation.

## What the automation actually has to do

Seven steps, and only two of them are about issuing credit.

```
# trigger
On every refund request,
before you pay cash

# steps
1. Sort refunds by reason
   first
2. Offer credit with a bonus
3. Issue it on the refund
   itself
4. Set an expiry every time
5. Round it to something
   spendable
6. Tell them twice what
   they hold
7. Measure redemption, not
   refunds
```

**Sort refunds by reason first.** If the fault is yours, damaged, wrong item, late past the promise, the money goes back to the card and nobody is offered anything. Credit against your own mistake reads as a penalty and costs you the customer you were trying to keep. Credit belongs to the discretionary pile: changed their mind, wrong size, did not suit, ordered two to try one. That split is a decision you make once, and an automation applying it is the only way it survives three people and a weekend.

**Offer credit with a bonus.** A cash refund is worth face value. Credit is worth face value only if it gets spent, so bridge the gap with an uplift and say the number out loud: 50 back on the card, or 57 to spend here. The uplift is cheap next to the cash, because you keep the margin on the second order. Keep the cash option visible while you do it. A credit-only policy is how you buy a chargeback and a one star review in the same afternoon.

**Issue it on the refund itself.** Use the refund method, through the admin or through refundMethods on refundCreate, rather than issuing credit separately afterwards or selling a gift card. The credit stays attached to the order, the refund record says what happened, and your refund rate stays true. The gift card workaround books a sale you did not make, and you will find it again at year end.

**Set an expiry every time.** There is no store-wide default, so your automation is the only place a consistent window can live. Pick one, twelve months is the common choice, check the law where your customers are, and apply it on every issue. Then use the upcoming expiration segment to remind people before it lapses. An expiry nobody is told about is just a refund you quietly took back, and it will read that way in the review.

**Round it to something spendable.** The balance applies in full or not at all, so a 25.30 order against a 25.00 balance strands the customer on a 30 cent charge their processor will refuse. Round credit up to a clean figure, every time, in the automation rather than in somebody's head. The few cents cost less than the support ticket, and far less than a customer who thinks your checkout is broken.

**Tell them twice what they hold.** The notify flag on the API defaults to false, so credit issued by automation is silent unless you say otherwise. Send it on issue, then once more before expiry. The balance does show at checkout and in account details, but only to a signed-in customer, which is the other reason to check whether you are still on legacy accounts before you start.

**Measure redemption, not refunds.** One number tells you whether any of this worked: what share of issued credit gets spent, and how long it takes. Read it off the store credit transactions report with the outstanding balance beside it. Low redemption means the uplift is too small or the window too short. A cash refund rate that has not moved at all means the offer is not being made, whatever the policy says.

## Do this before you close the laptop

Three things, about half an hour, nothing to install.

Pull your last hundred refunds and split them into our fault and changed their mind. The second pile is your addressable cash. Most stores are surprised by how big it is, and it is the only number you need to decide whether automating this is worth a day.

Then check two settings. Confirm store credit is switched on under Settings and Customer accounts, and confirm you are not on legacy customer accounts, because credit issued against those cannot be spent at all. While you are there, give the Refund to store credit permission to whoever actually processes your returns, or the drop-down will never appear for them.

Last, write the policy as one sentence and put it where returns get handled. Our fault means cash, a change of mind means credit plus 15 percent, expiring in twelve months. Run it by hand for a fortnight. By the end you will know what share of customers take the credit, which is the number everything else in this playbook is built on.

> **◆ READING** Three companion pieces if this one landed: [the sale that starts the day after they buy](https://blog.dugong.live/how-to-handle-price-adjustment-requests-on-shopify.html), on the other refund you still compute by hand, [serial returners](https://blog.dugong.live/how-to-spot-serial-returners-on-shopify.html), on the customer you should think twice about refunding at all, and [the refund that never arrives](https://blog.dugong.live/how-to-catch-shopify-refunds-that-never-reach-the-customer.html), on the money you have already sent and nobody can find.

If you have a version of this story, the month your refunds outran your margin, the credit policy three people read three ways, the balances that nobody ever spent, the inbox is open: `field-notes@dugong.live`. We are collecting case studies for the next issue.

---

## Common questions

### Can you refund a Shopify order to store credit instead of cash?

Yes, and it is native now. Shopify's refunding orders page is explicit: when you refund an order, you can refund to the original payment method, store credit, or both. The choice sits in a refund method drop-down in the Summary section of the refund screen, both amount fields stay editable so you can split a refund between cash and credit, and if you issue a refund to store credit, then you can optionally set an expiration date for the store credit. Store credit is available as a refund method for an entire order, a partial order, a returned item and a canceled order. Shopify's changelog dates the return version of this to 18 July 2025, with the reason stated plainly: issuing store credit refunds for a return or exchange helps ensure that you keep cash flowing back into your business and improves customer retention. One thing to check before you rely on it: to refund orders to store credit, you must be the store owner or have the Refund to store credit order permission, so the drop-down will not appear for staff who do not have it.

Permalink: https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html#faq-1

### Can Shopify Flow issue store credit automatically?

Not with a Flow action. Flow documents 111 actions, and not one of them issues store credit, debits it, or performs a refund of any kind. The triggers are all there, which is what makes the gap strange: Refund created, Return requested, Return approved, Return declined, Return processed, Return closed, Return canceled, Return reopened and Order canceled are all documented triggers, so Flow can watch every moment where a credit against cash decision is being made and then do nothing about it. The native escape hatch is the Send Admin API request action, which can use most mutations in the GraphQL Admin API to make changes to your store, including mutations not yet available as actions in Flow. Its own limitations page rules out GraphQL queries, deprecated mutations, asynchronous mutations and mutations that return a Job type, so you get one mutation per step and no reading the result back. In practice that means refundCreate with a store credit refund method, or storeCreditAccountCredit for a goodwill balance that is not a refund of anything.

Permalink: https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html#faq-2

### Can you set a default expiry date on all Shopify store credit?

No, and Shopify says so directly. Unlike gift cards, store credit doesn't have a store-wide default expiry setting, and there's no built-in automation that applies a standard expiry to all store credit. The wording on the issuing side is just as clear: you choose an expiry date or no expiry date each time you issue store credit or refund to store credit. Every issue, by hand, one at a time, which is exactly how a policy ends up applied to some refunds and not others. If you want a consistent window, the automation that issues the credit is the only place it can live, and both API paths accept it: StoreCreditRefundInput takes an optional expiration date for the store credit being issued, and StoreCreditAccountCreditInput takes an expiresAt. Two mechanics to know once you set one. Store credit expires at the end of the day in your store's timezone, regardless of where your customer is located, and when a customer holds several credits the one expiring first is used first. Shopify also advises checking your local laws before setting expiry dates, which genuinely varies by market.

Permalink: https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html#faq-3

### Where can customers actually spend Shopify store credit?

Narrower than most merchants assume. Store credit is available as a payment method only on your online store, Point of Sale (POS), and Shop, and it isn't accepted on other sales channels. It also can't be used as a payment method on draft orders or edited orders, so if you take phone or wholesale orders as drafts, the workaround is to send the draft order invoice and let the customer apply the credit at checkout themselves. The balance is redeemable at checkout only when the customer is signed in through customer accounts or using Shop Pay, and store credit isn't available for legacy customer accounts, which means a store still on the old accounts can issue credit nobody can spend. Two more limits worth knowing before you write a policy: customers can use store credit towards the initial purchase of a subscription but not towards recurring bills, and customers can't select a partial amount of their store credit to pay for an order, so the whole balance applies or none of it does.

Permalink: https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html#faq-4

### Is issuing a gift card the same as refunding to store credit?

No, and the difference shows up in your books. The gift card route was the standard workaround for years: go to Products, then Gift cards, and issue a gift card to a particular customer. The merchant who suggested it in the Shopify Community in 2022 named the problem in the same reply: technically, this would not be a refund since you are selling the gift card to the customer. A developer revisiting that thread in September 2026 put it the same way, that the gift card workaround isn't a real refund-to-credit conversion, it's a separate gift card sale. Both are right. Book a gift card instead of a refund and you have recorded revenue you did not earn, a refund that never happened, and a tax position that does not match the transaction. A refund to store credit is recorded as a refund, carries the gateway shopify_store_credit on the transaction, and stays attached to the order it came from. If you are automating this, use refundCreate with a store credit refund method so the credit and the refund are one event.

Permalink: https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html#faq-5

### Does store credit cost anything in transaction fees?

Some stores, yes. For stores created on or after 12 May 2025, orders that include store credit as a payment method are charged third-party transaction fees. That is a real cost and worth modelling, though it is small next to the cash you keep by not refunding to the card. There is a harder cost that nobody budgets for, and it comes from the full-balance rule. A merchant documented it in June 2025: a customer with 25 in credit against a 25.30 order is left with 30 cents to pay, and Shopify Payments will not process a charge under 50 cents, so the order cannot be completed. Since store credit must be used in full, customers with small remaining balances can't complete their purchase. Three replies over the following eleven months, none from Shopify, confirmed the floor comes from the payment processor and that apps cannot set a redemption limit on the wallet. The practical fix is the one merchants landed on themselves: issue credit in round amounts, and round up rather than down.

Permalink: https://blog.dugong.live/how-to-refund-to-store-credit-on-shopify-instead-of-cash.html#faq-6

---

## Read next

- [The sale that starts the day after they buy](https://blog.dugong.live/how-to-handle-price-adjustment-requests-on-shopify.html): Shopify has no price adjustment feature, no Flow trigger for a price change and no refund action. The AI playbook that computes the difference and settles it.
- [How to automate returns and exchanges on Shopify](https://blog.dugong.live/how-to-automate-returns-and-exchanges-on-shopify.html): Shopify makes you approve every return by hand and won't run a true exchange, so refunds leak revenue you already earned. The AI playbook that automates it.
- [How to spot serial returners on Shopify before you refund them again](https://blog.dugong.live/how-to-spot-serial-returners-on-shopify.html): Shopify has no per customer return rate and its own returns metric counts size swaps. The AI playbook that scores the customer, not the order.
