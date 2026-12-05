# How to enforce credit limits on Shopify B2B orders

> A stockist on net 30 can place its fifth order while four invoices sit overdue. Shopify keeps payment terms on the order and no balance on the company, so nothing in checkout asks whether they should be buying at all.

- Canonical: https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html
- Author: Priya Singh (https://blog.dugong.live/priya-singh.html)
- Published: 2026-11-22
- Section: Research
- Word count: 2326
- Dispatch: Nº 147 · Research · 8 min read
- Full headline on page: How to enforce *credit limits* on Shopify B2B orders
- Keywords: shopify b2b credit limit, shopify net 30 credit limit, shopify b2b payment terms, enforce credit limit shopify wholesale, shopify company outstanding balance, shopify b2b overdue invoices, credit hold shopify b2b, shopify wholesale net terms, shopify b2b order review
- Entities: Shopify (https://www.wikidata.org/wiki/Q7501150); B2B e-commerce (https://www.wikidata.org/wiki/Q22906601); Invoice (https://www.wikidata.org/wiki/Q190581); Business process automation (https://www.wikidata.org/wiki/Q5001911)
- Section anchors: The short answer (https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html#h-the-short-answer); Terms answer when, not how much (https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html#h-terms-answer-when-not-how-much); There is no field for what a company owes you (https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html#h-there-is-no-field-for-what-a-company-owes-you); Six years of the same question, answered by app vendors (https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html#h-six-years-of-the-same-question-answered-by-app-vendors); The two native levers, and where each one stops (https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html#h-the-two-native-levers-and-where-each-one-stops); What it costs while the limit is in somebody's head (https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html#h-what-it-costs-while-the-limit-is-in-somebodys-head); What the automation actually has to do (https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html#h-what-the-automation-actually-has-to-do); Do this before you close the laptop (https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html#h-do-this-before-you-close-the-laptop); Common questions (https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html#faq-heading); Read next (https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html#related-heading)
- Sources: Shopify Help Center | Setting up payment terms in B2B (https://help.shopify.com/en/manual/b2b/checkout-and-orders/payment-terms); Shopify Help Center | Creating and managing B2B customers using companies (https://help.shopify.com/en/manual/b2b/companies-and-customers/creating-companies); Shopify Help Center | Shopify B2B (https://help.shopify.com/en/manual/b2b); Shopify Dev | CompanyLocation object, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/objects/CompanyLocation); Shopify.dev | PaymentTerms object, Admin GraphQL API (https://shopify.dev/docs/api/admin-graphql/latest/objects/PaymentTerms); Shopify Admin GraphQL API | fulfillmentOrderHold (https://shopify.dev/docs/api/admin-graphql/latest/mutations/fulfillmentOrderHold); Shopify Help Center | Triggers in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/triggers); Shopify Help Center | Actions in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/actions); Shopify Help Center | Get order data, Shopify Flow reference (https://help.shopify.com/en/manual/shopify-flow/reference/actions/get-order-data); Shopify Community | Credit limit for B2B store (https://community.shopify.com/t/credit-limit-for-b2b-store/334807); Shopify Community | How to effectively manage customer store credit limits (https://community.shopify.com/t/how-to-effectively-manage-customer-store-credit-limits/29048); Shopify Community | Setting up NET30 payment options for wholesale customers (https://community.shopify.com/t/setting-up-net30-payment-options-for-wholesale-customers/397619)
- Publisher: Dugong Field Notes, https://blog.dugong.live/ (Dugong, https://dugong.live)

---

A stockist on net 30 placed an order this morning. It is their fifth since September. Four of the first four are still unpaid.

The order went through. Shopify showed them their wholesale prices, gave them net 30, and sent you a notification that reads exactly like the one from a buyer who has never missed an invoice.

Nothing stopped it, because there is nothing in Shopify to stop it with. Payment terms say when one order is due. They say nothing about how much a company is allowed to owe you at once.

## The short answer

Shopify B2B ships terms and no limit. The help center is clear about what terms are: [payment terms define how long a company has to pay for an order](https://help.shopify.com/en/manual/b2b/checkout-and-orders/payment-terms), and the available terms are net 7, net 15, net 30, net 45, net 60 and net 90. Every one of those is a deadline on a single invoice.

There is no limit field either. Walk the B2B data model and a company location carries catalogs, payment terms, addresses, tax settings, contacts, an orders count and total spent. No credit limit, no outstanding balance, no exposure figure. Payment terms sit on the order with a due flag and an overdue flag, one order at a time. Nothing adds them up by company.

So the limit lives in somebody's head and the check happens when that person happens to look. The fix is to compute the balance yourself the moment an order arrives, compare it with a limit you stored against the company, and hold the fulfillment rather than let the goods leave.

## Terms answer when, not how much

These are two separate decisions and Shopify only ships one of them.

A term is a clock. Net 30 starts from the day the order is placed and runs out thirty days later, at which point Shopify shows the order as Overdue in customer accounts. You set terms per company location, and separately on individual draft orders. That is enough to run a wholesale book, and most merchants stop there because it feels finished.

A limit is a ceiling. It answers a different question: given what this company already owes me, should I accept this order at all? That needs a total, and a total needs every open invoice across every location of that company added together. Shopify never computes it.

You can see the gap most clearly in what happens when the clock runs out. The help center says it plainly: payments aren't automatically captured when the payment terms expire. If the buyer saved a card you can charge it by hand. If they did not, net 30 expiring is an event with no consequence attached, and the same buyer can place another order the following week at the same prices on the same terms.

## There is no field for what a company owes you

Worth checking yourself, because this is the sentence every thread on the subject stops at.

Open the [CompanyLocation object](https://shopify.dev/docs/api/admin-graphql/latest/objects/CompanyLocation) in the Admin API and read the fields. Billing address, buyer experience configuration, catalogs, company, currency, draft orders, events, locale, metafields, name, note, orders, orders count, phone, role assignments, shipping address, staff member assignments, store credit accounts, tax settings, total spent. Orders count is the total number of orders placed for the location. Total spent is cumulative. Neither one is a balance, and nothing on the object is a limit.

Store credit accounts is the field people reach for, and it points the wrong way. Store credit is money the customer has already given you, a prepaid balance that counts down. A credit limit is money you are lending them, a ceiling that something counts up toward. Shopify's only credit object is the opposite of trade credit.

The [payment terms object](https://shopify.dev/docs/api/admin-graphql/latest/objects/PaymentTerms) tells the same story one level down. It carries a due flag, described as whether payment terms have a payment schedule that's due, and an overdue flag, whether the payment terms have overdue payment schedules. Both are booleans about one order. Shopify knows, order by order, that four invoices are late. It has no structure in which four late invoices become one fact about a company.

## Six years of the same question, answered by app vendors

The public record here is unusually flat, which is itself the finding.

In [December 2020 a merchant asked](https://community.shopify.com/t/how-to-effectively-manage-customer-store-credit-limits/29048) how to manage credit limits for wholesale accounts. The request was specific and reasonable: set the limit each customer can over-spend, because, as he put it, we don't want them to have to prepay for $5000-$10,000 worth of store credit. He finished by asking for any workarounds or app suggestions. The only two replies arrived in January and May of 2026, more than five years later, and both are app vendors describing their own products. In between, another merchant posted "Also wondering on this issue!" and nobody answered him either.

A [second thread, opened in June 2024](https://community.shopify.com/t/credit-limit-for-b2b-store/334807), is a developer trying to build the check himself against the GraphQL API. His closing question, "Any idea how to resolve this error?", has never been answered. The one merchant reply in it is the line that sums the subject up: "It shocks me that Shopify doesn't have this as a built in feature", followed by, realistically, "Even using an app would be fine if not a crazy monthly charge."

A [third, from February 2025](https://community.shopify.com/t/setting-up-net30-payment-options-for-wholesale-customers/397619), is a merchant who cannot find net terms at all, because his buyers would have to use a credit card and pay for each order which they are not willing to do. That thread fills with vendor pitches and two merchants who eventually give the correct native answer. Nobody mentions a limit, because there is not one to mention.

One correction if you are reading older advice: B2B is no longer Plus only. Shopify's help center now states that [Shopify B2B is available on the Basic, Grow, Advanced, and Shopify Plus plans](https://help.shopify.com/en/manual/b2b), and that it isn't available on the Starter or Retail plans. Companies, catalogs and net terms are within reach of stores that were emailing PDFs a year ago, which widens this problem rather than narrowing it. Every store that puts its stockists on net 30 starts extending trade credit, and none of them gets a ceiling with it.

## The two native levers, and where each one stops

Shopify does give you two things that look like the answer. Both are worth knowing and neither closes it.

**Order review.** A company location can be set to [submit all orders as drafts for review](https://help.shopify.com/en/manual/b2b/companies-and-customers/creating-companies) instead of automatically submit orders. That is a real gate, and for two or three accounts you are nervous about it is the right setting today. It is also per location and all or nothing. Every order from that company queues, including the ones you would have approved in four seconds, and somebody has to clear the queue every morning. Switch it on across your whole book and you have replaced a credit policy with a person.

**Shopify Flow.** Flow gets closer than most people expect. It can get company location data, it can get order data, and the [sum action](https://help.shopify.com/en/manual/shopify-flow/reference/actions) adds together the total of items in a list and provides the sum value, such as the total price of several different orders. It can hold a fulfillment order, which changes the status of the order that triggers the workflow to On hold. A rough version of this is an afternoon's work.

Then you hit three walls. [Get order data](https://help.shopify.com/en/manual/shopify-flow/reference/actions/get-order-data) returns a list of anywhere from 0 and 100 resources, and you can return up to 100 at a time, so a company with more open orders than that quietly sums the wrong number. No trigger carries the context: Flow's [B2B triggers](https://help.shopify.com/en/manual/shopify-flow/reference/triggers) are company created, company location created, company contact created and company contact assigned permission, all account events, not one of them an order. And there is nowhere native to keep the limit, so it lives in a metafield you invent and maintain by hand.

Whatever you build, do not reach for cancel order. It cancels the order that triggers the workflow, and voids the authorization, which on net terms is an authorization nobody ever took. You lose the order, you lose the conversation, and you collect nothing.

## What it costs while the limit is in somebody's head

This rarely arrives as one dramatic bad debt. It arrives as drift.

An account that pays on day 45 of net 30 is fine right up until it is carrying four orders at once, and then it is carrying a season of your stock. Nobody ever decided to extend that much, because every order looked small on its own. The admin encourages exactly that reading: the orders list can be filtered to a view that displays all orders that are either overdue or due today, which is a per-order list, and a per-order list is how a merchant concludes that each one is manageable.

The second cost is the phone call you make too late. Stopping a buyer at order five is a credit conversation and it is awkward for ten minutes. Stopping them at order nine, after eight have shipped, is a collections conversation, and the stock is already on their shelves.

## What the automation actually has to do

As a Dugong playbook, in plain prose:

```
# trigger
Order placed by a company on
payment terms

# steps
1. Build the balance Shopify
   does not keep
2. Store the limit against the
   company
3. Check the limit when the
   order arrives
4. Hold the fulfillment, never
   cancel
5. Tell the buyer and the rep
   one number
6. Release the hold the hour
   payment lands
7. Move the limit on evidence,
   not mood
```

Step one is the arithmetic nobody has. Every order for every location of the company that has payment terms and is not paid, plus any unpaid draft order invoices you have sent, added into one figure. Decide once whether shipped-but-unpaid and placed-but-unshipped both count, write the answer down, and apply it the same way every night. A balance everyone argues about is a balance nobody acts on.

Step two is where the policy lives. One limit per company, in a metafield on the company or its location, with the date it was set and who agreed it. Per company rather than per location, because a chain that owes you across four stores owes you once. If you have never set one, start every account at the value of its largest single order and move from there.

Step three is the check, and the timing matters more than the formula. Balance plus this order against the limit, evaluated when the order arrives rather than when somebody opens a report. The formula itself is one line. The discipline is that it runs on all of them, including the good accounts, so nobody is checking by memory.

Step four is the part most builds get wrong. Hold the fulfillment, with a reason of awaiting payment, which is a hold reason Shopify already has and which the [fulfillment hold mutation](https://shopify.dev/docs/api/admin-graphql/latest/mutations/fulfillmentOrderHold) exists to apply. Do not cancel. The order is good business you want, once the balance clears, and a cancelled order on a credit question turns a cashflow problem into a lost customer.

Step five is what keeps the relationship. The buyer gets one message naming the number, what is outstanding, what the limit is, and which invoice to pay to release the order. Your rep gets the same number before the buyer calls them. Half the damage in credit control is a buyer hearing two different figures from two people in the same week.

Step six is the half everyone forgets to build. The hold has to come off automatically the hour the payment lands, not the next morning when somebody checks. A hold that outlives the problem teaches your best accounts that ordering from you is slow, and that is a more expensive lesson than the bad debt you were avoiding.

Step seven is the review. Move a limit on evidence you can point at, days to pay over the last six months, order size trending, whether they have ever needed a second reminder. Raise it for accounts that have earned it, because a limit that only ever goes down is a policy your sales team will route around within a quarter.

## Do this before you close the laptop

Three things, about twenty minutes, nothing to install.

Open Orders, filter to unpaid, and group what you see by company rather than by date. Write down the total next to the three largest names. That number is your current exposure and it is the first time most merchants have seen it on one line.

Next, take your largest trade account and ask yourself what you would have said if they had asked for that much credit in a single order. If the answer is no, you have already lent it, one reasonable-looking order at a time, and that is the mechanism this whole piece is about.

Last, pick the two accounts you are least sure about and set their company location to submit orders as drafts for review. It is blunt, it is free, and it works tonight. Then build the number, because the blunt version does not scale past about three accounts.

> **◆ READING** Two companion pieces if this one landed: [the invoice nobody is chasing](https://blog.dugong.live/how-to-chase-overdue-shopify-b2b-invoices.html), on collecting what is already out there, and [the wholesale application that sits all weekend](https://blog.dugong.live/how-to-automatically-approve-wholesale-customers-on-shopify.html), on the other end of the same account, where the credit decision should have been made.

If you run a wholesale book with a version of this story, the stockist who owed you four invoices and kept ordering, the limit that lived in one person's head until they left, the hold nobody released, the inbox is open: `field-notes@dugong.live`. We are collecting case studies for the next issue.

---

## Common questions

### Does Shopify B2B have a credit limit?

No. Shopify B2B has payment terms, which are deadlines, and no credit limit, which is a ceiling. The terms on offer are net 7, net 15, net 30, net 45, net 60 and net 90, plus due on fulfillment and a fixed date on draft orders, and Shopify's help center describes them as how long a company has to pay for an order. Every one of those is about a single order. Walk the Admin API and the absence is just as clear: a company location carries catalogs, payment terms, addresses, tax settings, contacts, an orders count and total spent, and nothing resembling a limit, a balance or an exposure figure. Payment terms themselves carry a due flag and an overdue flag, both of them per order. So Shopify can tell you that four of a company's invoices are late and has no object in which those four facts become one fact about the company. If you want a ceiling, you compute the balance and store the limit yourself.

Permalink: https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html#faq-1

### How do I stop a Shopify B2B customer from ordering when they owe money?

Natively there is one lever, and it is blunt. A company location can be set to submit all orders as drafts for review rather than automatically submit orders, which queues everything that location sends you until somebody approves it. For two or three accounts you are worried about, that is the right setting and you should use it today. It does not scale, because it is per location and all or nothing: the orders you would have approved instantly queue alongside the ones you want to stop, and the queue becomes somebody's morning. The version that scales checks a number instead of a person's memory. Add up what the company already owes, compare it with a limit you have agreed with them, and act only on the orders that cross it. That way the buyer who pays on time never notices the policy exists.

Permalink: https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html#faq-2

### Can Shopify Flow enforce a credit limit?

Partly, and it is worth knowing exactly where it stops. Flow can get company location data, get order data, and sum a list, an action described as adding together the total of items in a list to provide the sum value, such as the total price of several different orders. It can also hold a fulfillment order, which puts the triggering order on hold. So a rough credit check is buildable. Three things cap it. Get order data returns a list of anywhere from 0 and 100 resources, so a company with more open orders than that quietly sums the wrong figure. None of Flow's B2B triggers is an order event: they are company created, company location created, company contact created and company contact assigned permission. And there is nowhere native to keep the limit, so it lives in a metafield you invent and maintain by hand. Also avoid the cancel order action here, because it voids the authorization, and on net terms there is no authorization to void.

Permalink: https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html#faq-3

### What happens when Shopify B2B payment terms expire?

Less than most merchants expect. The order starts displaying as Overdue in customer accounts, and the customer can still make payments after the terms expire. What does not happen is collection: Shopify's help center states that payments aren't automatically captured when the payment terms expire. If the buyer saved a credit card you can charge it manually in the admin. If they did not, the deadline passing is an event with no consequence attached to it. Nothing emails them, nothing flags the account, and nothing prevents the same buyer placing another order the following week at the same prices on the same terms. The admin does offer a saved filter view that displays all orders that are either overdue or due today, which is useful and is still a per-order list. Reading a per-order list is how four manageable invoices turn into one unmanageable balance.

Permalink: https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html#faq-4

### Is Shopify B2B available on plans other than Shopify Plus?

Yes, and a lot of advice online still says otherwise. Shopify's help center now states that Shopify B2B is available on the Basic, Grow, Advanced, and Shopify Plus plans, and that it isn't available on the Starter or Retail plans. So companies, company locations, wholesale catalogs and net payment terms are within reach of stores that were quoting PDFs and taking cards a year ago. That is good news and it widens this problem rather than narrowing it: every store that switches its stockists onto net 30 starts extending trade credit, and none of them gets a ceiling with it. If you have just turned B2B on, the credit policy is the piece the setup flow never asks you about, and the right moment to decide it is before the second order rather than after the eighth.

Permalink: https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html#faq-5

### What is the difference between Shopify store credit and a B2B credit limit?

They point in opposite directions, which is why reaching for store credit here goes wrong. Store credit is money the customer has already handed you or that you have issued them, sitting on the account waiting to be spent. A credit limit is money you are lending the customer, a ceiling on how much they may owe you at once before you stop shipping. Shopify models the first one. A company location carries store credit accounts, and store credit behaves like a prepaid balance that counts down. There is no field anywhere that counts up toward a limit. One merchant put the distinction better than any documentation does when asking for exactly this feature in 2020: they wanted to set the limit each customer can over-spend, and did not want stockists prepaying five to ten thousand dollars of store credit to get there. Six years later that thread has two replies, both from app vendors.

Permalink: https://blog.dugong.live/how-to-enforce-credit-limits-on-shopify-b2b-orders.html#faq-6

---

## Read next

- [The invoice nobody is chasing](https://blog.dugong.live/how-to-chase-overdue-shopify-b2b-invoices.html): Shopify reminds you per order and keeps no company balance, so one late account gets four emails and no total. The AI playbook that chases by company.
- [The wholesale application that sits all weekend](https://blog.dugong.live/how-to-automatically-approve-wholesale-customers-on-shopify.html): Shopify makes wholesale approval a manual chore: the B2B login has no signup, and Forms builds a queue nobody vets. The AI playbook that answers in minutes.
- [The sale your trade accounts took twice](https://blog.dugong.live/how-to-stop-shopify-b2b-prices-dropping-when-you-run-a-sale.html): You ran 25 percent off for the weekend and your trade accounts took it too, on top of their wholesale discount. The AI playbook that holds the B2B price floor.
