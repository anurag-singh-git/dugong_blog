# How to catch the Shopify orders stuck in progress that never ship

> Your warehouse accepted the fulfillment request, Shopify wrote In progress, and the order stopped. Nothing in the admin is counting the days, and the button that would fix it is gone.

- Canonical: https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html
- Author: Priya Singh (https://blog.dugong.live/priya-singh.html)
- Published: 2026-11-20
- Section: Research
- Word count: 2774
- Dispatch: Nº 145 · Research · 10 min read
- Full headline on page: How to catch the Shopify orders *stuck in progress* that never ship
- Keywords: shopify order stuck in progress, shopify fulfillment status in progress, shopify order in progress not shipped, shopify cannot mark as fulfilled, shopify mark as fulfilled button missing, shopify fulfillment service never shipped, shopify revert to unfulfilled, shopify fulfillmentOrder requestStatus accepted
- Entities: Shopify (https://www.wikidata.org/wiki/Q7501150); Order fulfillment (https://www.wikidata.org/wiki/Q1473552); Third-party logistics (https://www.wikidata.org/wiki/Q1500317); Order processing (https://www.wikidata.org/wiki/Q7100700)
- Section anchors: The short answer (https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#h-the-short-answer); In progress means somebody else has it (https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#h-in-progress-means-somebody-else-has-it); What the admin takes away when the request is accepted (https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#h-what-the-admin-takes-away-when-the-request-is-accepted); Nothing in Shopify is counting the days (https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#h-nothing-in-shopify-is-counting-the-days); The threads say the same thing three years apart (https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#h-the-threads-say-the-same-thing-three-years-apart); And you cannot filter it out of your queue (https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#h-and-you-cannot-filter-it-out-of-your-queue); The order level status can disagree with the admin (https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#h-the-order-level-status-can-disagree-with-the-admin); What it costs while it sits there (https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#h-what-it-costs-while-it-sits-there); What the automation actually has to do (https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#h-what-the-automation-actually-has-to-do); Do this before you close the laptop (https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#h-do-this-before-you-close-the-laptop); Common questions (https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#faq-heading); Read next (https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#related-heading)
- Sources: Shopify Help Center | Fulfilling orders with a fulfillment service (https://help.shopify.com/en/manual/fulfillment/fulfilling-orders/app-fulfillment); Shopify Help Center | Fulfilling orders individually (https://help.shopify.com/en/manual/fulfillment/fulfilling-orders/single-fulfillment); Shopify Dev | FulfillmentOrderStatus enum, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/enums/FulfillmentOrderStatus); Shopify Dev | FulfillmentOrderRequestStatus enum, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/enums/FulfillmentOrderRequestStatus); Shopify Dev | fulfillmentOrders query, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/queries/fulfillmentOrders); Shopify Community | Order status is not updating to fulfilled (https://community.shopify.com/t/order-status-is-not-updating-to-fulfilled/256029); Shopify Community | Why is my order fulfillment status stuck in progress? (https://community.shopify.com/t/why-is-my-order-fulfillment-status-stuck-in-progress/281991); Shopify Community | Why are my orders still in progress with no updates? (https://community.shopify.com/t/why-are-my-orders-still-in-progress-with-no-updates/313060); Shopify Community | Make In progress available in Orders fulfillment-status filters (https://community.shopify.com/t/make-in-progress-available-in-orders-fulfillment-status-filters/690435); Shopify Developer Community | displayFulfillmentStatus does not match the order status (https://community.shopify.dev/t/displayfullfillmentstatus-in-api-doesnt-match-actual-status-of-the-order/27055)
- Publisher: Dugong Field Notes, https://blog.dugong.live/ (Dugong, https://dugong.live)

---

The order came in on Monday. You clicked Request fulfillment, your warehouse accepted it inside the hour, and Shopify changed the status to In progress.

It is Friday. The status still says In progress. No tracking, no shipment, no message from anyone, and a customer who paid five days ago.

There is no Mark as fulfilled button on that order any more. There is no counter telling you it has been five days. Shopify is reporting, accurately, that something is being processed.

## The short answer

In progress is not a stage of work. It is a statement about who is holding the order, and it stays true for as long as they hold it. Shopify sets it when you send the request and leaves it there, so the badge reads the same on day one and on day ninety.

Accepting the request also takes your tools away. You cannot mark the order fulfilled, cannot mark it in progress yourself, cannot edit it or refund items, and the cancel action you can reach does not stop a fulfillment that is already in progress. Getting the order back means asking the service and waiting for it to agree.

And nothing is counting the days. Shopify stores no acceptance time, sets no deadline and raises no alert, so the only way to know an order has been still for a week is to have written down what the queue looked like every day before. That is the whole job: read every open fulfillment order daily, keep your own clock, compare.

## In progress means somebody else has it

The mechanism is documented and easy to misread as a progress bar. Shopify's page on [fulfilling orders with a fulfillment service](https://help.shopify.com/en/manual/fulfillment/fulfilling-orders/app-fulfillment) says that when you request a fulfillment the status changes to In progress and you need to wait for a response from your fulfillment service. The service then either accepts or declines, and the outcome is noted in the order timeline.

A decline has a clean ending: the order status returns to Unfulfilled, and the service can leave a note explaining why. An acceptance has no ending at all. The status moves to In progress and stays there until a shipment appears, which may be tomorrow, or may be never, and the two look identical from where you are sitting.

So one badge covers two completely different situations. Nobody at the warehouse has answered your request yet, which is normal for an hour and a problem after a day. Or somebody answered yes and then did nothing, which is a problem immediately. The admin does tell them apart: for an order that is In progress, the detailed status says whether the fulfillment is Requested or Accepted. That is the single most useful field in this whole story, and it sits one click inside each order, on a page you have to open to read.

## What the admin takes away when the request is accepted

Both help pages say this plainly, and together they explain why the obvious fix never works. The Mark as fulfilled button is not available on orders assigned to fulfillment service locations. And if an order is assigned to a third-party fulfillment service you [cannot manually mark it as fulfilled or in progress](https://help.shopify.com/en/manual/fulfillment/fulfilling-orders/single-fulfillment), because the service controls the status and marks the order in progress automatically when it accepts your request.

Two more restrictions arrive with the request. Once it is sent you can no longer edit the order or refund items. And cancelling a fulfillment in your Shopify admin does not stop a fulfillment that is in progress, which means the cancel action you can reach is not the one you want.

What is left is a social process rather than a setting. Before the service accepts, the admin offers Cancel request and the order goes back to Unfulfilled. After it accepts, you use Request cancellation and wait for somebody else to agree; if they reject it, the fulfillment carries on. There is a Revert to unfulfilled action for the case where the service cancelled but could not update Shopify, and the help page is blunt about what it does not do: reverting an order to unfulfilled does not stop your fulfillment service from fulfilling the order. Use it without confirming the cancellation first and the likely result is a shipment you get billed for and a customer who receives the goods twice.

## Nothing in Shopify is counting the days

This is the part that turns an annoyance into a leak. Go looking for the field that says how long an order has been accepted and unshipped, and it is not there.

The [FulfillmentOrderStatus](https://shopify.dev/docs/api/admin-graphql/latest/enums/FulfillmentOrderStatus) enum gives `IN_PROGRESS` one line: the fulfillment order is being processed. The [request status](https://shopify.dev/docs/api/admin-graphql/latest/enums/FulfillmentOrderRequestStatus) is where the real detail lives, with `SUBMITTED` for a request the merchant has sent, `ACCEPTED` for one the service took, `REJECTED` for one it refused, and `CLOSED`, which means the fulfillment service closed the fulfillment order without completing it. Those are states, not timestamps.

The fulfillment order itself carries `createdAt`, the date and time it was created, `updatedAt`, the date and time it was last updated, and `fulfillBy`, the latest date and time by which all items need to be fulfilled. There is no accepted at. Nothing promises that `updatedAt` moves on every state change, and even if it did, it moves for a dozen other reasons too.

The [fulfillmentOrders](https://shopify.dev/docs/api/admin-graphql/latest/queries/fulfillmentOrders) query can filter on `status`, `updated_at`, `assigned_location_id` and id, and excludes closed fulfillment orders unless you ask for them. So Shopify can answer which of your orders are in progress. It cannot answer which of them have been in progress since Tuesday. That answer only exists if somebody wrote Tuesday down.

The closest thing to a clock on your side is `merchantRequests`, the list of requests sent by the merchant or an order management app to the fulfillment service for that fulfillment order. Useful, and still your record of what you asked for rather than a record of what they did with it.

## The threads say the same thing three years apart

October 2023. A merchant posts that they updated orders as fulfilled and [the status is still showing in progress](https://community.shopify.com/t/order-status-is-not-updating-to-fulfilled/256029). The orders were paid and delivered. The diagnosis, from another community member, is exactly right: the fulfillment order is with a third-party service, so rather than fulfilling the item the admin is requesting fulfillment, which puts it in progress. The fix offered is to cancel, move the fulfillment order to a location the merchant manages, then mark it fulfilled.

January 2024. An order has been [paid and fulfilled in full but the fulfillment status still says in progress](https://community.shopify.com/t/why-is-my-order-fulfillment-status-stuck-in-progress/281991). The third-party fulfiller shows the item as fulfilled. The merchant tried cancelling the request, tried marking the item fulfilled, and re-synced with the supplier multiple times with no resolution. Same answer, same location workaround.

April 2024. A merchant writes that [the orders keep saying Still In Progress](https://community.shopify.com/t/why-are-my-orders-still-in-progress-with-no-updates/313060), that they are paid in full, that fulfillment was requested, and that they have no information for customers. They ask whether this is their own mistake or the dropshipping supplier's, which is the question the admin should answer and does not. The reply is the correct one and also the end of the road: if it says In progress, the fulfillment service assigned to that order has not yet fulfilled it, or has not updated Shopify. The merchant said they would take those steps. There is no follow up.

Three threads, three years, one volunteer answering all of them, no Shopify staff reply on any of the pages, and not one confirmed resolution. The recommended fix in every case is to take the order back by hand, one order at a time, by reassigning its location. That is a workaround for a store with one stuck order. It is not a process.

## And you cannot filter it out of your queue

In October 2026 a merchant filed the request that names the operational half of this problem. They wanted a view of orders whose fulfillment work has not started, and reported that [filtering for Unfulfilled still includes orders displayed as In progress](https://community.shopify.com/t/make-in-progress-available-in-orders-fulfillment-status-filters/690435), while the Fulfillment status is not filter offers Fulfilled, Partially fulfilled, Scheduled, On hold and Declined, and does not offer In progress. The request is open, with no Shopify answer on the page.

Read that as a packing queue rather than as a filter bug. Your Unfulfilled view holds two kinds of work that need opposite actions: orders somebody at your end can pick right now, and orders you are waiting on a third party for. You cannot separate them, and you cannot subtract the second kind. So every morning the queue overstates the work you can actually do, and the orders you are waiting on hide in the middle of it looking like everything else.

The workaround in that thread is to tag an order when its fulfillment order moves to in progress and then filter on the tag. It works. It also means a state Shopify already knows has to be copied into a field you maintain before anybody can use it, which is a fair description of most of the automation on most Shopify stores.

## The order level status can disagree with the admin

One more trap, and it is the reason the obvious alert does not fire. In December 2025 a developer reported that on a staging store the admin showed the physical products in the process of being delivered and the timeline showed fulfillment had been initiated, while [the API returned UNFULFILLED](https://community.shopify.dev/t/displayfullfillmentstatus-in-api-doesnt-match-actual-status-of-the-order/27055) and the fulfillments object was empty.

They answered it themselves the next day. The in progress status at the order level is set when all line items have the in progress status, and to see a single item's state you look at its fulfillment group rather than at the order. Shopify's reply thanked them for posting the answer.

The operational lesson is worth more than the API detail. Any alert built on the order level fulfillment status will miss every order where only part of the request was accepted, which is the normal shape of an order split across two locations. Read the fulfillment orders, one per location, and the order level summary stops mattering.

## What it costs while it sits there

The customer side is the one you hear about. The order is paid, silent and five days old, and the person who paid writes in to ask where it is. You open the order and you are as uninformed as they are, because the only record of what happened is a timeline on that one order and the only next step is an email to the warehouse. The reply you can send is that you are checking, which is the reply nobody wants.

The money side is quieter. You cannot refund items on a requested fulfillment, so a cancellation you owe somebody waits on a third party answering their email. If the goods actually shipped and nobody reported it, the order sits open in your store until somebody decides to reship it. And if you reach for Revert to unfulfilled without confirming the cancellation, you can pay for two shipments of the same order and give one of them away.

None of this is expensive on one order. All of it is expensive on half a percent of orders for a quarter, which is what it becomes when nothing is watching, because the orders that stall are invisible by construction: they look like work in progress, and work in progress is the one state nobody investigates.

## What the automation actually has to do

As a Dugong playbook, in plain prose:

```
# trigger
Daily pass over every open
fulfillment order

# steps
1. Read fulfillment orders, not
   orders
2. Age each one from your own
   record
3. Split the waiting from the
   accepted
4. Check whether any shipment
   exists
5. Chase the service with the
   order in hand
6. Take the order back the only
   way Shopify allows
7. Tell the customer before they
   ask
```

Step one is the unit of work. An order can hold several fulfillment orders, one per assigned location, and each has its own status and its own request status. Reading the order level summary is what produced the December 2025 confusion, and it hides exactly the case you care about, the order where one location shipped and the other said yes and stopped.

Step two is the part only you can do. Store today's set of open fulfillment orders with their statuses, every day, and the age of a stall becomes a subtraction instead of a guess. This is unglamorous and it is the whole reason the defect goes unnoticed: Shopify can tell you the state and cannot tell you the duration, so duration has to be kept somewhere.

Step three is the triage that makes the list actionable. A request still sitting at submitted is a conversation about responsiveness with your warehouse. One sitting at accepted with nothing shipped is a conversation about a specific order, and it is more urgent, because somebody has already promised. Those two lists go to different places and should never arrive as one alert.

Step four is the check that catches the dishonest case. An order can be fully packed, shipped and delivered while Shopify still says In progress, which is what two of those three threads were actually about. Ask whether any fulfillment exists for that fulfillment order, and whether tracking was ever attached, before you tell anybody it has not shipped. Adding or updating tracking is allowed at any time regardless of who created the fulfillment, so this is also often the cheapest repair.

Step five is the chase, and it should arrive as evidence rather than as a question. The warehouse gets the order name, the fulfillment order, the date the request went out, how long it has been accepted and whether any shipment exists, in one message. A 3PL can act on that in a minute. A message asking whether they have seen order 10412 starts a thread.

Step six is the recovery, and it is the step that should always involve a person. Cancel request before acceptance is safe. Request cancellation after it is a negotiation. Revert to unfulfilled without written confirmation is how you ship twice. Automate the preparation of all three and let somebody press the button.

Step seven is the part that pays for the rest. The customer should hear about a five day stall from you, with what you know and what you are doing, before they write in. The same detection that feeds the warehouse chase feeds that email, and the email costs nothing once the detection exists.

## Do this before you close the laptop

Three things, about twenty minutes, no tooling required.

Open your orders, filter to Unfulfilled, and read the status chips rather than the count. Every row that says In progress is an order you are waiting on somebody for. Open the oldest three and look at the detailed status on each: Requested means nobody has answered, Accepted means somebody said yes. Write the order numbers down, because today's list is the first entry in the record Shopify does not keep.

Then take the oldest one that says Accepted and check the timeline for the date the request went out. That number, in days, is the honest measure of how long this has been invisible in your store. In most stores that have a 3PL it is longer than anybody would have guessed, and the order is usually either shipped and unreported or genuinely lost.

Last, send your warehouse one message listing every In progress order older than three days, with the request dates. Their answer tells you which of the two failures you have: a service that is slow to accept, or a service that accepts and forgets. Those need different conversations, and most stores have never separated them.

> **◆ READING** Two companion pieces if this one landed: [the order your warehouse never heard about](https://blog.dugong.live/how-to-catch-shopify-orders-that-never-sync-to-shipstation.html), on the handoff that fails before anybody accepts anything, and [the half of the order that never ships](https://blog.dugong.live/how-to-catch-shopify-orders-where-half-the-order-never-ships.html), on the remainder that falls out of every report you read.

If you run a store with a version of this story, the order that sat at In progress for three weeks, the 3PL that accepts everything and ships most of it, the shipment that arrived before Shopify ever admitted it existed, the inbox is open: `field-notes@dugong.live`. We are collecting case studies for the next issue.

---

## Common questions

### Why is my Shopify order stuck in progress?

Because In progress is not a stage of work, it is a statement about who is holding the order, and it stays true for as long as they hold it. Shopify's help page says that when you request a fulfillment the status changes to In progress and you need to wait for a response from your fulfillment service. The API says the matching state means the fulfillment order is being processed. Both sentences are still accurate on day nine. Two different situations wear the same badge: nobody at the warehouse has answered your request yet, and somebody answered yes and then did nothing. The admin tells them apart one order at a time, in the detailed status, which reads either Requested or Accepted. A merchant in April 2024 posted that their orders kept saying Still In Progress with no information for customers, and the answer they got is the right one: if it says In progress, the fulfillment service assigned to that order has not yet fulfilled it, or has not updated Shopify. Nothing in Shopify distinguishes those two either.

Permalink: https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#faq-1

### Why can't I mark a Shopify order as fulfilled?

Because the order is assigned to a fulfillment service location, and Shopify hands the status to that service. The help pages are explicit in two places. The Mark as fulfilled button is not available on orders assigned to fulfillment service locations, and if an order is assigned to a third-party fulfillment service you cannot manually mark it as fulfilled or in progress, because the service controls the status and marks the order in progress automatically when it accepts your request. Two more restrictions arrive with the request. Once it is sent you can no longer edit the order or refund items. And cancelling a fulfillment in your Shopify admin does not stop a fulfillment that is in progress, so the cancel action you can reach is not the one you want. This is why the community answers to this question all end in the same place: move the fulfillment order to a location you manage, then fulfill it yourself.

Permalink: https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#faq-2

### How do I get a Shopify order out of In progress?

There is one documented path and it runs through the fulfillment service rather than around it. If the request has not been accepted yet, the admin offers Cancel request and the order returns to Unfulfilled. If it has been accepted, you use Request cancellation and wait. When the service accepts the cancellation it is noted in the timeline and the order returns to Unfulfilled; if it rejects, the service carries on fulfilling. There is also a Revert to unfulfilled action for the case where the service has cancelled but cannot update Shopify, and the help page is blunt about it: you need to contact your fulfillment service to confirm the fulfillment is cancelled first, because reverting an order to unfulfilled does not stop your fulfillment service from fulfilling the order. Skip that confirmation and the likely outcome is a shipment you were charged for and a customer who gets the goods twice. If you want to ship it yourself, change the fulfillment order's location to one you manage, and when the request was already accepted, request cancellation and wait for the service to accept before you move it.

Permalink: https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#faq-3

### Can I filter Shopify orders by In progress?

Not in the fulfillment status filter, which is the practical heart of this problem. A merchant raised it as a feature request in October 2026: filtering for Unfulfilled still includes orders displayed as In progress, and the Fulfillment status is not filter offers Fulfilled, Partially fulfilled, Scheduled, On hold and Declined, but does not offer In progress. The request is open with no Shopify answer on the page. Read what that means for a packing queue. Your Unfulfilled view mixes two kinds of work that need opposite actions: orders you can pick right now, and orders you are waiting on somebody else for. You cannot separate them and you cannot exclude the second kind. The workaround suggested in that thread is to tag an order when its fulfillment order moves to in progress and then filter on the tag, which works, and which means the state Shopify already knows has to be copied into a field you maintain before it becomes usable.

Permalink: https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#faq-4

### Why does the Shopify API say unfulfilled when the admin shows in progress?

Because the order level status is a summary of every line item, and a summary only moves when all of them do. A developer hit this in December 2025 on a staging store: the admin showed the physical products in the process of being delivered and the timeline showed fulfillment had been initiated, while displayFulfillmentStatus came back UNFULFILLED and the fulfillments object was empty. They worked out the answer themselves the next day. The in progress status at the order level is set when all line items have the in progress status, and to see one item's state you look at its fulfillment group rather than the order. The Shopify staff reply thanked them for posting it. The operational lesson is worth more than the API detail. Any alert built on the order level status will miss every order where only part of the request was accepted, which is the normal shape of an order split across two locations, so the thing to read is the fulfillment orders.

Permalink: https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#faq-5

### Can Shopify Flow alert me when an order sits in progress too long?

Not on its own, because Flow runs on events and this defect is the absence of one. There is no event when a warehouse that said yes does nothing, so there is nothing for a workflow to fire on. You can tag an order when its fulfillment order goes in progress, which is the workaround the October 2026 feature request thread settles on, and that gives you something to filter. What it does not give you is age, and age is the only signal that matters here. Shopify records no acceptance timestamp anywhere: the fulfillment order carries created at and last updated, the latest date by which items need to be fulfilled, and nothing that says when the service accepted. So the clock has to be yours. Write down the set of fulfillment orders sitting at in progress today, compare it with yesterday's, and the ones that appear in both lists for a week are the ones to chase. That is a daily read and a stored comparison rather than a trigger, which is why it has stayed unbuilt in most stores.

Permalink: https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-progress.html#faq-6

---

## Read next

- [The order your warehouse never heard about](https://blog.dugong.live/how-to-catch-shopify-orders-that-never-sync-to-shipstation.html): Shopify never sent the order, ShipStation never got it, and no dashboard shows an error. The AI playbook that reconciles the two every hour.
- [The half of the order that never ships](https://blog.dugong.live/how-to-catch-shopify-orders-where-half-the-order-never-ships.html): Two items shipped, the third never moved, and Partially fulfilled is Shopify agreeing that something is missing and doing nothing. The AI playbook that sweeps the remainders.
- [The package that stops moving](https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-transit.html): Every shipping signal Shopify has fires on an event, and nothing fires when the scans stop. The AI playbook that flags the stall before the customer does.
