# How to get freight and duties from a Shopify purchase order into your cost per item

> Shopify will let you record the freight and the duty on the shipment. It will not put either one into the single cost field that every margin report on your store actually reads.

- Canonical: https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html
- Author: Priya Singh (https://blog.dugong.live/priya-singh.html)
- Published: 2026-12-16
- Section: Research
- Word count: 3112
- Dispatch: Nº 162 · Research · 11 min read
- Full headline on page: How to get freight and duties from a Shopify purchase order *into your cost per item*
- Keywords: shopify landed cost per unit, shopify cost per item freight duties, shopify purchase order cost adjustments, shopify weighted average cost, stocky average unit cost replacement, shopify cogs landed cost, update cost per item shopify api, shopify inventory value freight, shopify duty allocation, landed cost automation
- Entities: Shopify (https://www.wikidata.org/wiki/Q7501150); Purchase order (https://www.wikidata.org/wiki/Q643327); Gross margin (https://www.wikidata.org/wiki/Q11157999); Inventory (https://www.wikidata.org/wiki/Q815410)
- Section anchors: The short answer (https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#h-the-short-answer); Shopify collects the landed cost and leaves it on the shipment (https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#h-shopify-collects-the-landed-cost-and-leaves-it-on-the-shipment); One field per variant, read once, and then frozen (https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#h-one-field-per-variant-read-once-and-then-frozen); Stocky did this, and Stocky has been gone since August (https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#h-stocky-did-this-and-stocky-has-been-gone-since-august); So somebody in your business is doing the allocation by hand (https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#h-so-somebody-in-your-business-is-doing-the-allocation-by-hand); Flow can read the cost and has no way to write it (https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#h-flow-can-read-the-cost-and-has-no-way-to-write-it); The playbook worth building this week (https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#h-the-playbook-worth-building-this-week); Where AI earns its place (https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#h-where-ai-earns-its-place); Three checks before your next delivery lands (https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#h-three-checks-before-your-next-delivery-lands); Common questions (https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#faq-heading); Read next (https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#related-heading)
- Sources: Shopify Help Center | Add cost per item to products (https://help.shopify.com/en/manual/products/details/product-pricing/cost-per-item); Shopify Help Center | Profit reports (https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/default-reports/profit-reports); Shopify Help Center | Creating and managing purchase orders (https://help.shopify.com/en/manual/inventory-and-locations/purchase-orders/creating-purchase-orders); Shopify Help Center | Receiving inventory from a purchase order (https://help.shopify.com/en/manual/inventory-and-locations/purchase-orders/creating-inventory-transfers); Shopify Help Center | Stocky (https://help.shopify.com/en/manual/sell-in-person/shopify-pos/inventory-management/stocky); Shopify Help Center | Average unit cost in Stocky (https://help.shopify.com/en/manual/sell-in-person/shopify-pos/inventory-management/stocky/reporting/average-unit-cost); Shopify Help Center | Bulk editing (https://help.shopify.com/en/manual/shopify-admin/productivity-tools/bulk-editing); Shopify Help Center | Using CSV files to import and export products (https://help.shopify.com/en/manual/products/import-export/using-csv); Shopify Help Center | Actions in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/actions); Shopify.dev | InventoryItem object, Admin GraphQL API (https://shopify.dev/docs/api/admin-graphql/latest/objects/InventoryItem); Shopify.dev | inventoryItemUpdate mutation, Admin GraphQL API (https://shopify.dev/docs/api/admin-graphql/latest/mutations/inventoryItemUpdate); Shopify.dev | InventoryShipment object, Admin GraphQL API (https://shopify.dev/docs/api/admin-graphql/latest/objects/InventoryShipment); Shopify Community | Feature request, landed cost field in purchase order receiving workflow (https://community.shopify.com/t/feature-request-landed-cost-field-in-purchase-order-receiving-workflow/650480); Shopify Community | How are you handling landed cost per unit once Stocky is gone? (https://community.shopify.com/t/how-are-you-handling-landed-cost-per-unit-once-stocky-is-gone/661708); Shopify Community | Does Shopify track average inventory cost, WAC, somewhere? (https://community.shopify.com/t/does-shopify-track-average-inventory-cost-wac-somewhere/408827); Shopify Community | Removing Stocky is a material retail operations risk (https://community.shopify.com/t/removing-stocky-is-a-material-retail-operations-risk/589102); Shopify Community | Cost on Orders API (https://community.shopify.com/t/cost-on-orders-api/1610)
- Publisher: Dugong Field Notes, https://blog.dugong.live/ (Dugong, https://dugong.live)

---

The container lands. You receive the purchase order in Shopify, accept 400 units, and add the freight invoice and the customs broker's bill as cost adjustments on the shipment. Shopify totals them for you and shows the agreed cost next to what the goods actually cost to land. You have done the work. It took eleven minutes and the numbers are right.

Then you sell one of those units, and your margin report prices it at the number somebody typed into Cost per item last February.

Nothing broke. The freight is sitting on the shipment where you put it, the duty is on the line below it, and neither one has any route into the single field that every profit report on your store reads. You are the route. Nobody told you that, because until the end of August the app that did it for you was Shopify's own.

## The short answer

Shopify now captures landed cost and does not apply it. Receiving happens on an inventory transfer, where shipping, customs duties and other fees go on as cost adjustments per shipment, and a Cost summary compares the agreed purchase order cost with what the goods actually cost to receive. Nothing in the receiving flow updates `Cost per item`, the one value per variant that margin reporting runs on.

That field is also final at the moment of sale. The help center is unambiguous: the cost per item is recorded on an order when the order is created, and if you change the cost later, the new cost is not applied to orders that were created before the change. So a stale cost is not a number you can correct. Every order that went out against it keeps it, and your history of that month is wrong in a way no backfill reaches.

Shopify used to close this itself. Stocky kept a weighted average unit cost, recalculated on every purchase order receipt, and with automatic unit cost syncing turned on it wrote that average into Cost per item in the admin. Stocky has been unavailable since 31 August 2026. What replaces it is either a spreadsheet, an app, or a layer of your own that reads each receipt, allocates the charges, averages against the stock already on the shelf, and writes one honest number to one field.

## Shopify collects the landed cost and leaves it on the shipment

Start with what the admin genuinely does, because it is more than most merchants expect. A purchase order carries a supplier, a destination, payment terms and a cost summary, and each line takes a quantity, an optional supplier SKU, an optional cost and a tax percentage. If the supplier bills in another currency, the summary shows a converted total alongside the original.

Receiving does not happen on the purchase order. It happens on the inventory transfer linked to it, where you accept, reject or cancel each line and receive shipments one at a time as they turn up. Shipping, customs duties and other fees are entered there as cost adjustments against an individual shipment, and the transfer's own cost summary totals them so you can set the cost you agreed to against the cost of actually getting the goods onto the shelf.

Read that again and notice what it is: a landed cost calculation. Shopify asks for the freight, asks for the duty, and does the addition. The help page then says nothing at all about per-item product cost, because the arithmetic stops at the shipment total. How the adjustment divides across the lines is not stated, and whether it touches a unit cost is not stated, for the sufficient reason that it does not.

The API agrees with that reading. `InventoryShipment` exposes a barcode, the three shipment dates, a status, tracking, its line items, and five counts: accepted, cancelled, received, rejected and line item total quantity. There is no cost field on it of any kind. So the charges you type into the admin are not only unapplied, they are not readable back out by an integration that wanted to apply them for you.

## One field per variant, read once, and then frozen

Cost per item sits in the Price section of a product, and the help page is careful to say that a product with variants needs a cost on each variant. One number, per variant, with nothing behind it. In the GraphQL Admin API it is `unitCost` on `InventoryItem`, a single `MoneyV2` in the shop's currency, with no history, no per-location value and no per-receipt value anywhere on the object.

The timing is what makes a stale number expensive rather than merely untidy. Shopify writes the cost onto the order when the order is created, and says plainly that a later change is not applied to orders created before it. Your February cost is welded into every order placed between February and the day you notice. Fixing the field fixes the future and leaves the past exactly as wrong as it was.

Then the recorded cost goes where you cannot follow it. Shopify's profit reports use it, and only for the variants that had a cost at the time they sold, so an order with a blank cost is left out of the report rather than shown at zero margin. The reports have the number. The Order API does not. A developer asked for it in October 2018 and was told the item cost is only stored at an inventory item level; in November 2022 Shopify's developer support said that at this time they are limited to the `InventoryItem.unitCost` field; merchants were still asking in August 2024.

An app partner put the consequence on that thread in 2022 and it has not aged: `unitCost` is the current cost only, merchants change costs over time, and when a product is deleted the line item's variant comes back null, so the cost the order was actually priced at is gone. Shopify is holding a historic cost for every line item you have ever shipped, showing it to you in a report, and handing out only today's number through the interface your systems use.

## Stocky did this, and Stocky has been gone since August

This is the part that explains why the gap feels new. It is not new, it is newly unstaffed. Stocky recalculated an average unit cost every time a purchase order was received, weighting the stock already on hand against the stock arriving, with two documented exceptions: if current stock was negative the average became the landed cost of the received stock, and if a negative received quantity pushed total stock below zero the average did not move.

And it wrote the answer back. With automatic unit cost syncing enabled, the average unit cost overwrote Cost per item in the Shopify admin, an overwrite the help page warns cannot be undone. The averages themselves, it also says, do not display in Shopify. So the one tool that solved this kept its working out somewhere the admin never showed you, which is exactly why so few merchants knew the dependency existed until it ended.

The help center now says the Stocky app is no longer available after 31 August 2026 and points merchants at Shopify's inventory management features. The long community thread on the removal is a fair record of how that landed: an open letter in February naming the loss of average-cost workflows and quoting replacement tooling at roughly 350 to 1,000 dollars a month, a store with more than 1,200 products and over 50 suppliers objecting to paying for something that came with the plan, old purchase orders that do not migrate, suppliers that cannot be exported at all, and Shopify's own feature comparison listing stock counts as not available yet.

A merchant in that thread asked the question nobody had a clean answer to: whether vendor and price data lives in Shopify's own Cost per item and Vendor fields or only inside Stocky. For average unit cost, the answer is that the average lived in Stocky, the result lived in Shopify, and the thing that joined them was a sync switch that no longer exists.

## So somebody in your business is doing the allocation by hand

Ask the forum what people actually do and the answer is a spreadsheet, kept monthly, with a weighted average pushed into Shopify when a margin report is needed. One merchant tested the platform for average costing in 2025 and concluded Shopify is not doing any kind of average costing that they could tell. Another put it as the platform storing only the last known cost per item, per variant. A third, in August 2026, called Cost per item one editable field with no memory, and noted that Stocky's average went with Stocky.

The allocation decisions in that thread are the real work, and they are not arbitrary. Freight and duty are usually spread by value, on the argument that customs assesses duty on the value of the goods in the first place. Weight is the better basis for a dense or heavy shipment, unit count for a carton of near identical items, and a mixed container may need a different basis for each charge. Discounts are not spread by weight at all.

Late charges are where most stores go wrong, because the broker's invoice arrives weeks after the stock. The consensus is to estimate at receipt, true up when the real invoice lands, and push the variance into the units still on hand rather than restating what has already sold. That is not accounting squeamishness, it is the only option Shopify leaves you: the sold units are carrying a cost you cannot edit.

Then the small things that decide whether your total reconciles. Convert the freight to whole cents before allocating and put the leftover cents on the largest lines, so the sum matches the invoice. Record the duty rate you used, the date you read it and the country of origin, because published tariff schedules carry headings that are suspended or expired and still listed. Treat a deposit, a balance payment and a credit as separate entries against one purchase order rather than a paid flag on the order row.

## Flow can read the cost and has no way to write it

Flow gets closer than you would guess and stops one step short. `Get inventory item data` is in the action list, so a workflow can read the unit cost of a variant and make a decision about it. Scan the rest of that list for anything that sets a cost and there is nothing: you can update a product's status, its metafields, a variant's metafields, tags, collections and notes. Cost is not in the set.

Which leaves two honest options inside Shopify. Store your real landed cost in a variant metafield, which Flow can write, and accept that no Shopify report will ever read it. Or use `Send Admin API request` as the escape hatch and call `inventoryItemUpdate`, which takes an inventory item id and an input that includes cost, and needs the `write_inventory` scope plus a user with permission to update inventory items.

The second is the right one and it is not a Flow workflow any more, it is software. Something has to receive the shipment, read the invoice, choose an allocation basis per charge, weight the new units against the ones already on the shelf, round to cents that reconcile, call the mutation once per variant, and keep a dated record of what it wrote and why. Flow has no loop over a receipt's lines with arithmetic in the middle, and no memory between runs to average against.

The manual fallbacks are real and worth naming, because for a store receiving two purchase orders a month they are enough. The bulk editor opens products in a table and edits them together. The product CSV carries a Cost per item column, described as what it costs you to make or acquire the product or variant, with the one rule that you write the monetary value without a currency symbol. Both of those are a person typing numbers a model already worked out, which is fine until the week there are four containers.

## The playbook worth building this week

Seven steps. The first three turn a pile of invoices into one number per variant, the middle two put that number where Shopify will actually read it and keep the history Shopify will not, and the last two handle the invoice that arrives late and the margin that moved while you were not looking.

```
# trigger
On every purchase order
received into stock

# steps
1. Capture every charge
   before the stock moves
2. Allocate each charge
   on the basis that fits it
3. Average against the units
   already on the shelf
4. Write one number to
   the one field reports read
5. Record the receipt
   your own ledger will keep
6. True up the late invoice
   into unsold units
7. Watch the margins that
   moved without a price change
```

**Capture every charge before the stock moves.** Pull the supplier invoice, the freight bill, the broker's entry and any currency difference into one record keyed to the purchase order, on the day the shipment is received. Anything missing at this point is estimated and flagged as estimated rather than quietly left out of the cost.

**Allocate each charge on the basis that fits it.** Freight and duty by value for a mixed shipment, by weight when the goods are dense or heavy, by unit count when the carton holds near identical items. One basis per charge, not one basis per shipment, and never spread a supplier discount by weight.

**Average against the units already on the shelf.** Weight the arriving units and their landed cost against the stock on hand and its existing cost, the way Stocky did on every receipt. The answer is one number per variant, and it changes with each delivery rather than being overwritten by the newest price.

**Write one number to the one field reports read.** Call inventoryItemUpdate with the variant's inventory item id and the new cost, under the write_inventory scope. Writing to a metafield instead keeps the number tidy and keeps it out of every profit report Shopify offers, which is the opposite of the point.

**Record the receipt your own ledger will keep.** Shopify keeps no cost history, so keep it yourself: date, quantity, invoice cost, each allocated charge, the basis used, the duty rate with the date you read it and the country of origin, and the resulting average. This is the record an auditor and your accountant both ask for and the admin cannot produce.

**True up the late invoice into unsold units.** When the broker bills three weeks later, push the variance into the units still on hand rather than restating the ones that have sold. Orders already created carry a cost Shopify will not let you change, so the correction has to land where it still can.

**Watch the margins that moved without a price change.** A product whose cost rose eleven percent and whose price did not is the output of this whole exercise. Surface it the week it happens, with the supplier and the receipt behind it, instead of finding it in a quarterly review of a quarter you cannot reprice.

## Where AI earns its place

Most of this is plumbing and should be written once. Read the transfer, call the mutation, keep the ledger, raise the alert. A model is not required to multiply a freight bill by a line's share of the value.

The first judgment is reading the paperwork. A freight invoice is a PDF, a broker's entry is a different PDF, and the supplier's own invoice numbers its lines in an order that matches neither. Matching those three documents to the purchase order and to each other, when the SKUs are abbreviated and a line has been short shipped, is exactly the work that defeated the spreadsheet and does not defeat a model that can read all three and show which line it matched to what.

The second is choosing the basis. The forum consensus is a set of rules of thumb, not a formula, and the right answer depends on what is in the container: a pallet of identical mugs beside four crates of furniture needs value for the duty and weight for the freight, and a human who knows that will still pick one basis for the whole shipment because it is faster. A per charge decision with the reasoning written down is cheap to make automatically and expensive to make by hand every month.

The third is knowing which cost change matters. Most receipts move a cost by a fraction of a percent and need no one's attention. Some move it enough to turn a product unprofitable at its current price, and the gap between those two cases is the entire value of the alert. A fixed percentage threshold gets it wrong in both directions, because eleven percent on a loss leader and eleven percent on your best margin are not the same event.

Two limits to build in from the start. Never overwrite a cost without writing what it was, what it became and which receipt moved it, because Shopify's own field has no memory and the overwrite is final. And never estimate a charge into a cost without marking it as an estimate, since a number that looks the same as a confirmed one is how a provisional margin turns into a reported one.

## Three checks before your next delivery lands

Half an hour, no apps, and you will know the size of this.

Take your last received purchase order and add up the freight, duty and fees you recorded on the transfer. Divide by the units received. Compare that figure with the Cost per item sitting on those variants right now. The difference, times everything you have sold since, is the margin you have been reporting and have not been making.

Then export your products to CSV and sort on the Cost per item column against your last supplier invoice. You are looking for two things: costs that are obviously the supplier's price with no freight in them, and costs that have not changed since before your last price increase from that supplier.

Last, find out what happened to your average unit cost. If you were a Stocky store, the number now in Cost per item is whatever the sync last wrote before 31 August, and every receipt since has been priced at it. If you were not, ask whoever updates those costs how they decide the number. The answer is usually a spreadsheet one person maintains, which is a single point of failure wearing a filename.

> **◆ READING** Two companion pieces if this one landed: [the products with no cost per item](https://blog.dugong.live/how-to-find-shopify-products-with-no-cost-per-item.html) on the blanks that drop a sale out of the profit report entirely, and [the stock count that explains the variance](https://blog.dugong.live/how-to-run-a-shopify-stock-count-that-explains-the-variance.html) on the other number the admin overwrites with no undo and no export.

If you have a version of this story, the broker invoice that turned up five weeks after the stock, the average unit cost that left with Stocky, the one spreadsheet everybody's margins depend on, the inbox is open: `field-notes@dugong.live`. We are collecting case studies for the next issue.

---

## Common questions

### Does receiving a purchase order in Shopify update the product's cost per item?

No. Receiving happens on the inventory transfer linked to the purchase order, where you accept, reject or cancel quantities and add shipping, customs duties and other fees as cost adjustments against an individual shipment. The transfer's cost summary totals those so you can compare the agreed purchase order cost with what the goods cost to receive, and that is where the calculation ends. The help page never says per-item product cost is updated, and the API agrees: InventoryShipment carries a barcode, dates, status, tracking, line items and five quantity counts, with no cost field at all. Cost per item stays whatever it was until something writes to it.

Permalink: https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#faq-1

### Why is my Shopify margin wrong after a price increase from my supplier?

Because the cost on the order is fixed when the order is created. The help center states that the cost per item is recorded on an order when the order is created and that changing the cost afterwards does not apply the new cost to orders created before the change. If your supplier raised prices in February and nobody updated the field until June, four months of orders are carrying the old cost permanently and your reported margin for those months is overstated. Updating the field now corrects every order from now on and nothing before it.

Permalink: https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#faq-2

### Does Shopify calculate a weighted average cost?

Not natively. Cost per item is a single editable value per variant with no history behind it, and merchants testing the platform have reported plainly that Shopify does no average costing and stores only the last known cost per item, per variant. The weighted average used to exist in Stocky, which recalculated an average unit cost on each purchase order receipt and, with automatic unit cost syncing enabled, overwrote Cost per item in the admin with it, an overwrite the documentation says cannot be undone. Stocky has been unavailable since 31 August 2026, so the average now has to be computed outside Shopify and written in.

Permalink: https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#faq-3

### How do I allocate freight and duty across the items in one shipment?

Choose a basis per charge rather than one for the whole shipment. Value is the usual basis for freight and duty, on the reasoning that customs assesses duty on the value of the goods; weight suits a dense or heavy consignment and unit count a carton of near identical items, and a mixed container often needs different bases for different charges. Supplier discounts are not allocated by weight. Convert each charge to whole cents before allocating and assign the leftover cents to the largest lines so the total reconciles to the invoice, and record the duty rate you used with the date you read it and the country of origin, because published tariff headings can be suspended or expired and still listed.

Permalink: https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#faq-4

### Can Shopify Flow update cost per item?

No. Flow can read it, through the Get inventory item data action, and there is no action in the list that sets a product or variant cost. You can write your landed cost into a variant metafield, which Flow does support, but no Shopify profit report reads a metafield. The one route that reaches the real field is Send Admin API request calling inventoryItemUpdate, which takes an inventory item id and an input including cost and requires the write_inventory scope. That is an API integration rather than a workflow, because the allocation and the weighted average both need arithmetic across a receipt's lines and a memory of what the cost was before.

Permalink: https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#faq-5

### What should replace Stocky's average unit cost?

Something that performs the same four steps on every receipt: capture the invoice and the charges, allocate each charge on a basis that suits it, weight the arriving units against the stock already on hand, and write the result to Cost per item through inventoryItemUpdate. The step Stocky never gave you is the one worth adding now, which is a dated record of each receipt and the cost it produced, since Shopify keeps no cost history and Stocky's own averages, by its documentation, did not display in Shopify either. For a store taking two deliveries a month a spreadsheet plus the product CSV genuinely works; the bulk editor and the CSV's Cost per item column both accept the numbers. It stops working at the point where a late broker invoice has to be trued up into unsold units while three more containers are in transit.

Permalink: https://blog.dugong.live/how-to-get-landed-cost-into-shopify-cost-per-item.html#faq-6

---

## Read next

- [How to find Shopify products with no cost per item before your profit report lies](https://blog.dugong.live/how-to-find-shopify-products-with-no-cost-per-item.html): Shopify leaves orders with no cost per item out of the profit reports altogether, and there is no filter for the blanks. The AI playbook that keeps cost complete.
- [How to stop reordering Shopify stock you already have on order](https://blog.dugong.live/how-to-stop-reordering-shopify-stock-you-already-have-on-order.html): Incoming counts units in transit, so a purchase order your supplier has not shipped reads as zero and the report tells you to buy it twice. The AI playbook that tracks what is really on order.
- [How to run a Shopify stock count that explains the variance](https://blog.dugong.live/how-to-run-a-shopify-stock-count-that-explains-the-variance.html): Approve a Shopify stock count and the variance is gone: no undo, no export, no cause. The AI playbook that explains the gap before you write it off.
