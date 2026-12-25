# How to ship Shopify orders by requested delivery date, not order date

> Two hundred orders in the queue. One is for Christmas Eve, one is for tomorrow, and the only way to tell them apart is to open each order and read a line somebody typed into a box called Additional details.

- Canonical: https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html
- Author: Priya Singh (https://blog.dugong.live/priya-singh.html)
- Published: 2026-11-29
- Section: Research
- Word count: 3104
- Dispatch: Nº 152 · Research · 11 min read
- Full headline on page: How to ship Shopify orders by *requested* delivery date, not order date
- Keywords: shopify sort orders by delivery date, shopify requested delivery date, shopify ship by date, shopify delivery date picker order, shopify hold order until ship date, shopify order note attributes filter, shopify filter orders by metafield, shopify made to order ship date, shopify delivery date fulfillment
- Entities: Shopify (https://www.wikidata.org/wiki/Q7501150); Order fulfillment (https://www.wikidata.org/wiki/Q1473552); Tag (metadata) (https://www.wikidata.org/wiki/Q658349); Business process automation (https://www.wikidata.org/wiki/Q5001911)
- Section anchors: The short answer (https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#h-the-short-answer); Shopify never asks for the date (https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#h-shopify-never-asks-for-the-date); Attributes, properties, and the date that vanished (https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#h-attributes-properties-and-the-date-that-vanished); The orders page cannot see the field that matters (https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#h-the-orders-page-cannot-see-the-field-that-matters); Filtering by metafield almost works (https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#h-filtering-by-metafield-almost-works); Scheduled is a real status you cannot reach (https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#h-scheduled-is-a-real-status-you-cannot-reach); A hold is the only honest lever (https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#h-a-hold-is-the-only-honest-lever); What a wrong-day shipment costs (https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#h-what-a-wrong-day-shipment-costs); What Flow can do, and where it stops (https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#h-what-flow-can-do-and-where-it-stops); What the automation actually has to do (https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#h-what-the-automation-actually-has-to-do); Do this before you close the laptop (https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#h-do-this-before-you-close-the-laptop); Common questions (https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#faq-heading); Read next (https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#related-heading)
- Sources: Shopify Help Center | Editing the checkout form options (https://help.shopify.com/en/manual/checkout-settings/checkout-form-options); Shopify Help Center | Viewing and filtering orders (https://help.shopify.com/en/manual/fulfillment/managing-orders/viewing-orders); Shopify Help Center | Filtering orders using order metafields (https://help.shopify.com/en/manual/fulfillment/managing-orders/viewing-orders/filtering-orders-with-metafields); Shopify Help Center | How order statuses work (https://help.shopify.com/en/manual/fulfillment/managing-orders/order-status); Shopify Help Center | Triggers in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/triggers); Shopify Help Center | Actions in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/actions); Shopify Help Center | Scheduled time (https://help.shopify.com/en/manual/shopify-flow/reference/triggers/scheduled-time); Shopify Help Center | Hold fulfillment (Shopify Flow) (https://help.shopify.com/en/manual/shopify-flow/reference/actions/hold-fulfillment); Shopify.dev | cart object, Liquid reference (https://shopify.dev/docs/api/liquid/objects/cart); Shopify.dev | line_item object, Liquid reference (https://shopify.dev/docs/api/liquid/objects/line_item); Shopify Dev | fulfillmentOrder query, GraphQL Admin API (https://shopify.dev/docs/api/admin-graphql/latest/queries/fulfillmentOrder); Shopify.dev | fulfillmentOrderReschedule mutation, Admin GraphQL API (https://shopify.dev/docs/api/admin-graphql/latest/mutations/fulfillmentOrderReschedule); Shopify Community | How can I sort orders by delivery date instead of order date? (https://community.shopify.com/t/how-can-i-sort-orders-by-delivery-date-instead-of-order-date/74349); Shopify Community | Date Picker, dates not being saved in cart, checkout or order notes (https://community.shopify.com/t/date-picker-dates-not-being-saved-in-cart-checkout-order-notes/195188); Shopify Community | POS Shopify, orders shown by due date of delivery (https://community.shopify.com/t/pos-shopify-orders-delivery-and-pick-up-shown-by-due-date-of-delivery/90761); Shopify Community | How to set up automatic alerts for late order fulfillment? (https://community.shopify.com/t/how-to-set-up-automatic-alerts-for-late-order-fulfillment/171438); Shopify Community | FulfillmentOrder delivery method min and max delivery dates are always NULL (https://community.shopify.com/t/fulfillmentorder-delivery-method-min-max-delivery-dates-are-always-null/244643)
- Publisher: Dugong Field Notes, https://blog.dugong.live/ (Dugong, https://dugong.live)

---

Two hundred orders in the queue on a Monday morning.

One of them is for Christmas Eve. One is for tomorrow. Three are for a wedding on the 12th. The only way to tell them apart is to open each order and read a line somebody typed into a box called Additional details.

So the warehouse does what warehouses do. It picks in the order the orders arrived, and the Christmas Eve box goes out on the first of December.

## The short answer

Shopify has no field for the date a customer asked you to deliver. Checkout cannot collect one, the order does not hold one, and the orders page cannot filter or sort by one.

So the date arrives as a cart attribute, a line item property or a note. The admin will show you that on one order and will not let you search it across two hundred. Order metafield filtering looks like the answer until you read the list of supported types, which is single line text, company reference, metaobject reference, and true or false. Not date.

The working answer is to normalize the date into an ISO text value the moment the order lands, tag it, hold anything too early to ship under a hold of your own, release by the calendar, and sequence the queue on the promise rather than the purchase.

## Shopify never asks for the date

Start with where the date did not come from. Shopify's checkout form options page lists every customer information field you can show, hide or require, and the list is short: full name, company name, company VAT number, address line 2, and the shipping address phone number. No delivery date field, and no delivery instructions field either. Changing what checkout asks for needs an app that customizes the information, shipping, and payment pages of checkout, limited to Plus.

Which means every delivery date on your store came from somewhere else: a date input dropped into the cart template, or one of the delivery date picker apps. Shopify never designed a home for it, so each of those tools picked its own.

## Attributes, properties, and the date that vanished

There are two mechanisms and they are not interchangeable, which is the single most common reason a date picker appears to work and then the date is nowhere on the order.

A cart attribute holds additional attributes entered by the customer with the cart, captured with an input named `attributes[attribute-name]` inside the cart form. A line item property belongs to one line, and is captured with an input named `properties[property-name]` inside a product form. The note is a third thing, additional information captured with the cart, and there can only be one instance of it on the cart page.

Now read the thread. February 2023, thirteen posts, running to June 2025, no Shopify staff answer. A merchant reports that when I place a successful order the date has not been saved and i cannot see the date in the order. Someone tells them to add properties[date] instead of attributes[date], and the next day they say it worked, because their input was in the product form all along. Then September 2023: another merchant is still not seeing the date selected show up on the order. February 2024: i changed the word to properties but nothing happens. May 2024: the date indicated by the client is still not visible in the Orders.

Three merchants made the same word swap and got nothing, because swapping the word without moving the input fixes nothing. The reason surfaced a year in, in one line that should have been the first reply: this input field must be inside the add to cart submit form. Decide whether the date belongs to the order or to a line, then put the input in the form that matches. If the picker is an app, open a recent order and find out which of the three it chose, because that decides everything downstream.

## The orders page cannot see the field that matters

Here is where a data modeling detail becomes a daily operational problem. Shopify's own page on viewing and filtering orders says you can search for specific orders using order numbers, customer names, email addresses, or product details, and use filters to narrow results by fulfillment status, payment status, sales channel, date range, or tagged orders.

Read that list for what is missing. The date range is the order date. Nothing on it reads a cart attribute, a line item property or the note. So the one fact that decides when an order has to ship is invisible to every tool the admin gives you for working a queue.

This is not only true of dates a customer typed. Shopify calculates a deadline of its own for every order from your fulfillment time setting and renders it as a Fulfill by column, and that field is not on the filter list either, which is [the ship date your store never flags](https://blog.dugong.live/how-to-catch-shopify-orders-that-miss-their-fulfill-by-date.html). Both dates land in the same place: visible one row at a time, unqueryable across the queue.

The request has been open a long time. A thread asking how to sort orders by delivery date instead of order date opened in October 2021 and was still collecting replies in November 2026, with no staff answer and no accepted solution in five years. Its author wrote that surely we are not alone in wanting to know who whats what for a particular date, and that they were struggling to find a reporting app that will print off with these options. Almost every reply since is an app vendor naming their own reporting tool.

A second thread, January 2022, asked to see delivery and pickup orders by due date in Shopify POS. No replies at all, 43 views, and an author who had already been told by Shopify support to look into applications. Their sentence on the daily cost is the clearest in either thread: it makes us scroll and look into each order to sort out which one is due for today.

One reply in that thread, five years later, points the right way: check the picker's order tagging settings, filter the order list by that tag, save it as a view. That is the correct instinct, because tagged orders is the one thing on the filter list you fully control. The same reply offers the fallback everyone ends up with: export to CSV, where the note attributes come out in a single Note Attributes column, then a formula and a pivot table.

## Filtering by metafield almost works

Order metafields can be filters now, which is most of the way to a solution: you can filter orders using order metafields on the Orders page, with a maximum of five definitions.

Then you read which types are allowed. Single line text, company reference, metaobject reference, and true or false, each also as a list. Date is not on it. Shopify has a Date metafield type, described as a date and time value supporting date values in ISO 8601 format, and you cannot filter the order list by it.

So store the delivery date as a single line text metafield, in ISO form. Write `2026-12-24`, not 24/12/2026 and not Dec 24. ISO text sorts correctly as text, groups correctly, filters like any other single line value, and reads the same to a person, an app and a model. Add a true or false definition beside it for whether the order is dated at all, so you can pull the whole set in one click. That is two of your five definitions spent, deliberately, on the thing you actually filter by every day.

## Scheduled is a real status you cannot reach

This is the part that stings, because Shopify already has the machinery you want. It is wired to something else.

Scheduled is a listed fulfillment status, alongside Unfulfilled, In progress, On hold, Partially fulfilled, Fulfilled and Fulfillment not required. The explanation is one sentence: prepaid subscription orders have a Scheduled status until the fulfillment date is reached.

Underneath, every fulfillment order carries a fulfillAt field, documented as the date and time at which the fulfillment order will be fulfillable, and when this date and time is reached, the scheduled fulfillment order is automatically transitioned to open. A queue that opens itself on the day, with no polling and no hold to lift. That is the feature.

The catch is in the same paragraph. A pre-order fulfillAt is nil, and a standard order fulfillAt is the order creation date. Your dated order was open the second it was paid. And the mutation that moves the date, fulfillmentOrderReschedule, reschedules a scheduled fulfillment order, which yours never was.

There is one writable date worth using. A fulfillment order also carries fulfillBy, the latest date and time by which all items in the fulfillment order need to be fulfilled, and an order management app can set it. Put the promise there. It is the only field in Shopify's own model that means deadline, so a 3PL or a fulfillment app can read it without parsing your notes. It gates nothing, which is the next section's problem. The same gap shows up one level down: asked in August 2023 where the min and max delivery dates from a carrier service are stored, the answer was that Shopify does not currently support saving them, and the workarounds offered were metafields and note attributes.

## A hold is the only honest lever

If the date cannot gate fulfillment, something has to stand in front of the order. That is a fulfillment hold. An order on hold cannot be fulfilled until the hold is released, which is precisely the behavior you want for a box that must not leave for three weeks.

Two things about holds are easy to get wrong. The first: nothing releases itself. No field expires a hold on a date. Something has to come back every morning and lift it, and that daily job is the part most builds skip, which is how stores end up with orders held past their own delivery date.

The second: holds stack, and they belong to whoever placed them. An app can place up to ten active holds on one fulfillment order, and to place more than one it has to supply a handle. So your calendar hold needs its own handle and reason notes naming the date it waits for, so a human reading the order knows why it is parked and so lifting yours does not lift the fraud hold somebody else put there. We took the mechanics of releasing holds safely apart in the dispatch on held orders that nobody releases.

## What a wrong-day shipment costs

Both directions hurt, and only one of them generates a ticket.

Too early is the quiet one. Perishables arrive and sit. Flowers show up a week before the anniversary. A gift lands before the birthday and the surprise is gone. A box sits on a porch because it arrived eleven days before anyone was home. Most of these never become a complaint. They become a customer who does not order again.

Too late is the loud one, and it is rarely a partial failure. A cake for Saturday delivered on Monday is not a late order, it is a refund plus an apology plus a review. The date was the purchase.

Which is why the number to track is signed variance from the promise, in days, in both directions, and not an on-time percentage. On-time counts an order that went out nineteen days early as a success. A merchant trying to build even the late-side alert in November 2022 ran into the same wall: they had not seen any way in Shopify Flow to compare dates to the current date, found the scheduled unfulfilled orders feature was limited to Plus, and in the end automated it outside Shopify.

## What Flow can do, and where it stops

Flow has more of the pieces than people expect. Add order tags, Update order metafield, Update order note, Hold fulfillment order, Release fulfillment order holds, Get order data and Get fulfillment order data are all real actions. You can build the skeleton of this.

What is missing is the clock. None of Flow's 84 triggers names a delivery date, a requested date, a fulfillment deadline or a scheduled fulfillment order, and no action writes a fulfillment date. The Scheduled time trigger runs a workflow on a repeat, smallest interval ten minutes, longest one year, but because there is no specific event in your store or from an app that starts the workflow, there is no data automatically included. Its one variable is scheduledAt, the time and date when the workflow is scheduled to run. That is why the merchant above could not compare a date to the current date: on an event trigger, Flow has no today.

So the Flow version is: on Order created, loop the order's custom attributes, write a tag shaped `ship-2026-12-24`, hold the fulfillment order, and then on a daily schedule query that tag and release. It works until it doesn't. Get order data returns a list of anywhere from 0 and 100 resources, so the hundred and first dated order falls off the end silently. And the warning on its own documentation page is the dangerous one: be mindful of what happens if your query fails, because often the API will return all results instead of none. On a workflow whose job is releasing holds, a failed query does not release nothing. It releases everything.

None of it answers the question that matters most either, which is whether the date the customer picked is one you can actually meet.

## What the automation actually has to do

Seven steps. The first two are data hygiene, the next one is the only one that prevents anything, and the last four are the daily loop.

```
# trigger
On order created, and
every morning

# steps
1. Capture the date in one
   place
2. Normalize it on arrival
3. Check it against your
   lead time
4. Hold what is too early
5. Release by the calendar
6. Sort the queue by
   promise date
7. Count the days you
   missed
```

**Capture the date in one place.** One field name, one format, one form. If a theme snippet and an app both write a date, you will have two dates and no way to know which one the customer saw on the confirmation page. Pick cart attribute or line item property based on whether the date applies to the whole order or to one line, and then never write it anywhere else.

**Normalize it on arrival.** The moment the order lands, parse whatever the picker wrote, and it will be inconsistent, into one ISO value. Write that to the single line text metafield you can filter, add the tag so the order list can find it, and set fulfillBy so fulfillment tooling reads a deadline rather than a sentence. One parse, at the door, is the difference between a queue you can query and a column you read by hand.

**Check it against your lead time.** This is the step that saves money, and the only moment it works is when the order arrives. Compare the requested date against your cutoff time, the production time for what was ordered, the carrier's realistic transit time to that postal code, and whether the stock is on the shelf at the location that will ship it. Anything unmeetable gets flagged and a message goes out the same hour, while the customer can still pick another date. Found on the due date, it is an apology. Found at checkout, it is a conversation.

**Hold what is too early.** Place your own hold, with your own handle and reason notes naming the ship date. Do not hold orders that have nothing to wait for; a hold on a same-week order is just an extra step for the picker.

**Release by the calendar.** Every morning, lift only your hold, only on the orders whose ship date is today, counting back from the delivery date through transit time rather than releasing on the delivery date itself. Fail closed: if the query that selects those orders returns a count that looks wrong, release nothing and raise an alarm, because the default failure mode here is releasing the whole queue.

**Sort the queue by promise date.** The pick list is the actual deliverable. Orders in promise order, oldest promise first within a day, with the date printed on the line. If your warehouse works from a printed sheet or a 3PL feed, the date has to be on it, because a pick list in purchase order is the original problem wearing a different hat.

**Count the days you missed.** Signed variance from the promise, per order, every day, early and late. One number, both directions. The early shipments are the ones nobody reports, so they are the ones a measurement has to go looking for.

## Do this before you close the laptop

Three things, about twenty minutes, nothing to install.

Open a recent order that has a date on it and find out where the date actually lives: in Additional details, which means a cart attribute, under a line item, which means a property, or in the Notes box. Then try to find that same order from the orders page without opening it. That failure, in one minute, is the whole article.

Then count your order metafield definitions. You have five that can filter the order list. If they are spent on things you never filter by, you cannot have this one until you free a slot, and that is better decided now than discovered in December.

Last, take ten of last month's dated orders and work out the days between the date you shipped and the date the customer picked, with the sign. If you have never measured this, expect the early ones to outnumber the late ones and to be bigger.

> **◆ READING** Two companion pieces if this one landed: [the order on hold that nobody releases](https://blog.dugong.live/how-to-automatically-release-held-shopify-orders-when-stock-arrives.html), on getting a hold lifted safely once something has to lift it, and [the order tag you set by hand](https://blog.dugong.live/how-to-automatically-tag-orders-on-shopify.html), on the tagging that makes an order findable in the first place.

If you have a version of this story, the wedding order that shipped in October, the cake that arrived on Monday, the date nobody could filter by in December, the inbox is open: `field-notes@dugong.live`. We are collecting case studies for the next issue.

---

## Common questions

### How do I sort Shopify orders by delivery date instead of order date?

You cannot, not directly, and that is the whole problem. The orders page lets you search by order numbers, customer names, email addresses, or product details, and lets you narrow results by fulfillment status, payment status, sales channel, date range, or tagged orders. The date range there is the order date, not a date your customer chose. Nothing in that list reads a cart attribute, a line item property or the notes box, which is where every delivery date picker writes its value. The thread asking for this opened in October 2021 and was still being answered in November 2026, with no Shopify staff reply and no accepted solution in five years, and almost every answer in it is an app vendor recommending their own reporting tool. The one reply that points the right way suggests getting the date into an order tag and then saving that filter as a view, because tagged orders is the one thing on the filter list that you control. That is the real answer: you do not sort by the date, you write the date somewhere the admin can already see, which means a tag and a single line text metafield in ISO form.

Permalink: https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#faq-1

### Why did my Shopify delivery date picker not save the date to the order?

Almost always because the input is in the wrong form for the name it carries. Shopify has two separate mechanisms and they are not interchangeable. A cart attribute is captured with an input named attributes[attribute-name] inside the cart form, and holds additional attributes entered by the customer with the cart. A line item property is captured with an input named properties[property-name] inside a product form, and belongs to that one line. Put attributes[date] inside the add to cart form and nothing lands anywhere. This is exactly what happened in a February 2023 thread that ran to June 2025 with thirteen posts and no staff answer. The first merchant was told to write properties[date] instead of attributes[date] and reported that it worked, because their input was in the product form. Three later merchants made the same word swap and reported that the date still did not appear on the order, and the reason surfaced a year in: the input has to sit inside the add to cart submit form. Swapping the word without moving the input fixes nothing. Decide first whether the date belongs to the order or to a line, then put the input in the form that matches.

Permalink: https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#faq-2

### Can I filter Shopify orders by a delivery date metafield?

You can filter orders by metafields, but not by a metafield of the Date type. Shopify's own page on filtering orders using order metafields lists the types that work, and the list is single line text or single line text as a list, company reference or company reference as a list, metaobject reference or metaobject reference as a list, and true or false. Date is not on it, even though a Date metafield exists and supports date values in ISO 8601 format. There is also a budget: you get a maximum of five definitions enabled for filtering on the order list and in the Admin API. The way through is to store the delivery date as a single line text metafield in ISO form, so 2026-12-24 rather than 24/12/2026. ISO text sorts and groups correctly as text, filters like any other single line value, and reads the same to a human, an app and a model. Keep a true or false definition alongside it for whether the order is dated at all, so you can pull the whole set in one click, and spend the remaining three definitions carefully.

Permalink: https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#faq-3

### Can Shopify Flow hold an order until a delivery date?

Flow can place the hold and can lift it, but it cannot schedule either one, and it has no idea what today is unless you tell it. The Hold fulfillment order action changes the status of the order that triggers the workflow to On hold, and an order with that status is not fulfilled until the status is removed. Release fulfillment order holds lifts holds again. What is missing is the clock. None of Flow's 84 triggers names a delivery date, a requested date, a fulfillment deadline or a scheduled fulfillment order, and there is no action that writes a fulfillment date. The Scheduled time trigger will run a workflow on a repeating schedule, with a smallest possible interval of ten minutes and a longest of one year, but because there is no specific event in your store or from an app that starts the workflow, there is no data automatically included, so you have to fetch the orders yourself with Get order data. A merchant trying to build exactly this alert in November 2022 wrote that they had not seen any way in Shopify Flow to compare dates to the current date, and ended up doing it in Zapier instead. A Flow build is possible if you tag every dated order at creation and query that tag on a daily schedule. Two things will break it: Get order data returns a list of anywhere from 0 and 100 resources, so day 101 falls off the end, and its own documentation warns that if your query fails, often the API will return all results instead of none, which on a release workflow means releasing the entire queue at once.

Permalink: https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#faq-4

### What is the Scheduled fulfillment status on a Shopify order?

It is the status you want and cannot reach from a normal order. Shopify lists Scheduled among its fulfillment statuses, next to Unfulfilled, In progress, On hold, Partially fulfilled, Fulfilled and Fulfillment not required, and explains it in one line: prepaid subscription orders have a Scheduled status until the fulfillment date is reached. Underneath, a fulfillment order carries a fulfillAt field, described as the date and time at which the fulfillment order will be fulfillable, and when that date and time is reached the scheduled fulfillment order is automatically transitioned to open. That is precisely the behavior a dated order needs. The catch is in the same paragraph: a pre-order fulfillAt is nil and a standard order's fulfillAt is the order creation date, so a normal order is already open on the day it lands. The mutation that moves the date, fulfillmentOrderReschedule, reschedules a scheduled fulfillment order, so it is the wrong tool for an order that was never scheduled. There is a writable field worth using anyway: fulfillBy, the latest date and time by which all items in the fulfillment order need to be fulfilled, which an order management app can set as a real deadline. It records the promise where fulfillment tooling can read it. It just does not gate anything, so the hold still has to do the work.

Permalink: https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#faq-5

### Can Shopify stop a customer picking a delivery date you cannot meet?

Not on its own. Shopify's checkout cannot collect a date at all: the customer information fields you can show, hide or require are full name, company name, company VAT number, address line 2, and the shipping address phone number, and that is the list. Varying what checkout asks needs an app that customizes the information, shipping, and payment pages of checkout, and that is limited to Plus. So every date on your orders came from a theme input or an app, and whatever validation it does is its own. Most pickers block weekends and a fixed lead time in days, which is not the same question as whether you can meet this date, for this product, to this postal code, with the stock you have. An automation like Dugong closes that gap at the moment the order lands rather than the morning it is due: it reads the date out of wherever the picker wrote it, normalizes it, compares it against your cutoff, your production time, the carrier's transit time to that address and the actual stock, flags the orders that cannot be met while there is still time to move them, holds the ones that are too early under its own named hold, releases by the calendar, and hands the warehouse a queue in promise order. The honest limits: it cannot add a field to Shopify's checkout, it cannot make a carrier faster, and if your picker is writing the date into a place nothing can read, the picker has to change first.

Permalink: https://blog.dugong.live/how-to-ship-shopify-orders-by-requested-delivery-date.html#faq-6

---

## Read next

- [The order on hold that nobody releases](https://blog.dugong.live/how-to-automatically-release-held-shopify-orders-when-stock-arrives.html): A held Shopify order waits while three later customers buy the same restocked unit and ship first. The AI playbook that releases oldest promise first.
- [The order tag you set by hand](https://blog.dugong.live/how-to-automatically-tag-orders-on-shopify.html): Shopify Flow tags an order when one thing is true, but real tagging reads the whole order at once. The AI playbook that sets routing tags automatically.
- [The preorder that holds your order hostage](https://blog.dugong.live/how-to-set-up-pre-orders-on-shopify-without-holding-in-stock-items.html): One pre-order line holds the whole Shopify order, so the thing on your shelf waits weeks. The AI playbook that ships what is ready and holds only the late line.
