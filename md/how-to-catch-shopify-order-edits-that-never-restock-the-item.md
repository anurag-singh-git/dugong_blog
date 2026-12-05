# How to catch Shopify order edits that never restock the item

> You pulled one item off her order, refunded the difference and moved on. That unit went back on the shelf. The app that edited the next order took one off and left it nowhere, and both edits look the same.

- Canonical: https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html
- Author: Priya Singh (https://blog.dugong.live/priya-singh.html)
- Published: 2026-12-04
- Section: Research
- Word count: 3155
- Dispatch: Nº 154 · Research · 12 min read
- Full headline on page: How to catch Shopify order edits that never *restock* the item
- Keywords: shopify order edit restock, shopify remove item from order inventory, ordereditsetquantity restock, shopify order edit not restocking, shopify edit order inventory not updated, restock units checkbox shopify, orders edited webhook inventory, shopify order edit committed inventory, reconcile shopify order edits with stock
- Entities: Shopify (https://www.wikidata.org/wiki/Q7501150); Inventory management (https://www.wikidata.org/wiki/Q3761396); E-commerce (https://www.wikidata.org/wiki/Q484847); Business process automation (https://www.wikidata.org/wiki/Q5001911)
- Section anchors: The short answer (https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#h-the-short-answer); Two doors into the same edit, two opposite defaults (https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#h-two-doors-into-the-same-edit-two-opposite-defaults); The field Shopify honestly calls an intention (https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#h-the-field-shopify-honestly-calls-an-intention); The split location failure Shopify reproduced in February (https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#h-the-split-location-failure-shopify-reproduced-in-february); The same checkbox, pointing the other way (https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#h-the-same-checkbox-pointing-the-other-way); What else an edit moves while you are not looking (https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#h-what-else-an-edit-moves-while-you-are-not-looking); Shopify will tell you, but Flow will not listen (https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#h-shopify-will-tell-you-but-flow-will-not-listen); The playbook worth building this week (https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#h-the-playbook-worth-building-this-week); Where AI earns its place (https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#h-where-ai-earns-its-place); Do this before you close the laptop (https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#h-do-this-before-you-close-the-laptop); Common questions (https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#faq-heading); Read next (https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#related-heading)
- Sources: Shopify Help Center | Editing products in an order (https://help.shopify.com/en/manual/fulfillment/managing-orders/editing-orders/products); Shopify Help Center | Considerations for editing orders (https://help.shopify.com/en/manual/fulfillment/managing-orders/editing-orders/considerations); Shopify Help Center | Triggers in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/triggers); Shopify Dev | Edit existing orders with the Admin API (https://shopify.dev/docs/apps/build/orders-fulfillment/order-management-apps/edit-orders); Shopify Dev | orderEditSetQuantity mutation, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/mutations/orderEditSetQuantity); Shopify Dev | orderEditCommit mutation, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/mutations/orderEditCommit); Shopify Dev | OrderStagedChangeDecrementItem object, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/objects/OrderStagedChangeDecrementItem); Shopify Dev | RefundLineItemRestockType enum, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/enums/RefundLineItemRestockType); Shopify Dev | WebhookSubscriptionTopic enum, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/enums/WebhookSubscriptionTopic); Shopify Developer Community | Restock not working for split fulfillment orders when removing line items (https://community.shopify.dev/t/bug-restock-not-working-for-split-fulfillment-orders-when-removing-line-items-committed-inventory-gets-permanently-stuck/29698); Shopify Developer Community | Inventory count not updated after order fulfillment, cancellation and restocked (https://community.shopify.dev/t/inventory-count-not-updated-after-order-fulfillment-cancellation-and-restocked/13524); Shopify Community | orderEditSetQuantity does not restock when reducing the quantity (https://community.shopify.com/t/ordereditsetquantity-does-not-restock-when-reducing-the-quantity/112418); Shopify Community | Feature request, let merchants choose the default setting for Restock items when issuing refunds (https://community.shopify.com/t/feature-request-let-merchants-choose-the-default-setting-for-restock-items-when-issuing-refunds/681925)
- Publisher: Dugong Field Notes, https://blog.dugong.live/ (Dugong, https://dugong.live)

---

A customer orders three mugs. An hour later she emails: make it two, the third one was a mistake.

You open the order, hover over the line, click the small x, and Shopify tells you that you now owe her money. You refund it. The whole thing takes forty seconds and you never think about it again.

That mug went back on your shelf, because the admin restocks removed items unless you stop it. The next edit on that order, two hours later, came from an app, and that one took a unit off the shelf and put it nowhere. Both edits read the same way in the order's history. Nothing on the order tells you which of them moved your stock.

## The short answer

Removing a line item from a Shopify order has two opposite inventory outcomes, and which one you get depends on the door the edit came in through.

In the admin, products you remove are automatically restocked to their original location, and you have to deselect Restock units to prevent it. Through the order editing API, the restock argument is optional and defaults to false, so the identical removal leaves the unit nowhere.

Shopify records only the intention. The field on the staged change is described in the documentation as the intention to restock the removed items, and nothing anywhere confirms the shelf agreed. The working answer is to catch the edited event, read the intention off the staged change, and check that the inventory level actually moved.

## Two doors into the same edit, two opposite defaults

Start with what the admin does, because this is the half most merchants have seen. Shopify's page on editing products in an order is explicit: products that you remove are automatically restocked to their original location, and if you do not want to restock the product you remove, you deselect Restock units. Reducing a quantity rather than removing the line behaves the same way.

That is a sensible default. Most of the time somebody is taking an item off an order that has not shipped, the unit is still in the building, and it should go back on sale.

Now the other door. Shopify's guide for building order edits into an app describes the same removal in code: you effectively remove a line item by setting its quantity to zero, and the optional restock input determines whether the line item should be restocked when the updated quantity is less than the original quantity. Then comes the sentence worth printing out. By default, the restock value is set to false.

Same order. Same action. Opposite result. And nothing in the order's history flags which path was taken, because from the order's point of view both are a decrement.

This matters more than it sounds, because the second door is busier than most merchants think. Subscription tools, 3PL middleware, exchange and returns apps, B2B portals, the script somebody on your team wrote to fix a bad import: anything that touches orders programmatically is editing them through that API, with that default. One integration that has never passed the flag is a slow leak that no stock take explains, because the units were never stolen or miscounted. They were removed from an order and never offered back.

## The field Shopify honestly calls an intention

If you want to audit this, there is exactly one place to look, and the wording of it tells you most of the story.

Every removal inside an edit leaves an `OrderStagedChangeDecrementItem` on the order. It has four fields: `createdAt`, `delta`, described as the number of items removed, `lineItem`, described as the original line item, and `restock`, described as the intention to restock the removed items. Reading it needs the read_order_edits access scope.

Read that fourth field name twice. It is not called restocked. It is the intention to restock, which is a precise and honest way to describe a boolean that was set at the moment the edit was staged. It records what the edit asked for. There is no companion field that records what the shelf did about it.

Compare that with refunds, which Shopify models far more carefully. A refund line item carries a restock type with four values: NO_RESTOCK, CANCEL, which the documentation says to use when restocking unfulfilled line items, RETURN, for restocking line items that were fulfilled, and a deprecated LEGACY_RESTOCK that is no longer accepted on new refunds. That is a real vocabulary. It distinguishes a unit that never left the building from one that came back through the door, which is a distinction your accountant and your warehouse both care about.

Order edits get one boolean named after a hope. The surface that most stores use the most has the least to say about what happened.

## The split location failure Shopify reproduced in February

On 17 February 2026 a developer posted a bug report that deserves to be better known than it is. The problem, in their words, happens with orders that are split across multiple warehouses.

The setup is as plain as it gets: two locations, Toronto holding one unit and Vancouver holding two, default routing rules, nothing customized. A customer buys one unit, which ships from Toronto. The quantity is then raised to three through a remove and re-add sequence, which splits the order one from Toronto and two from Vancouver. Then the quantity is dropped back to two, with restock on.

Toronto restocks. Vancouver does not. The two units stay committed, the location shows reduced availability, and the edit commits with no errors and no userErrors at all. The reporter's description of it is the line that matters: the restock failure is completely silent.

Three details make this bigger than one bug. It reproduces through the admin interface as well as the mutation, so this is not an API misuse story. It appears only when the split was created by a sequence of edits, not when a split order arrives that way from checkout, which is why nobody catches it in testing. And the only workaround the reporter found was adjusting inventory by hand at the location level, which they describe, correctly, as unsustainable.

Shopify's own staff asked for the routing rules and the mutation sequence on 23 February 2026, reproduced it on a test store on 24 February 2026, and on 10 March 2026 said an issue had been opened to investigate, with no timeline offered. The thread has no fix in it.

Take the general lesson rather than the specific one. A restock flag set to true is a request. Even when the platform intends to honor it, there are shapes of order where it quietly does not. Any process that treats the flag as the outcome is wrong on exactly the orders that are hardest to count, the multi-location ones.

## The same checkbox, pointing the other way

The mirror image of this problem is a box that is ticked when it should not be, and it lives on the refund screen rather than the edit screen.

On 14 September 2026 a merchant filed a feature request asking Shopify to let them choose the default, because Restock items is automatically selected when issuing a refund. The consequence they describe is the one every ops lead recognizes: staff restock items that were never physically returned, and for a product sitting at zero stock that makes it look available online and produces an order the business cannot fulfill.

The replies are a good snapshot of how merchants cope. One suggests a browser script to untick the box. One suggests an exception report that watches for stock rising on a refund with nothing returned. One proposes a safe refund action that asks whether the item is coming back before it touches inventory. No Shopify staff reply, no announced change.

So the two failures are a pair, and they are the same failure. In one direction a unit leaves your count and never comes back, and you reorder something you already own. In the other direction a unit joins your count that nobody ever returned, and you sell something you do not have. Both are the result of a checkbox state that nobody recorded and nobody checked afterwards.

## What else an edit moves while you are not looking

Inventory is the one that costs money quietly, but it is not the only thing an edit leaves half finished, and the rest is worth knowing before you build anything.

Discounts do not follow. Shopify warns that when certain aspects of an order are edited, the discounts on an order do not automatically update. On a discounted order, removing a line can leave the remaining items carrying a discount that was calculated for a basket that no longer exists.

The refund is not done either. The help page is direct about it: the refund is not complete when you edit an order and send your customer a notification, and you need to refund your customer after you update the order. An edit that owes money and a refund that was issued are two separate events, which is exactly how a customer ends up waiting a week for money your admin already showed as owed.

Fulfillment can get caught in the middle. Removed items are no longer fulfillable, and Shopify notes that if your fulfillment services do not work with order edits, then editing an item can cause missed or incomplete orders. If your 3PL has already picked the line you just removed, the edit and the pick list disagree and only a person finds out.

And a long list of orders cannot be edited at all: you cannot remove fulfilled items or adjust their quantity, an order containing fulfilled line items cannot be edited, imported orders cannot be edited except by the app that created them, orders paid with Shop Pay Installments cannot be edited and have to be refunded and replaced, local delivery orders cannot be edited, orders pending payment may refuse item and discount changes, bundles cannot be added by an edit, and archived orders and orders placed before 1 January 2019 are out of scope. Apps also see only the last 60 days of orders without the read_all_orders scope.

Read that list as a map of where your team will improvise. Every one of those refusals is a case where somebody cancels and rebuilds the order instead, and a rebuild has its own inventory consequences that nobody wrote down.

## Shopify will tell you, but Flow will not listen

Here is the gap that decides how you build this. Shopify does publish the event. The webhook topic ORDERS_EDITED is described as occurring whenever an order is edited, so any app you own can know the moment an edit commits.

Shopify Flow, which is the automation tool most merchants actually have, cannot hear it. The trigger reference runs to 84 triggers. The order ones are order canceled, order created, order deleted, order fulfilled, order paid, order risk analyzed and order transaction created. The inventory ones are inventory item created, inventory item deleted, inventory transfer completed and inventory transfer ready to ship, plus the variant triggers for back in stock, out of stock and inventory quantity changed. Not one of them fires when an order is edited.

The closest available signal is product variant inventory quantity changed, and the mismatch is instructive. It fires when a number moves, which is the opposite of what this job needs. The failure you are hunting is a number that did not move when something asked it to. No trigger fires on an absence.

Inventory events have their own history of being hard to watch. In a developer thread from April 2025, a merchant reported that their inventory level webhook never fired for fulfillments or cancellations with restock, though it fired reliably when they adjusted stock by hand in the admin. Shopify staff explained part of it, that inventory is typically deducted when payment is taken rather than when fulfillment is confirmed, and suggested the fulfillment webhook as an alternative. The thread ends with the merchant asking which combinations of paid, unpaid, fulfilled and cancelled actually restock, and nobody answering.

That is the honest state of the ground. The event you need exists, the tool in the admin cannot use it, and the inventory side has edges that Shopify's own support threads do not fully map. Which is an argument for verifying rather than trusting.

## The playbook worth building this week

Seven steps. The first three are a reconciliation, the next two are the fix, and the last two are what keeps it honest.

```
# trigger
On order edited
with a line removed

# steps
1. Catch every edit when
   it commits
2. Read the restock
   intention
3. Watch the shelf for
   the matching move
4. Split the misses from
   the phantoms
5. Correct the count at
   the right location
6. Ask whether the unit
   is coming back
7. Count the units your
   edits lost
```

**Catch every edit when it commits.** Subscribe to the edited order event rather than polling orders, because an edit does not change anything you could filter an order list on. If you cannot run a webhook, a scheduled sweep of recently updated orders for staged changes gets you most of the way, and the staged change carries its own timestamp so nothing is lost by arriving late.

**Read the restock intention.** For every decrement on the order, record the delta, the line item, the location it was committed at, and the restock boolean. This is your record of what was asked for, and it is the only one that exists. Store it yourself, because you are about to compare it with something.

**Watch the shelf for the matching move.** For each decrement with restock set to true, look for an inventory movement of the right size, for the right item, at the right location, within a short window of the staged change. Found means the intention was honored. Missing means it was not, and that is the whole finding.

**Split the misses from the phantoms.** Two queues, not one. Misses are restock requested and no movement, or restock never requested at all, which means stock you own and cannot sell. Phantoms are a movement with no returned unit behind it, which is stock you have put on sale and do not have. They need different people and different urgency: phantoms cause an oversell this week, misses cause a purchase order next month.

**Correct the count at the right location.** Location is where this goes wrong in practice, and the split warehouse bug is the proof. A correction applied to your default location when the unit was committed in Vancouver fixes your total and breaks both counts. Adjust where the decrement happened, and write the reason into the adjustment so the next person reading the ledger does not have to guess.

**Ask whether the unit is coming back.** This is the decision no rule can make for you, and it is also the only step that needs a human in the loop by design. If the customer was refunded for an item they are keeping, restocking it is a lie your storefront will tell a stranger. Put the question in front of whoever edited the order, once, at the moment they edit it, rather than auditing it a month later.

**Count the units your edits lost.** Weekly: edits seen, decrements with restock true, movements matched, misses and phantoms open, units and cost of goods behind each. That last number is what turns this from a tidying exercise into a line item, and in a store with any edit volume it is usually larger than the people arguing about it expect.

## Where AI earns its place

The reconciliation above is plumbing, and anyone can build it. The reason it is still not built in most stores is that the two ends of it are judgment, and judgment is what nobody had time for.

The first end is the question in step six. Whether a unit is physically coming back is not in any field. It is in the customer's email, in the staff note somebody typed when they committed the edit, in whether a return was created, in the phrase wrong size versus the phrase just cancel the second one. A model reads those together and proposes an answer, which is a different thing from a rule that restocks everything or nothing.

The second end is pattern. A count tells you that nine units went missing last month. It does not tell you that eight of them came from one staff member who deselects Restock units out of habit, or from one integration that has never passed the flag since the day it was installed. That observation is worth more than the nine units, because it is the one that stops the tenth.

The limits are worth stating plainly. No automation makes Shopify's split location restock work, because that is a platform bug with an open issue and only Shopify closes it. None restocks a fulfilled line item through an edit, because Shopify does not allow that edit at all. None edits an order type Shopify refuses to edit. And nothing should adjust an inventory count without recording why it did, because an unexplained correction in the ledger is the exact problem you set out to fix.

## Do this before you close the laptop

Three checks, about fifteen minutes, nothing to install.

Open your five most recently edited orders and look at what was removed. For each one, open the product's inventory history and see whether a unit came back at the right location at the right time. Five out of five is a clean sample. Anything less tells you the rate.

Then ask which of your apps edit orders. Returns, exchanges, subscriptions, your ERP connector, anything with a support macro that says we removed that line for you. For each one, ask the vendor a single question in writing: do you pass restock as true on order edits. The answers will surprise somebody on your team.

Last, go and watch somebody issue a refund. Watch whether they look at the Restock items box or click straight past it, and ask them what they think it does. That one minute of observation is usually the whole root cause analysis.

> **◆ READING** Two companion pieces if this one landed: [the order change that races your warehouse](https://blog.dugong.live/how-to-edit-a-shopify-order-after-its-been-placed.html), on getting the edit done before the label prints, and [the stock Shopify will not let you sell](https://blog.dugong.live/how-to-fix-shopify-committed-inventory-that-never-clears.html), on the committed units that never come free.

If you have a version of this story, the stock take that came up nine units short, the oversell on a product you had refunded weeks earlier, the app you discovered was never restocking anything, the inbox is open: `field-notes@dugong.live`. We are collecting case studies for the next issue.

---

## Common questions

### Does Shopify restock an item when you remove it from an order?

In the admin, yes, by default. Shopify's own page on editing products in an order says products that you remove are automatically restocked to their original location, and that if you do not want to restock the product you remove, you deselect Restock units. So a removal done by a person on the Orders screen puts the unit back unless somebody actively stops it. Through the order editing API the default runs the other way. The restock argument on orderEditSetQuantity is optional, it is described as whether or not to restock the line item when the updated quantity is less than the original quantity, and Shopify's own guide for building order edits states that by default the restock value is set to false. Same action, same order, opposite outcome, decided entirely by which door the edit came in through. Reducing a quantity behaves like a removal: the restock option works the same way whether you take the line out or take the number down.

Permalink: https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#faq-1

### Why did my Shopify order edit not restock the inventory?

There are four common reasons and they are worth separating before you start adjusting counts by hand. One, the edit came from an app, a script or an integration that did not pass restock as true, which is the documented default. Two, somebody deselected Restock units in the admin, which is one click and leaves no mark in the order that a later reader would notice. Three, the line item was already fulfilled, and fulfilled items cannot be removed or have their quantity adjusted in an edit at all, so what looks like a failed restock is actually a refused edit. Four, the order was split across locations. A merchant reported in February 2026 that on orders split across multiple warehouses, removing a line item with restock checked restocks the first location and silently leaves the second one committed. The edit commits with no errors and no userErrors, the reporter describes the restock failure as completely silent, and Shopify staff reproduced it on a test store that same week.

Permalink: https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#faq-2

### Does orderEditSetQuantity restock by default?

No. The argument exists, it is optional, and Shopify's order editing guide says plainly that by default the restock value is set to false. That single sentence is the reason so many stores carry a slow inventory leak they cannot explain: every edit an app makes without the flag takes a unit off the shelf and leaves it nowhere. There is a second trap underneath it. A community thread from April 2022 has a developer who did pass restock in their variables and still got no restock, and the answer three replies later was that the variable had been declared but never actually passed into the call. The mutation reports success either way, because setting a quantity succeeded and restocking was never requested. If you run order edits through code, the only safe assumption is that a restock did not happen until you have seen the inventory level move.

Permalink: https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#faq-3

### Can Shopify Flow run a workflow when an order is edited?

No, and the gap is specific rather than general. Shopify does publish the event: the webhook topic ORDERS_EDITED is described as occurring whenever an order is edited, so any app you own can be told the moment an edit commits. Flow's own trigger reference, which runs to 84 triggers, has nothing equivalent. The order triggers are order canceled, order created, order deleted, order fulfilled, order paid, order risk analyzed and order transaction created. The inventory triggers are inventory item created, inventory item deleted, inventory transfer completed and inventory transfer ready to ship, plus the variant ones for back in stock, out of stock and inventory quantity changed. The closest thing to what this job needs is product variant inventory quantity changed, and it tells you that a number moved without telling you which edit moved it or whether the move that should have happened did not. So the event is available to code and not to the tool most merchants have.

Permalink: https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#faq-4

### How do I find Shopify order edits that lost stock?

Query the staged changes and compare them against the inventory ledger, because Shopify will not do the comparison for you. An order's edit history exposes an OrderStagedChangeDecrementItem for every removal, and it carries four fields: createdAt, delta described as the number of items removed, lineItem described as the original line item, and restock, described in the documentation as the intention to restock the removed items. Reading that object needs the read_order_edits access scope. Notice what the fourth field is and is not. It records what the edit asked for. It does not record what the shelf did. So the check is two sided: pull every decrement with restock true, then look for an inventory movement at that location, for that item, within a short window of createdAt. Every decrement whose matching movement is missing is a unit you have paid for and cannot sell. Doing the same thing in reverse, decrements with restock false and a movement anyway, finds a different class of problem.

Permalink: https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#faq-5

### Can AI reconcile Shopify order edits with inventory?

The reconciliation itself is ordinary engineering, and worth saying so: subscribe to the edited event, read the staged change, check the inventory level, raise the ones that do not match. What has never been worth a person's week is the judgment on either side of that. Deciding whether a removed unit is physically coming back means reading the email thread, the staff note somebody typed into the edit, and the shape of the refund, and that is a reading problem rather than a rules problem. Deciding whether a restocked unit was ever returned is the same question pointing the other way, and it is the one that puts items you do not have back on sale. A model does both, and it also spots the pattern a count never shows: one person on your team who deselects Restock units every single time, or one integration that has never passed the flag since it was installed. What it cannot do is make Shopify's split location restock work, restock a fulfilled line item through an edit, or edit an order Shopify will not let anyone edit. And it should never adjust a count without leaving a record of why, because an unexplained correction is the problem you started with.

Permalink: https://blog.dugong.live/how-to-catch-shopify-order-edits-that-never-restock-the-item.html#faq-6

---

## Read next

- [The order change that races your warehouse](https://blog.dugong.live/how-to-edit-a-shopify-order-after-its-been-placed.html): A customer emails to change their Shopify order, and the edit locks the moment you fulfill. The AI playbook that resolves it before the label prints.
- [The stock Shopify will not let you sell](https://blog.dugong.live/how-to-fix-shopify-committed-inventory-that-never-clears.html): Committed is read-only and Shopify will not tell you which orders hold it. The AI playbook that finds the stuck orders and gets your shelf selling again.
- [The stock count that changes overnight](https://blog.dugong.live/how-to-stop-your-shopify-inventory-changing-by-itself.html): Shopify stock counts that rise, reset to zero, or refill sold-out items on their own. The AI playbook that puts a name and a timestamp on every unit that moves.
