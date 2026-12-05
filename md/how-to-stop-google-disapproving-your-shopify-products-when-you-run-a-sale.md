# How to stop Google disapproving your Shopify products when you run a sale

> The sale went live at midnight. By nine the ads have stopped on a third of the catalog, Shopify says everything is fine, and the only trace is a column in Merchant Center nobody opens.

- Canonical: https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html
- Author: Priya Singh (https://blog.dugong.live/priya-singh.html)
- Published: 2026-11-26
- Section: Research
- Word count: 2783
- Dispatch: Nº 151 · Research · 10 min read
- Full headline on page: How to stop Google *disapproving your Shopify products* when you run a sale
- Keywords: shopify google merchant center price mismatch, mismatched value page crawl price, shopify products disapproved google, google merchant center availability mismatch shopify, shopify google shopping feed errors, preemptive item disapproval, shopify structured data wrong price, google shopping ads stopped after sale, shopify variant price disapproved
- Entities: Shopify (https://www.wikidata.org/wiki/Q7501150); Google Ads (https://www.wikidata.org/wiki/Q271982); Price (https://www.wikidata.org/wiki/Q160151); Business process automation (https://www.wikidata.org/wiki/Q5001911)
- Section anchors: The short answer (https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#h-the-short-answer); Google reads your page, not just your feed (https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#h-google-reads-your-page-not-just-your-feed); A sale is the worst possible time for this (https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#h-a-sale-is-the-worst-possible-time-for-this); The price mismatch is usually your tax setting (https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#h-the-price-mismatch-is-usually-your-tax-setting); The variant mismatch is your theme (https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#h-the-variant-mismatch-is-your-theme); The availability mismatch is Shopify's own filter (https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#h-the-availability-mismatch-is-shopifys-own-filter); What a disapproved week costs (https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#h-what-a-disapproved-week-costs); Flow cannot see the feed at all (https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#h-flow-cannot-see-the-feed-at-all); What the automation actually has to do (https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#h-what-the-automation-actually-has-to-do); Do this before you close the laptop (https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#h-do-this-before-you-close-the-laptop); Common questions (https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#faq-heading); Read next (https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#related-heading)
- Sources: Google Merchant Center Help | Set up structured data for Merchant Center (https://support.google.com/merchants/answer/7331077?hl=en); Google Merchant Center Help | Allow Merchant Center to update product information automatically (https://support.google.com/merchants/answer/12157888?hl=en); Google Merchant Center Help | Fixing Merchant Center disapprovals for product data quality violations (https://support.google.com/merchants/answer/13693497?hl=en); Shopify Help Center | Google product disapprovals and warnings (https://help.shopify.com/en/manual/online-sales-channels/marketplaces/google/getting-setup/product-disapprovals-warnings); Shopify Help Center | Google & YouTube requirements (https://help.shopify.com/en/manual/online-sales-channels/marketplaces/google/requirements); Shopify Help Center | Syncing products with Google & YouTube (https://help.shopify.com/en/manual/online-sales-channels/marketplaces/google/getting-setup/syncing-products); Shopify.dev | structured_data filter, Liquid reference (https://shopify.dev/docs/api/liquid/filters/structured_data); Shopify Help Center | Triggers in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/triggers); Shopify Community | How to fix Google Shop Mismatched value (page crawl) [price]? (https://community.shopify.com/t/how-to-fix-google-shop-mismatched-value-page-crawl-price/76637); Shopify Community | Tax issue Google Shopping and Shopify causing mismatched value (page crawl) [price] (https://community.shopify.com/t/tax-issue-google-shopping-and-shopify-causing-mismatched-value-page-crawl-price/60180); Shopify Community | Mismatched value (page crawl) [availability] (https://community.shopify.com/t/mismatched-value-page-crawl-availability/249684); Shopify Community | Inaccurate availability status, Google Merchant Center (https://community.shopify.com/t/inaccurate-availability-status-google-merchant-center/176866); Shopify Community | Google Merchant Center variants, disapproved products (https://community.shopify.com/t/google-merchant-center-variants-disapproved-products/220525)
- Publisher: Dugong Field Notes, https://blog.dugong.live/ (Dugong, https://dugong.live)

---

The sale went live at midnight. By nine the next morning the ads have stopped spending on about a third of the catalog.

Shopify says everything is fine. The products are published, in stock, priced the way you meant, and selling normally to anyone who lands on the page.

The only trace is in Google Merchant Center, in a column nobody on your team opens, and it reads Mismatched value (page crawl) [price].

## The short answer

Google does not take your feed at its word. It crawls the product page, reads the price and availability out of the markup, and compares them with what you sent. When the two disagree, the product stops showing.

Most of the time Google quietly corrects the feed to the page. But for products with frequent price or availability value changes, for example more than once per day, Google's own documentation says the product may be disapproved instead of updated. A sale is exactly that.

Shopify has no trigger, no report and no alert for any of it, and recovery is slow because fixing the data does not trigger a re-review. So the automation worth building watches the page and the feed for disagreement before the crawler finds it.

## Google reads your page, not just your feed

This is the part most merchants have never been told, and everything else follows from it.

Shopify's side is thin on purpose. The [Google and YouTube channel](https://help.shopify.com/en/manual/online-sales-channels/marketplaces/google/getting-setup/syncing-products) automatically syncs your products and relevant information, and the channel is managed by Google. No sync interval is documented anywhere. What is documented is the warning: changing a product's information in Shopify can cause successfully synced products to have errors and warnings.

Google's side is specific. Its [structured data documentation](https://support.google.com/merchants/answer/7331077?hl=en) says that specifying the following schema.org values is required for automatic item updates: price, priceCurrency, availability and condition. Then it lists the conditions under which the crawl can be matched to your feed at all, and a Shopify store usually breaks one of them.

There has to be a single offer on the landing page, or every offer has to carry a SKU or GTIN matching the feed's ID or GTIN attribute. The markup must be present in the HTML returned from the web server, and can't be generated with JavaScript after the page has loaded. And the landing page content, including pricing, must not dynamically change based on user information such as IP address or browser type.

Then the line that decides whether you have a problem: if at least one of these conditions isn't met, the products on your landing page won't match your product data.

When they do match, Google is helpful about it. Its [automations](https://support.google.com/merchants/answer/12157888?hl=en) use your landing page data to update your product data, so a feed price of 4 against a page price of 3 just becomes 3 in your ads and free listings. The stated aim is eliminating mismatches in your product pricing, availability, and condition. Silent, free, and working for most stores most of the time.

## A sale is the worst possible time for this

The same page carries the exception, and it is written as if someone had a flash sale in mind.

For products with frequent price or availability value changes, for example more than once per day, the product may be disapproved instead of updated if we detect a mismatch. Google may also stop updates if the total number of detected mismatches becomes too large, and does not say what too large is. Where a page shows multiple strikethrough prices, the advice is that you shouldn't enable automatic updates for price in this case, which removes the safety net entirely.

Now count the changes on a real sale weekend. Prices flip at midnight. Two are wrong and get corrected at nine. The offer gets extended at four, so the end date moves. That is three price events in a day across a whole collection, and the mechanism that was covering for you is the mechanism that pulls the products.

What makes it expensive is the recovery. Shopify's [disapprovals page](https://help.shopify.com/en/manual/online-sales-channels/marketplaces/google/getting-setup/product-disapprovals-warnings) says plainly that fixing issues doesn't automatically trigger a re-review, and that review requests can take up to seven days. Google puts the same queue at 3 to 7 business days and adds a cool down period after an unsuccessful review without saying how long. Shopify's [requirements page](https://help.shopify.com/en/manual/online-sales-channels/marketplaces/google/requirements) notes separately that Google reviews new products within 3-5 business days after initial sync.

So a two day sale can cost you a week of listings, and the clock does not start when you fix the data. It starts when somebody remembers to ask for the review.

## The price mismatch is usually your tax setting

If you sell across borders, start here, because this one is a setting rather than a bug.

In August 2021 a merchant opened a thread with a feed price of 149.00 EUR against a page price of 123.14 EUR and named the cause in the first post: the store setting that [includes or excludes tax based on the customer's country](https://community.shopify.com/t/tax-issue-google-shopping-and-shopify-causing-mismatched-value-page-crawl-price/60180). Google crawls from somewhere, that somewhere gets a tax treatment, and the number on the page is no longer the number in the feed.

The two rules that came out of that thread are worth pinning up. IP based price modification is not allowed if you want to use Google Shopping. And every product you list on Google must be tax inclusive. Google's own wording is the same rule from the other direction: pricing must not dynamically change based on user information such as IP address or browser type.

The currency parameter is the same problem wearing a different hat. One merchant found Google crawling their page with a currency parameter appended, which selected a different country's tax exclusive price. A tax override on a single country fixed it for them. Another merchant tried it and reported, plainly, that it did not work for them, because Google was crawling their pages with a different currency and still getting prices without tax.

Every workaround in that thread costs something. Turning off automatic price updates worked for one merchant who called it less than ideal and caused outright rejections for another. Turning off tax by customer location would have overcharged domestic customers by twenty percent. The thread was still open in August 2024, with the last merchant about to embark on the hit and miss process of asking Shopify to do it at their end, and no staff answer in three years.

## The variant mismatch is your theme

The second common shape has nothing to do with tax and everything to do with which price the crawler happens to find.

A [thread running from November 2021 to September 2023](https://community.shopify.com/t/how-to-fix-google-shop-mismatched-value-page-crawl-price/76637), twenty five posts long, converges on two causes. The feed's landing page is the product URL rather than the variant URL, so the crawler lands on the default variant. And the theme's structured data pulls the wrong variant price, which one merchant described as the crawler always seeming to grab the price from the first variant.

A second merchant showed what that looks like in practice: [three variants priced at 55, 99 and 38](https://community.shopify.com/t/google-merchant-center-variants-disapproved-products/220525), two of them disapproved, and only the 38 approved by the crawl. Their summary was the commercial one. Because those two products are disapproved, they could not run ads for them.

Google's fix for this is the condition quoted earlier. Either one offer per landing page, or a SKU or GTIN on every offer that matches the feed. In Shopify terms that means variant URLs in the feed and markup that carries identifiers per variant, not one offer standing in for twelve.

Be careful with fixes you find in these threads. A September 2023 suggestion to swap a currency object into the product structured data for Shopify Markets was rebutted in the next post, correctly, on the grounds that a currency code is not a product value. Neither thread has a staff answer.

## The availability mismatch is Shopify's own filter

The third shape is the one that should bother you most, because the suspect is Shopify code.

In September 2023 a merchant reported that many variants had suddenly started to collect [Mismatched value (page crawl) [availability]](https://community.shopify.com/t/mismatched-value-page-crawl-availability/249684), with Merchant Center's final attributes showing the product available while the crawled page showed it out of stock. The reply was four words and correct: this is a structured data issue.

A [longer thread](https://community.shopify.com/t/inaccurate-availability-status-google-merchant-center/176866) traced it further. A merchant working the problem through 2025 concluded that the Google and YouTube app was sending the wrong availability to both the product page JSON data and the feed, for items that were out of stock but still orderable on backorder, and named the source as Shopify's [structured_data](https://shopify.dev/docs/api/liquid/filters/structured_data) filter, which converts an object into a schema.org structured data format. Their words: it returns InStock even when inventory is zero.

That is one merchant's analysis of their own store rather than a documented Shopify behavior, so hold it loosely. What is not in doubt is where it left them. Asked in July 2026 whether thirteen months had got them anywhere, they said they had gone with fixing the on-site markup and overriding the feed themselves, because customers should know that backorder items are not in stock.

One piece of relief here. Google's automations treat in stock, preorder and backorder as matching each other, so a page saying backorder against a feed saying in stock is tolerated. The mismatch that actually gets you disapproved is a page reading out of stock against a feed saying in stock, which is the one that wastes a shopper's click.

## What a disapproved week costs

Take a store spending nine thousand a month on Shopping across eighteen hundred products. A sale weekend leaves twelve percent of the catalog disapproved, which is two hundred and sixteen products.

If those carry a fifth of the spend, that is roughly eighteen hundred dollars of budget with nowhere to go, in the week after the promotion, on the products you just discounted to move. The lost margin on the sales is the larger number and the harder one to estimate, which is why nobody estimates it.

Then add the recovery. The fix takes an afternoon, the review takes three to seven business days, and it only starts when someone asks. Most stores find the problem when the weekly spend report has a hole in it, four or five days after the crawler made the decision. None of it appears in Shopify, which has no column called products Google stopped showing.

## Flow cannot see the feed at all

Worth checking before you assume this is a Flow problem, because the [trigger list](https://help.shopify.com/en/manual/shopify-flow/reference/triggers) settles it quickly.

Eighty four triggers. Product created, Product updated, Product deleted, Product status updated. Product variant added, deleted, back in stock, out of stock, and inventory quantity changed. Inventory item created and deleted. No price trigger at all, and nothing for Google, Merchant Center, a product feed, sales channel publication or a disapproval.

So Flow watches the thing that causes the problem and nothing about the problem itself. Shopify is clear about why: the channel is managed by Google, its own support covers downloading the channel and setting up products, and warnings are to be resolved in Merchant Center first.

One thing to know before you panic about an account. Google classifies price and availability mismatches as [preemptive item disapproval](https://support.google.com/merchants/answer/13693497?hl=en), applied instead of an account suspension, so the rest of your catalog keeps showing. Other data quality violations are harsher: a warning email, a 28 day window where your items continue to appear, one courtesy review, and then suspension, at which point all of your items will be disabled.

## What the automation actually has to do

Seven steps, and the first one is most of the value.

```
# trigger
On any price, stock or
theme change

# steps
1. Diff the page against
   the feed
2. Move prices once a day
3. Fix the markup, not the
   feed
4. Give every variant its
   own offer
5. Never vary a price by
   visitor
6. Ask for the review
   yourself
7. Count the disapproved
   hours
```

**Diff the page against the feed.** Three copies of every price and availability exist: the one in the Shopify admin, the one in the markup the server returns, and the one in the feed. They should be one number. Read all three on every change and compare them, because this is the whole disagreement Google is going to find, and finding it first is the difference between an hour and a week.

**Move prices once a day.** The threshold is written down, so treat it as a rule rather than a guess. Batch repricing into one window, let the crawl settle, and make corrections the next day unless the price is actually wrong. A second change in a day moves a product from the bucket Google silently fixes into the bucket Google disapproves.

**Fix the markup, not the feed.** When the two disagree, the instinct is to patch the feed, and it is the wrong instinct. The crawl reads the HTML your server returns, so that is the copy that has to be right, and markup written by JavaScript after load does not count at all. Check it with Google's Rich Results Test rather than by reading your theme, because what the theme renders and what it looks like it renders are different things.

**Give every variant its own offer.** One offer per landing page, or an identifier on each offer that matches the feed. Variant URLs in the feed, SKU or GTIN per offer in the markup, and a check that the price on the page for that variant is the price the feed claims. A twelve variant product with one offer and one price is eleven disapprovals waiting for a crawl.

**Never vary a price by visitor.** Tax included by customer country, prices adjusted by IP, a currency parameter that changes the number, a geolocation app that rewrites the price before the address is entered. All four break the comparison, and all four are things a Shopify store turns on for good reasons. If you need them, the feed has to be scoped per market so the number Google crawls in a market is the number you sent for that market.

**Ask for the review yourself.** Fixing the data does nothing on its own. Something has to request the re-review, and that something should not be a person who happens to remember. Request it on the fix, log the request, and watch the queue, knowing an unsuccessful review costs you a cool down on top.

**Count the disapproved hours.** Not the number of disapproved products, which moves for reasons you do not control. Hours between the change and the recovery, and the spend that had nowhere to go while it lasted. That number tells you whether step two is being followed, and it is the only one that will get you a budget to fix the theme.

## Do this before you close the laptop

Three things, about twenty minutes, nothing to install.

Open Merchant Center, go to the needs attention section, and read the issue names rather than the count. If you see a mismatched value on price, your suspicion order is tax settings, then variants, then the theme. If you see one on availability, go straight to the markup.

Then take your best selling product, run its URL through Google's Rich Results Test, and write down the price and availability it finds in the markup. Put those next to the price in your admin and the price in your feed. Most stores doing this for the first time find the three do not agree, and on a variant product they almost never do.

Last, check Settings and then Taxes and duties for whether your prices include tax based on the customer's country, and load a product page with a currency parameter on the end to see whether the number moves. If it moves, you have found your price mismatch and the rest of this is bookkeeping.

> **◆ READING** Two companion pieces if this one landed: [the ad budget you burn on sold-out products](https://blog.dugong.live/how-to-automatically-pause-ads-for-out-of-stock-products-on-shopify.html), on the other way ad spend outlives what you can actually sell, and [the misprice that sells all night](https://blog.dugong.live/how-to-catch-pricing-errors-on-shopify-before-orders-flood-in.html), on the price change nothing in Shopify checks before it goes live.

If you have a version of this story, the sale that pulled half your catalog off Google, the variant nobody could advertise, the tax setting that cost you a quarter of a feed, the inbox is open: `field-notes@dugong.live`. We are collecting case studies for the next issue.

---

## Common questions

### Why are my Shopify products disapproved in Google Merchant Center for price mismatch?

Because Google is not taking your feed at its word. It crawls the product page, reads the price out of the structured data markup, and compares it with the price you sent. When the two disagree the product stops showing. Google's structured data documentation lists the conditions for a match, and a Shopify store usually breaks one of them. There has to be a single offer on the landing page, or every offer has to carry a SKU or GTIN matching the feed's ID or GTIN attribute, which is where variant products come unstuck. The markup must be present in the HTML returned from the web server, and can't be generated with JavaScript after the page has loaded, which rules out a few apps. And the landing page content, including pricing, must not dynamically change based on user information such as IP address or browser type, which is what a tax-by-country or currency-by-location setting does. Google is explicit that if at least one of these conditions isn't met, the products on your landing page won't match your product data. The practical order of suspicion for a Shopify store is tax settings first, then variants, then the theme's markup.

Permalink: https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#faq-1

### What does Mismatched value (page crawl) mean on a Shopify product?

It means Google crawled the landing page, extracted a value, and got a different answer from the one in your feed. The bracket at the end tells you which field, so Mismatched value (page crawl) [price] and Mismatched value (page crawl) [availability] are the two you will see on a Shopify store. The confusing part, and the thing merchants report over and over, is that the Merchant Center Final attributes can show the product as available and correct while the crawl disagrees. One merchant described exactly that in September 2023: the final attributes showed the product available, and the information found on the site crawled by Google showed it as out of stock. The answer they got was four words long and correct: this is a structured data issue. The feed and the page are two different sources, and the one you can see in the Shopify admin is not the one Google is reading. Until you look at the markup itself, with Google's Rich Results Test or your browser's view source, you are debugging the wrong copy of the number.

Permalink: https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#faq-2

### Why does Google disapprove my Shopify products when I run a sale?

Because a sale changes prices faster than Google's correction mechanism is willing to follow. Normally Merchant Center fixes the mismatch for you: its automations use your landing page data to update your product data, so a feed price of 4 with a page price of 3 just becomes 3 in your ads and free listings, silently, with the stated aim of eliminating mismatches in your product pricing, availability, and condition. But the same page carries the exception, and it is the one that catches sales. For products with frequent price or availability value changes, for example more than once per day, the product may be disapproved instead of updated if we detect a mismatch. Google also says it may stop updates entirely if the total number of detected mismatches becomes too large, with no number given for too large. And if your product pages show multiple strikethrough prices, Google's advice is that you shouldn't enable automatic updates for price in this case, which leaves you with no safety net at all. A sale that flips prices at midnight, then corrects two of them at nine, then extends the offer at four, is three changes in a day across a whole collection.

Permalink: https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#faq-3

### Why does Google say my Shopify product is in stock when it is out of stock?

Most often because Shopify's own structured data says so. Shopify's structured_data Liquid filter converts an object into a schema.org structured data format, outputting a Product for a product with no variants and a ProductGroup for one with variants, and themes drop its output straight into the page. A merchant working this problem through 2025 concluded the filter returns InStock even when inventory is zero, and that the Google & YouTube app was sending the wrong availability to both the product page JSON data and the Google Merchants feed, specifically for items that are out of stock but still orderable on backorder. That is their analysis of their own store rather than a documented Shopify behavior, but the shape of it matches the threads. Worth knowing which direction actually hurts: Google's automations treat in stock, preorder and backorder as matching each other, so a page saying backorder against a feed saying in stock is tolerated. The mismatch that gets you disapproved is a page that reads out of stock against a feed that says in stock, because that is the one that wastes a shopper's click.

Permalink: https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#faq-4

### If I fix the product in Shopify, does Google approve it again automatically?

No, and this is the detail that turns a bad morning into a bad week. Shopify's own disapprovals page says plainly that fixing issues doesn't automatically trigger a re-review, and that review requests can take up to seven days. Google's side puts the same window at 3 to 7 business days, and adds a cool down period after an unsuccessful review whose length it does not state. Shopify separately notes that Google reviews new products within 3-5 business days after initial sync. So the clock on a disapproval is not the time it takes you to fix the markup. It is the fix, plus someone remembering to request the review, plus the queue. For price and availability specifically there is one piece of good news: Google classifies those as preemptive item disapproval, which it applies instead of an account suspension, so the rest of your catalog keeps showing. Other data quality violations are harsher. They come with a warning email, a 28-day window in which your items continue to appear, one courtesy review, and then suspension, at which point all of your items will be disabled.

Permalink: https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#faq-5

### Can Shopify Flow catch Google Merchant Center disapprovals?

No. Flow documents 84 triggers and not one of them mentions Google, Merchant Center, a product feed, sales channel publication or a disapproval. You get Product created, Product updated, Product deleted and Product status updated, the variant triggers including Product variant out of stock and Product variant inventory quantity changed, and the inventory item triggers. There is no price trigger at all. So Flow can watch the thing that causes the problem and nothing about the problem itself, and Shopify is clear about why: the Google & YouTube sales channel is managed by Google, Shopify Support covers downloading the channel or setting up products, and everything else goes to Google Merchant Center Help. An automation like Dugong closes the loop from the Shopify side. It reads the price and availability out of the rendered product page markup, compares them with the feed and with the admin on every change, holds a price edit when the day's second change would push a product into the disapproval bucket, and alerts the hour a mismatch appears rather than the week the ad spend report shows a hole. The honest limits: it cannot approve a product, it cannot shorten Google's review queue, and it cannot fix a theme that writes its markup in JavaScript. For that last one the theme has to change.

Permalink: https://blog.dugong.live/how-to-stop-google-disapproving-your-shopify-products-when-you-run-a-sale.html#faq-6

---

## Read next

- [The ad budget you burn on sold-out products](https://blog.dugong.live/how-to-automatically-pause-ads-for-out-of-stock-products-on-shopify.html): Shopify cannot pause ads when a product sells out, so budget keeps buying clicks on a sold-out page. The AI playbook that pauses and resumes on restock.
- [The misprice that sells all night](https://blog.dugong.live/how-to-catch-pricing-errors-on-shopify-before-orders-flood-in.html): A wrong price on Shopify goes live the second it saves and sells all night, no alarm anywhere. The AI playbook that catches misprices before orders flood in.
- [The sale you have to start by hand](https://blog.dugong.live/how-to-schedule-a-sale-on-shopify.html): Shopify can't schedule a sale to start, revert, or run by rule, so you flip prices by hand at midnight and forget to undo them. The AI playbook that runs it.
