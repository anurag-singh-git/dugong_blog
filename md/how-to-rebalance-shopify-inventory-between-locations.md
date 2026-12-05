# How to rebalance Shopify inventory between locations

> One location has been sold out since the start of the month. Another is holding forty of the same variant. Shopify stores both numbers and compares them nowhere, so the transfer that fixes it happens only if somebody goes looking.

- Canonical: https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html
- Author: Priya Singh (https://blog.dugong.live/priya-singh.html)
- Published: 2026-11-23
- Section: Research
- Word count: 2304
- Dispatch: Nº 148 · Research · 8 min read
- Full headline on page: How to *rebalance* Shopify inventory between locations
- Keywords: rebalance shopify inventory between locations, shopify transfer inventory between locations, shopify stock in the wrong location, shopify multi location inventory report, days of cover by location shopify, shopify flow inventory transfer, inventorytransfercreate, shopify low stock by location, shopify inventory transfer automation
- Entities: Shopify (https://www.wikidata.org/wiki/Q7501150); Inventory management (https://www.wikidata.org/wiki/Q3761396); Distribution center (https://www.wikidata.org/wiki/Q1229659); Business process automation (https://www.wikidata.org/wiki/Q5001911)
- Section anchors: The short answer (https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html#h-the-short-answer); Shopify counts per location and compares nowhere (https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html#h-shopify-counts-per-location-and-compares-nowhere); The report that almost does it (https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html#h-the-report-that-almost-does-it); Stock in the wrong place is not just a stockout (https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html#h-stock-in-the-wrong-place-is-not-just-a-stockout); Flow can finish a transfer and cannot start one (https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html#h-flow-can-finish-a-transfer-and-cannot-start-one); Asked in 2022, still open (https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html#h-asked-in-2022-still-open); What the automation actually has to do (https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html#h-what-the-automation-actually-has-to-do); Do this before you close the laptop (https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html#h-do-this-before-you-close-the-laptop); Common questions (https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html#faq-heading); Read next (https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html#related-heading)
- Sources: Shopify Help Center | Transfers (https://help.shopify.com/en/manual/inventory-and-locations/inventory-transfers); Shopify Help Center | Creating and processing inventory transfers (https://help.shopify.com/en/manual/inventory-and-locations/inventory-transfers/creating-and-processing-transfers); Shopify Help Center | Inventory reports (https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/default-reports/inventory-reports); Shopify Help Center | Setting up and managing locations (https://help.shopify.com/en/manual/inventory-and-locations/locations/setup); Shopify Help Center | Setting up order fulfillment for locations (https://help.shopify.com/en/manual/inventory-and-locations/locations/fulfillment); Shopify Help Center | Stocky (https://help.shopify.com/en/manual/sell-in-person/shopify-pos/inventory-management/stocky); Shopify Help Center | Triggers in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/triggers); Shopify Help Center | Actions in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/actions); Shopify Help Center | Get order data, Shopify Flow reference (https://help.shopify.com/en/manual/shopify-flow/reference/actions/get-order-data); Shopify.dev | InventoryLevel object, Admin GraphQL API (https://shopify.dev/docs/api/admin-graphql/latest/objects/InventoryLevel); Shopify.dev | inventoryTransferCreate mutation, Admin GraphQL API (https://shopify.dev/docs/api/admin-graphql/latest/mutations/inventoryTransferCreate); Shopify Community | Can Flow check inventory at two locations and notify me if a transfer is possible? (https://community.shopify.com/t/shopify-flow-can-flow-check-inventory-at-two-locations-and-notify-me-if-a-transfer-is-possible/159942)
- Publisher: Dugong Field Notes, https://blog.dugong.live/ (Dugong, https://dugong.live)

---

Your Austin shop has been sold out of the olive crewneck since the start of the month. Your warehouse has forty of them on a shelf.

Both numbers are sitting in Shopify right now. Nothing in Shopify has ever put them next to each other.

So the transfer that fixes it in ten minutes only happens if somebody goes looking, and nobody goes looking, because there is no screen that makes them.

## The short answer

Shopify stores one quantity for every combination of product and place, and compares those quantities nowhere. The data model says so plainly. An [inventory level](https://shopify.dev/docs/api/admin-graphql/latest/objects/InventoryLevel) is the quantities of an inventory item at a specific location, and what you read off it is the quantity of an inventory item at a specific location, for a quantity name. One item, one location, one number.

That is the whole problem. Every figure you need to spot an imbalance already exists. Nothing native reads two of them together. The closest report, Inventory remaining per product, gives you the days of inventory remaining for each of your product variants, which is per variant and silent about where those units are.

The fix is a nightly job, not a report you remember to open. Work out days of cover for every variant at every location, rank the lanes where one location is starving while another is overstocked, and open a draft transfer before the week's sales are gone.

## Shopify counts per location and compares nowhere

Multi-location stopped being an enterprise feature a while ago, which is why this now bites small stores.

Shopify's [location limits](https://help.shopify.com/en/manual/inventory-and-locations/locations/setup) run Starter at 2 locations, Basic at 10, Grow at 10, Advanced at 10 and Shopify Plus at 200. Locations that you deactivate don't count toward your location limit. If you use apps that physically stock inventory for you, then they're treated as locations, and those do not count either. A store on Basic can run a warehouse, two shops and a consignment partner without noticing it has become a distribution problem.

The data model holds up fine. Read the fields on an inventory level and you get can deactivate, created at, deactivation alert, id, is active, item, location, quantities and updated at. Available, on hand, committed and incoming are not fields at all. They are quantity names you ask for, one location at a time.

So the shape of the data is a grid, and every cell is correct. There is just nothing that reads across a row.

## The report that almost does it

Worth checking yourself before you believe this, because it sounds like something a mature platform would have.

Shopify ships nine default [inventory reports](https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/default-reports/inventory-reports): a month-end snapshot, month-end value, inventory sold daily by product, products by percentage sold, ABC product analysis, products by sell-through rate, inventory remaining per product, inventory adjustment changes and inventory adjustments by count.

One of them is nearly the answer. Inventory remaining per product exists to give an overall sense of how long your tracked inventory is estimated to last, and its table shows the days of inventory remaining for each of your product variants. Days of cover is exactly the right unit. It is also per variant, store wide, with no location in it.

Location appears once in the whole set, and not as stock. It is a dimension for counting adjustments, as in how many adjustments did each staff member make by location last month. There is also a rule worth knowing: only inventory from active locations display in historical reporting data.

Two recent changes make the reports a worse source for this than they were. Since October 1, 2026, inventory reports measure stock by On hand quantity instead of Available quantity, and on hand inventory excludes Incoming units that are a part of a transfer. Pull a report while a pallet is on the road and it undercounts stock you already own. Build your cover figures from the quantity names directly.

[Stocky](https://help.shopify.com/en/manual/sell-in-person/shopify-pos/inventory-management/stocky) is the other place merchants look, and it was never pointed at this question either. It helps by tracking your inventory levels, forecasting the inventory that you need, and suggesting which products you should order. Ordering, not moving. Its only all-locations report returns a single total for all inventory. It also needs a Shopify POS Pro subscription, and Shopify has said the Stocky app will no longer be available after August 31st, 2026, so for a lot of stores the half answer they were using is already gone.

## Stock in the wrong place is not just a stockout

This is the part that changes how much the problem is worth fixing.

Shopify's [order routing](https://help.shopify.com/en/manual/inventory-and-locations/locations/fulfillment) optimizes for one parcel. By default, if any location can fulfill the entire order, then the inventory is taken from that location. And if no location can fulfill the entire order, then the order is split across multiple locations, or the highest-priority location oversells the product.

Read that second sentence again, because it is the real bill. An imbalance does not politely show up as a sold-out badge. It shows up as two boxes on a one-box order, or as an oversell at whichever location sits at the top of your ranking. You pay in freight, in picking time, and in the apology you write a week later.

You can fix the ranking, and you should: if you want to prioritize specific locations to fulfill orders before others, then configure order routing rules to rank your locations. Keep in mind what ranking does. It decides who ships. It does not move a single unit. Most stores have never touched it, which matters because a new location is added to the bottom of your order routing list.

## Flow can finish a transfer and cannot start one

If you build on Shopify Flow, this is the wall, and it is worth knowing exactly where it stands.

Flow has two inventory transfer [triggers](https://help.shopify.com/en/manual/shopify-flow/reference/triggers). Inventory transfer completed starts a workflow when every item in an inventory transfer has been received or rejected at the destination location. Inventory transfer ready to ship starts one when an inventory transfer is marked as ready to ship. Both fire after a human has already decided to move stock. Neither helps you notice that stock should move.

The nearest thing to a sensor is Product variant inventory quantity changed, which starts a workflow when inventory is changed for a specific product variant. That is per variant, and to find out where the change happened you have to walk down to the inventory levels inside the workflow yourself.

On the [action](https://help.shopify.com/en/manual/shopify-flow/reference/actions) side you get Get inventory item data, Get location data and Get product variant data. Useful. None of them creates or moves a transfer. There is no transfer action in Flow at all.

What is left is the Send Admin API request action, which can use most mutations, including those not yet available as actions in Flow, pointed at [inventoryTransferCreate](https://shopify.dev/docs/api/admin-graphql/latest/mutations/inventoryTransferCreate). That mutation creates a draft inventory transfer to move inventory items between Location objects in your store. It needs the write inventory transfers scope, and since the 2026-04 API version the idempotency key is required, which is a gift rather than a chore: it is what stops a retry creating the same transfer twice.

One sizing note before you start. [Get data actions](https://help.shopify.com/en/manual/shopify-flow/reference/actions/get-order-data) return a list of anywhere from 0 and 100 resources. A catalog of any size needs a scheduled job that pages, not a workflow that hopes.

## Asked in 2022, still open

The public record on this one is thin in a way that tells you something.

In October 2022 a merchant asked Shopify's community [whether Flow could check inventory at two locations](https://community.shopify.com/t/shopify-flow-can-flow-check-inventory-at-two-locations-and-notify-me-if-a-transfer-is-possible/159942) and flag a product when a transfer was possible. His own summary of where he got stuck: "I'm particularly struggling with setting up the condition to work correctly."

Three replies arrived over the next three years, all from other merchants. One got the tagging half working and wrote, "What I can seem to do is provide quantities of self populate a transfer." One asked whether the sale was happening in Shopify POS and was never answered. In February 2025 a third merchant arrived with the smallest possible version of the ask: he basically just needed an alert when the warehouse could restock an out of stock shop.

No Shopify employee has posted in it. Four years on, the thread is still the top result for the question, and it still has no answer in it.

Shopify's own current suggestion, on the [transfers help page](https://help.shopify.com/en/manual/inventory-and-locations/inventory-transfers), is to use Sidekick to analyze stock balances and create transfers automatically. That is a real answer and a new one. It is also a conversation you have to start, which means the gap it closes is the one after you already knew to ask.

## What the automation actually has to do

As a Dugong playbook, in plain prose:

```
# trigger
Stock compared across every
location, nightly

# steps
1. Count days of cover per
   location
2. Find the units in the wrong
   place
3. Check the donor can spare
   them
4. Batch one transfer per lane
5. Create a transfer, not an
   adjustment
6. Move the status as the boxes
   move
7. Re-check cover after it
   lands
```

Step one is the measurement everyone skips. Units are not comparable across locations and days of cover are. Six units at a shop selling three a week is two weeks of trading. Six units at a shop selling one a month is half a year of dead money. Divide each location's available quantity by that location's own trailing sales rate for that variant, never by the store-wide rate, or your busiest shop will always look adequately stocked.

Step two turns those numbers into a short list. Pair the location under its cover floor with the location over its ceiling, for the same variant, and rank the pairs by the sales you stand to lose rather than by the size of the pile. A gap on your tenth best seller that moves four a week beats a gap on something that moves four a quarter, however many units are stranded.

Step three is the check that keeps you from solving one gap by creating another. Subtract committed stock before you treat anything as available, make sure the donor stays above its own floor after the move, and skip any variant that already has a transfer in flight. Moving stock twice to close a gap that was already closing is the classic second-week mistake.

Step four is about freight, not software. One transfer per lane per run, meaning per origin and destination pair, with every variant that needs to go that way on it. A transfer per variant is a box per variant, and that is how a sensible rebalance turns into a shipping bill nobody approved.

Step five is where homemade versions go wrong. Two inventory adjustments, one down at the origin and one up at the destination, look identical in the counts and lose everything else: the audit trail, the in-transit state, and any way to tell a move apart from a shrinkage. Create a real transfer. Everything after that comes free.

Step six is the discipline. A [transfer has statuses](https://help.shopify.com/en/manual/inventory-and-locations/inventory-transfers/creating-and-processing-transfers) and they mean things. In draft the inventory isn't committed. Marked ready to ship, inventory is committed at the origin location. Marked in transit, inventory is marked as incoming and can be received at the destination location. Marked transferred, inventory is automatically received and made available at the destination location. Ready to ship is optional, which is why stores skip it, and skipping it is exactly how the origin storefront keeps selling units that are already promised to another shop.

Step seven is the feedback loop that makes the whole thing honest. Measure cover at the destination again a week after it lands. If it is still under the floor, placement was never the problem and you are short, which is a buying decision and a different playbook. One more thing to watch: transferring inventory to a location records quantity at the destination but doesn't activate the product there, so a first-time lane can arrive and still not be sellable.

## Do this before you close the laptop

Three things, about twenty minutes, nothing to install.

Open Products, then Inventory, and filter to one location. Export it. Do the same for your second location. Put the two columns side by side in a spreadsheet and count the rows with a zero in one column and double digits in the other. That count is the thing no report has been telling you.

Next, take your single best seller and work out its weekly sales at each location separately, then divide the units sitting there by that number. Most merchants doing this for the first time find at least one location holding six months of cover on something another location is out of.

Last, open your order routing rules and look at the ranking. If you have added a location in the last year it went to the bottom of that list and has probably been there ever since, which means the newest place you stock goods is the last place Shopify picks from.

> **◆ READING** Two companion pieces if this one landed: [the order that ships from the wrong warehouse](https://blog.dugong.live/how-to-route-shopify-orders-to-the-right-warehouse.html), on which location gets picked once the stock is in the right place, and [the transfers that never get received](https://blog.dugong.live/how-to-catch-shopify-inventory-transfers-that-never-get-received.html), on what happens to the units after you send them.

If you run stock across more than one location and have a version of this story, the shop that was empty for a month, the pallet nobody remembered, the oversell at your top-ranked location, the inbox is open: `field-notes@dugong.live`. We are collecting case studies for the next issue.

---

## Common questions

### Does Shopify tell you when stock is at the wrong location?

No. Shopify tracks a quantity for every combination of inventory item and location, and compares locations nowhere. The data model makes this plain: an inventory level is described as the quantities of an inventory item at a specific location, and its quantities field returns the quantity of an inventory item at a specific location, for a quantity name. One item, one location, one number. Available, on hand, committed and incoming are not separate fields on that object either, they are quantity names you ask for. So every figure you need to spot an imbalance is one API call away, and nothing in the admin reads two of them together. The nearest native report, Inventory remaining per product, gives the days of inventory remaining for each of your product variants, which is per variant with no location split. A variant can look perfectly healthy store wide while one of your shops has been empty for a month.

Permalink: https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html#faq-1

### How do you transfer inventory between locations on Shopify?

You create an inventory transfer, which Shopify describes as a way to move and track inventory between your store locations. A new transfer is saved as a draft, and in draft the inventory isn't committed, so nothing has moved yet. You then walk it through statuses. Marked as ready to ship, inventory is committed at the origin location. Marked as in transit, inventory is marked as incoming and can be received at the destination location. Marked as transferred, inventory is automatically received and made available at the destination location. Cancel it and your committed items are made Available at the origin location. Ready to ship is optional, which is why so many stores skip it and lose the one status that tells the storefront those units are already promised elsewhere. Note too that transferring inventory to a location records quantity at the destination but doesn't activate the product there.

Permalink: https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html#faq-2

### Can Shopify Flow create an inventory transfer?

Not with a built-in action. Flow has two inventory transfer triggers and neither one starts anything: Inventory transfer completed fires when every item in an inventory transfer has been received or rejected at the destination location, and Inventory transfer ready to ship fires when an inventory transfer is marked as ready to ship. Both of those are reactions to a decision a person already made. On the action side you get Get inventory item data, Get location data and Get product variant data, and nothing that creates or moves a transfer. The one route out is the Send Admin API request action, which can use most mutations, including those not yet available as actions in Flow, pointed at inventoryTransferCreate. Two limits to plan around. Every Get data action returns a list of anywhere from 0 and 100 resources, so a wide catalog needs paging or a scheduled job instead. And since the 2026-04 API version the idempotency key is required on that mutation, so a retry does not quietly create the same transfer twice.

Permalink: https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html#faq-3

### How many locations can a Shopify store have?

The limit is per plan, and the numbers are higher than most merchants assume. Shopify's help center lists Starter at 2 locations, Basic at 10, Grow at 10, Advanced at 10 and Shopify Plus at 200. Locations that you deactivate don't count toward your location limit, and if you use apps that physically stock inventory for you, then they're treated as locations, though those don't count toward your limit either. Two practical consequences. Multi-location is not a Plus feature any more, so the imbalance problem now reaches stores running a warehouse and two shops on Basic. And when you add a location, your new location is added to the bottom of your order routing list, which means the newest place you stock goods is the last place Shopify will pick from unless you go and rank it.

Permalink: https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html#faq-4

### What happens to inventory while a Shopify transfer is in transit?

It belongs to neither location in the way you would want. Once a transfer is marked as in transit the units are incoming at the destination and can be received there, and incoming stock is not available to sell. That matters for reporting as well as for the storefront, because on hand inventory excludes Incoming units that are a part of a transfer. Since October 1, 2026, inventory reports measure stock by On hand quantity instead of Available quantity, so a report pulled while a pallet is on the road undercounts the stock you actually own. Build your cover figures from the quantity names directly rather than from a report if you can, and treat in transit units as owned but unsellable. The practical rule: never start a second transfer for a variant that already has one in flight, or you will move stock twice to solve a gap that was already closing.

Permalink: https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html#faq-5

### Why does Shopify fulfill from a location that has no stock?

Because order routing optimizes for one parcel, not for the shelf. Shopify's own description is clear: by default, if any location can fulfill the entire order, then the inventory is taken from that location. When nothing can, the order is split across multiple locations, or the highest-priority location oversells the product. So an imbalance does not simply cause a stockout, it quietly buys you split shipments and oversells. You pay for two boxes on a one-box order, or you promise units your top-ranked location does not have. You can change the ranking, and should: if you want to prioritize specific locations to fulfill orders before others, then configure order routing rules to rank your locations. Ranking decides who ships. It does not move a single unit, which is why rebalancing is a separate job.

Permalink: https://blog.dugong.live/how-to-rebalance-shopify-inventory-between-locations.html#faq-6

---

## Read next

- [The order that ships from the wrong warehouse](https://blog.dugong.live/how-to-route-shopify-orders-to-the-right-warehouse.html): Shopify picks a location by straight-line distance and never reads a shipping rate. The AI playbook that routes each order on landed cost, cutoff, and backlog.
- [How to catch Shopify inventory transfers that never get received](https://blog.dugong.live/how-to-catch-shopify-inventory-transfers-that-never-get-received.html): Stock in an unreceived Shopify transfer counts as incoming, not available, so your storefront says sold out while the boxes sit in the back. The AI playbook that catches the stalled ones.
- [The last unit both your stores just sold](https://blog.dugong.live/how-to-sync-inventory-between-two-shopify-stores.html): Two Shopify stores cannot share a shelf: no native sync, drifting counts, the same last unit sold twice. The AI playbook that ends the double-sell for good.
