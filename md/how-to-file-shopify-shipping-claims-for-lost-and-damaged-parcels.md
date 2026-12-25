# How to file Shopify shipping claims for lost and damaged parcels before the window shuts

> Shopify shows you the tracking, sells you the insurance and holds the payout as a credit. It never tells you that the claim on that parcel expires on a date nobody wrote down.

- Canonical: https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html
- Author: Priya Singh (https://blog.dugong.live/priya-singh.html)
- Published: 2026-12-17
- Section: Research
- Word count: 3322
- Dispatch: Nº 163 · Research · 12 min read
- Full headline on page: How to file Shopify shipping claims for lost and damaged parcels *before the window shuts*
- Keywords: shopify shipping claim, shopify lost package claim, how to file a claim on shopify shipping, shipsurance shopify claim, shopify damaged parcel claim, ups claim 60 days, usps claim deadline, shopify shipping insurance 200, lost parcel refund recovery, carrier claim automation
- Entities: Shopify (https://www.wikidata.org/wiki/Q7501150); Package tracking (https://www.wikidata.org/wiki/Q7122894); Insurance (https://www.wikidata.org/wiki/Q43183); Proof of delivery (https://www.wikidata.org/wiki/Q322385)
- Section anchors: The short answer (https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#h-the-short-answer); Three claim desks, and the order page will not say which one (https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#h-three-claim-desks-and-the-order-page-will-not-say-which-one); Every claim is a clock, and it starts before you notice (https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#h-every-claim-is-a-clock-and-it-starts-before-you-notice); The free two hundred dollars is narrower than it reads (https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#h-the-free-two-hundred-dollars-is-narrower-than-it-reads); Shopify can watch the parcel stall and has nothing to do about it (https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#h-shopify-can-watch-the-parcel-stall-and-has-nothing-to-do-about-it); What happens instead, in public, on the record (https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#h-what-happens-instead-in-public-on-the-record); The playbook worth building this week (https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#h-the-playbook-worth-building-this-week); Where AI earns its place (https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#h-where-ai-earns-its-place); Three checks before your next parcel goes quiet (https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#h-three-checks-before-your-next-parcel-goes-quiet); Common questions (https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#faq-heading); Read next (https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#related-heading)
- Sources: Shopify Help Center | Submitting shipping claims (https://help.shopify.com/en/manual/fulfillment/fulfilling-orders/shipping-labels/shipping-carriers/shipping-claims); Shopify Help Center | Shipping insurance for your shipping labels (https://help.shopify.com/en/manual/fulfillment/fulfilling-orders/shipping-labels/shipping-insurance); Shopify Help Center | Triggers in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/triggers); Shopify Help Center | Actions in Shopify Flow (https://help.shopify.com/en/manual/shopify-flow/reference/actions); Shopify.dev | FulfillmentEvent object, Admin GraphQL API (https://shopify.dev/docs/api/admin-graphql/latest/objects/FulfillmentEvent); Shopify Admin GraphQL API | FulfillmentEventStatus (https://shopify.dev/docs/api/admin-graphql/latest/enums/FulfillmentEventStatus); Shopify.dev | New enum values for FulfillmentEventStatus, developer changelog (https://shopify.dev/changelog/posts/new-carrier-picked-up-fulfillment-status); USPS | File a domestic claim (https://www.usps.com/help/claims.htm); UPS | File a UPS claim (https://www.ups.com/us/en/support/file-a-claim); Shopify Community | Mondial Relay claims via Shopify Shipping, a 3 day policy that makes claims impossible (https://community.shopify.com/t/mondial-relay-claims-via-shopify-shipping-a-3-day-policy-that-makes-claims-impossible/571568); Shopify Community | Store owners beware, Shopify false package insurance coverage (https://community.shopify.com/t/store-owners-beware-shopify-false-package-insurance-coverage/189367); Shopify Community | Can any staff account file a lost shipping claim on Shopify? (https://community.shopify.com/t/can-any-staff-account-file-a-lost-shipping-claim-on-shopify/45511); Shopify Community | Claims for Canada Post lost, late or damaged shipments after buying a label through Shopify Shipping (https://community.shopify.com/t/claims-for-canada-post-lost-late-damaged-shipments-after-buying-label-thru-shopify-shipping/271453); Shopify Community | How to handle lost orders and refunds? (https://community.shopify.com/t/how-to-handle-lost-orders-and-refunds/58804); Shopify Community | Goods arrived damaged, no way to file a claim (https://community.shopify.com/t/goods-arrived-damaged-no-way-to-file-a-claim/86537); Shopify Community | Why can't I find the File Claim button for shipping insurance? (https://community.shopify.com/t/why-cant-i-find-the-file-claim-button-for-shipping-insurance/152040/3)
- Publisher: Dugong Field Notes, https://blog.dugong.live/ (Dugong, https://dugong.live)

---

The customer emails on day nineteen. The tracking has not moved since the parcel left your city on day three. You check it yourself, agree it is gone, refund the order, apologize, and ship a replacement out of stock you had earmarked for somebody else. Two costs on one order, and then the day closes.

A carrier owes you for that parcel. USPS takes a claim on a lost Ground Advantage article from day fifteen to day sixty. UPS takes one up to sixty days after the scheduled delivery date. The insurance riding on the label runs to a hundred and twenty days from the ship date. On day nineteen, every one of those doors is open.

Almost nobody walks through them. Not because merchants are careless, but because nothing in Shopify tells you a door exists, when it closes, or which of three different desks it is behind. The claim is not hard. Knowing it is still claimable is the hard part, and that is a calendar problem wearing a shipping problem's clothes.

## The short answer

Shopify does not run one claims process. It runs three, and the order page does not tell you which one you are standing at. Some carriers are filed with directly: USPS, Canada Post, FedEx, Purolator for loss and damage, and any third-party calculated rate on your own FedEx or UPS account. Others are filed through Shopify Support: UPS in the US and Canada, the DHL Express and DHL eCommerce services, DPD, Evri, Royal Mail, Mondial Relay, Chronopost, Colissimo, Correos, Poste Italiane, PostNL, SEUR, BRT, InPost UK, and Purolator for late delivery only. The insurance that came free with the label is a third thing again, a Shipsurance policy, and Shopify's own documentation says it does not handle those claims.

The deadlines are not on Shopify's claims page at all. They live in the carriers' rules and they run from the ship date or the scheduled delivery date, never from the day the customer complains. USPS accepts damage and missing contents claims up to 60 days after the mailing date, and a lost article from day 15 to day 60 for Priority Mail, Ground Advantage and insured mail, or from day 7 for Priority Mail Express. UPS wants the claim started within 60 days of the scheduled delivery date. Shipsurance takes one from 24 hours after shipping up to 120 days from the ship date.

The harshest window is one Shopify negotiated itself. A merchant reported Mondial Relay loss claims rejected for being late under a rule that claims must be filed within three calendar days of the last tracking event, and was told that rule comes from a confidential partnership agreement between Shopify and the carrier, while the carrier's own terms allow sixty days from pickup. Three calendar days from the last scan is not a window a human inbox can reach. It is a monitoring job, and it has to be running before anything goes missing.

## Three claim desks, and the order page will not say which one

The practical shape of this is a routing table, and Shopify publishes it in one place that nobody reads before they need it. Direct to the carrier: USPS, Canada Post, FedEx, Purolator for loss and damage, and third-party calculated rates on FedEx and UPS. Through Shopify Support, from the order page: UPS, the DHL services, DPD, Chronopost, Colissimo, Correos, Evri, Mondial Relay, Poste Italiane, PostNL, Royal Mail, SEUR, BRT, InPost UK, and Purolator for late delivery. On the insurance itself: Shipsurance, direct.

The evidence each desk wants is different too, which matters because you gather it once or you gather it never. A Support claim wants the reason, the product's description and category, photographs of the damage, of the packaging and of the shipping label with the tracking number clearly visible, and the claim amount. A Shipsurance claim wants the claim amount, payout details and contact information. UPS, filed on its own site, wants the tracking number, an invoice or other proof of value, the box dimensions, a detailed description, serial numbers for certain items such as electronics over 500 dollars, and the contents and packaging kept rather than thrown out.

One detail worth knowing before you try: claims can only be filed from the order page in a desktop or mobile browser, not in the Shopify app. A Support claim comes back with a reference ticket ID, and the order timeline records it. That timeline entry is the only durable trace of the claim anywhere in your store.

Who is allowed to file has its own history. Asked in May 2021 whether any staff account could file a lost shipping claim, Shopify answered that staff with order permissions could, but only for DHL and UPS, with USPS and Canada Post going through the carriers' own sites. A merchant with a damaged item in December 2021 followed two guides whose links were dead, could not find where to file, and called the system convoluted in front of the staff member helping them. Both threads sit unresolved in public, which is a fair measure of how legible this is from the inside.

## Every claim is a clock, and it starts before you notice

Write the carrier windows out next to each other and the problem stops being vague. USPS: file for damage or missing contents right away and no later than 60 days after the mailing date; for a lost article, after 15 days and before 60 for Priority Mail, Ground Advantage, insured mail, COD and registered mail, after 7 days for Priority Mail Express, and on a longer scale for APO, FPO and DPO mail, where some windows run to a year. UPS: start the claim within 60 days of the scheduled delivery date. Shipsurance, which is what the insurance on a Shopify label actually is: from 24 hours after shipping to 120 days from the ship date. Shopify, for Mondial Relay: three calendar days after the last tracking event.

Two things fall out of that list. The first is that there is a floor as well as a ceiling. A lost USPS parcel cannot be claimed on day four, so a store that files when the customer shouts will sometimes file too early, be told to wait, and then never come back. The second is that the clock you have to beat is the earliest one that applies to that specific label, and it is rarely the one you would guess. A parcel carrying Shipsurance cover has 120 days on the insurance and 60 on the carrier, and if it went out with Mondial Relay through Shopify Shipping, three.

UPS also publishes two exclusions that quietly decide outcomes. A package released without a signature, including one left at an apartment building through My Choice, cannot be claimed as lost at all. Ground Saver claims stop once the package has been handed to the Post Office. Neither of those is visible from a Shopify order, and both of them describe parcels your customers report missing every week.

None of these numbers are in the Shopify claims page. It names which carriers go where and what evidence to bring, and says nothing about when. That is not an oversight so much as a boundary: the deadline belongs to the carrier, and the carrier is not the party your order page is talking to.

## The free two hundred dollars is narrower than it reads

Shopify includes up to 200 US dollars of shipping insurance at no cost per eligible label, and the eligibility has five parts: Shopify Payments activated, a Grow, Advanced or Plus plan, a shipment originating in the United States, a label bought through Shopify shipping labels, and goods that comply with Shipsurance's terms. Insurance is only offered in certain regions. The free cover does not stack across services. Above it you can buy up to 5,000 dollars in 100 dollar increments, at 89 cents per 100 dollars domestically and 1 dollar 29 internationally.

Then there is the exclusion list, which is two lines long and decides more disputes than the rest of the page combined: USPS First Class Mail, and UPS shipments to Puerto Rico. Both are ordinary choices somebody in your business makes to save money on small parcels.

Read the public complaints against that list and they stop looking like a bug. In February 2023 a merchant whose First Class International parcel went silent in Mexico found no File Claim option, was pointed at USPS, and was told USPS does not cover unregistered First Class; the thread ends in a PayPal dispute. In March 2025 another merchant on the same thread reported the claim button present but refusing with a not-eligible message. In January 2023 a third could not find the button at all and left advice to avoid Shopify Shipping altogether. Every one of those is consistent with the policy as written. The exclusion was doing its job, and nobody learned it existed until a parcel was already gone.

Which puts the eligibility test in the wrong place. It is being run at claim time, by a merchant, under pressure, about a label bought weeks ago. It belongs at label purchase, where the service, the destination and the declared value are all still on screen and still changeable.

## Shopify can watch the parcel stall and has nothing to do about it

The data is there. `FulfillmentEvent` in the Admin GraphQL API carries a status, a `happenedAt`, a `createdAt`, an `estimatedDeliveryAt`, a free-text `message`, and the city, province, country, postcode, latitude and longitude the scan happened at. Read in order, those events are the parcel's own account of its journey.

The status is an enum, and the current version's values are `ATTEMPTED_DELIVERY`, `CARRIER_PICKED_UP`, `CONFIRMED`, `DELAYED`, `DELIVERED`, `FAILURE`, `IN_TRANSIT`, `LABEL_PRINTED`, `LABEL_PURCHASED`, `OUT_FOR_DELIVERY` and `READY_FOR_PICKUP`, with `CARRIER_PICKED_UP` added in API version 2025-10. Look down that list for the one you need. There is no lost, no missing and no claimable, because the enum describes progress and a lost parcel does not make progress. It stops emitting events. The signal is an absence, and nothing raises an absence by itself.

Flow gets you one step closer and then stops. There is a trigger called Fulfillment event created, so a workflow can wake up each time a scan lands. The actions it can take are tags, holds, notes, metafields, archiving, cancelling, invoices, purchasing a shipping label and sending an HTTP request. Nothing files a claim, nothing contacts a carrier, and there is no claim object anywhere in the Admin API for an integration to write to. Whatever you build ends at a queue with a human at the end of it.

And the money comes back sideways. Asked in November 2023 how a merchant who bought a Canada Post label through Shopify Shipping files a claim at all, given the carrier account belongs to Shopify, the staff answer sent them to Canada Post and added that the credit is applied to the Shopify account, visible under Settings and then Billing. So a recovered parcel shows up as a billing credit weeks later, in a different system from the refund that paid for it. That is why stores that do file still cannot tell you what they recovered.

## What happens instead, in public, on the record

In August 2021 a merchant lost two of eighty air-freighted orders in transit. The couriers gave no updates, the thirty-day delivery promise had passed, two emails and a phone call to the customers got no reply. The plan was to refund both and apologize. Shopify's reply covered communication, suggested a goodwill discount code, and recommended putting the delivery promise in the shipping policy. Sensible advice, all of it. Nobody in the thread mentions a claim.

That is the pattern, and it is not a knowledge problem. The merchant is solving the urgent half, which is the customer, with the half-hour they have. The claim is the half that has no deadline in anybody's inbox until the day it has expired.

You can size your own version of this in ten minutes. Count the refunds and free replacements you issued for non-delivery or damage last quarter. Count the claims you filed. Most stores that have never automated this find the second number is a small fraction of the first, and the gap is not small money once you price the replacement goods as well as the refund.

One honest caveat, because the opposite mistake is also expensive. Claims are not free money. Each one costs staff minutes, some are denied, and a denied claim on a fourteen dollar parcel has cost you more than it could ever return. The job is not to file everything. It is to file the ones worth filing, early enough that filing is still possible, and to stop pretending the rest are recoverable.

## The playbook worth building this week

Seven steps. The first two put a deadline on every label and find the parcels that have gone quiet, the middle three decide where the claim goes, assemble it, and check it was ever claimable, and the last two file it in deadline order and make sure the money that comes back can be found again.

```
# trigger
On every shipment whose
tracking goes quiet

# steps
1. Clock each parcel
   against its earliest deadline
2. Watch for the silence,
   not for the ticket
3. Route each claim to
   the desk that will take it
4. Pack the evidence while
   the parcel is still warm
5. Check the label was
   ever eligible
6. File on the earliest
   clock, not the slowest
7. Reconcile credits against
   the claims you filed
```

**Clock each parcel against its earliest deadline.** At label purchase, not at claim time, record the carrier, the service, the ship date, the scheduled delivery date, the declared value, whether the label carries insurance, and the two dates that matter: the first day a claim can be filed and the last. Day 15 to day 60 for a lost USPS Ground Advantage article, up to 60 days past scheduled delivery for UPS, 24 hours to 120 days for Shipsurance, three calendar days from the last scan for Mondial Relay through Shopify Shipping. The deadline is a property of the label and belongs on the label.

**Watch for the silence, not for the ticket.** Take each shipment's most recent fulfillment event and compare its happenedAt against that lane's normal transit plus a margin you set per carrier. A parcel whose last scan is older than that is the queue, whatever the customer has or has not said. Waiting for the email costs you the first nineteen days of a sixty day window, and all three days of a three day one.

**Route each claim to the desk that will take it.** USPS, Canada Post, FedEx and Purolator loss or damage go to the carrier's own site. UPS, DHL, DPD, Evri, Royal Mail, Mondial Relay and the rest go through Shopify Support from the order page, in a browser, never the app. Anything resting on the included or purchased cover goes to Shipsurance, which Shopify states it does not handle. Routing a claim wrongly does not fail loudly. It fails at the deadline, weeks later.

**Pack the evidence while the parcel is still warm.** Assemble the reason, the product description and category, the claim amount, and photographs of the damage, the packaging and the label with the tracking number legible, plus proof of value, box dimensions and any serial numbers for a UPS filing. Tell the customer to keep the box in the same message that promises them a replacement. Photographs taken the day it is reported exist. Photographs asked for six weeks later do not.

**Check the label was ever eligible.** Before anybody spends an hour on a claim, confirm the shipment was covered at all: originating in the United States, on a Shopify-bought label, on a plan with Shopify Payments, and not USPS First Class Mail or a UPS shipment to Puerto Rico. If your store ships either of those routinely, the better fix is upstream, at the service you offer at checkout, not downstream in the claims queue.

**File on the earliest clock, not the slowest.** Work the queue by days remaining rather than by order value, the way an aging report is worked. A sixty dollar parcel on day 58 is about to become unrecoverable; a four hundred dollar parcel on day 12 is not. Then keep the reference ticket ID the Support claim returns, because the order timeline is the only place your store records that the claim happened.

**Reconcile credits against the claims you filed.** A successful Shopify-filed claim arrives as a credit on your Shopify account under Settings and then Billing, not as a deposit in your bank, which is why it never lines up with the refund that caused it. Match each credit to its claim and its order, and you get the only number that governs the next decision: your real recovery rate, which is what tells you whether 89 cents per hundred dollars of cover is cheap or expensive for the way you actually ship.

## Where AI earns its place

Most of this is a calendar and a queue. Write it once and it runs: read the events, compare the dates, rank by days remaining, raise the alert. No model is needed to subtract one date from another.

The first judgment is reading what the carrier actually said. The status enum has eleven values and the carriers have a thousand phrasings, all of them landing in the free-text message field. Held at customs, awaiting collection, attempted delivery, address query, no event at all for nine days: those describe entirely different parcels, and only one of them is a claim. A rule that reads the enum calls four of them in transit and is wrong four times. A model reads the sentence.

The second is assembling the claim itself. The narrative a carrier wants is the order, the timeline, the customer's own words about what arrived and what did not, and the photographs, written in the carrier's format with its required fields complete. That is twenty minutes of a person's day per claim, and it is exactly the kind of twenty minutes nobody has on the day it needs doing. Drafted automatically it becomes a review rather than a composition.

The third is the file-or-drop call, which is where the money is. Value, carrier, service, the failure mode, and your own history of what this carrier has paid on claims that looked like this one. That history exists only if you have been keeping the ledger in step seven, which is the quiet reason to start keeping it now.

What stays human is the submission. There is no claims endpoint to call and no claim object to create, so the final press happens on the order page or the carrier's site. The point of the automation is that the press takes a minute and happens on day sixteen rather than taking an afternoon and happening never.

## Three checks before your next parcel goes quiet

Half an hour, no apps, and you will know whether this is worth building.

Count last quarter's refunds and free replacements for parcels that were lost, damaged or never arrived. Then count the claims you filed over the same period. The ratio between those two numbers is your recovery gap, and it is the only figure in this piece that is about your store rather than Shopify's.

Take your five oldest open claims and find their reference ticket IDs. If it takes more than five minutes, you do not have a claims process. You have a person who remembers, which is fine until the week they are on holiday and three parcels go missing.

Last, check what you ship that is not covered. If USPS First Class Mail or UPS into Puerto Rico appears anywhere in your rates, those labels carry no Shopify insurance, and the day a parcel disappears is a bad day to find that out from a help page.

> **◆ READING** Two companion pieces if this one landed: [the package that stops moving](https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-transit.html) on catching the stall itself before anybody emails you, and [the shipping labels you never used](https://blog.dugong.live/how-to-catch-shopify-shipping-labels-you-never-used.html) on the other refund window the admin never reminds you about.

If you have a version of this story, the claim rejected three days after the last scan, the File Claim button that was never there, the credit that turned up in billing months later with nothing to match it to, the inbox is open: `field-notes@dugong.live`. We are collecting case studies for the next issue.

---

## Common questions

### How do I file a shipping claim on Shopify?

It depends on who carried the parcel, and Shopify splits this three ways. USPS, Canada Post, FedEx, Purolator for loss and damage, and any third-party calculated rate on your own FedEx or UPS account are filed directly with the carrier on its own site. UPS in the US and Canada, the DHL Express and DHL eCommerce services, DPD, Chronopost, Colissimo, Correos, Evri, Mondial Relay, Poste Italiane, PostNL, Royal Mail, SEUR, BRT, InPost UK and Purolator for late delivery are filed through Shopify Support, starting from the order page, which has to be opened in a desktop or mobile browser rather than the Shopify app. A claim against the shipping insurance on the label is a Shipsurance claim, and Shopify's documentation says Shopify does not handle those; you contact Shipsurance. A Support claim returns a reference ticket ID and writes it into the order timeline.

Permalink: https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#faq-1

### How long do I have to file a claim on a lost Shopify parcel?

Longer than most merchants assume and shorter than the day they usually find out. USPS accepts damage or missing contents claims any time up to 60 days after the mailing date, and a lost article claim after 15 days and before 60 for Priority Mail, USPS Ground Advantage, insured mail, COD and registered mail, or after 7 days for Priority Mail Express, with much longer windows on APO, FPO and DPO mail. UPS asks that a claim be started within 60 days of the scheduled delivery date. Shipping insurance claims run from 24 hours after shipping to 120 days from the ship date. Shopify's own claims page states none of these, so the window has to be tracked against the label rather than looked up when the customer writes in.

Permalink: https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#faq-2

### Does Shopify's free 200 dollar shipping insurance cover every label?

No. The free cover is up to 200 US dollars per eligible label, and eligibility requires Shopify Payments to be activated, the store to be on the Grow, Advanced or Plus plan, the shipment to originate in the United States, the label to have been bought through Shopify, and the goods to comply with Shipsurance's terms, with insurance offered only in certain regions. It does not stack across services. Two exclusions decide most disputes: USPS First Class Mail, and UPS shipments to Puerto Rico. Above the free amount you can buy up to 5,000 dollars of cover in 100 dollar increments at 89 cents per 100 dollars domestic and 1 dollar 29 international. Insurance can also be cancelled by voiding an unused label within 30 days of buying it.

Permalink: https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#faq-3

### Who files the claim when I bought the label through Shopify Shipping?

You do, but not always where you expect, because on Shopify Shipping labels the carrier account belongs to Shopify rather than to you. A merchant asked exactly this about Canada Post in November 2023 and was directed to contact Canada Post support, with the added detail that an approved refund is applied as a credit to the Shopify account, visible under Settings and then Billing. On permissions, Shopify answered in May 2021 that staff members with order permissions can file, alongside the account owner, but at that time only for DHL and UPS shipments, with USPS and Canada Post going through the carriers directly.

Permalink: https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#faq-4

### Can Shopify Flow file a shipping claim automatically?

No. Flow can see the parcel move, through the Fulfillment event created trigger, and it can tag the order, hold the fulfillment order, write a note or metafield, send an email or fire an HTTP request. There is no action that files a claim or contacts a carrier, and there is no claim object in the Admin GraphQL API to create one against. What Flow and an API integration can do is everything up to the submission: detect the stall from the fulfillment events, work out which desk the claim belongs to, assemble the evidence, and put the claim in front of a person while the window is still open. The press itself stays manual.

Permalink: https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#faq-5

### Why does Shopify say my claim is not eligible?

Usually because the label itself was never covered, and that is only visible on the insurance page rather than on the order. The two common causes are the exclusions, USPS First Class Mail and UPS shipments to Puerto Rico, and the eligibility conditions, which require a United States origin, a Shopify-bought label, Shopify Payments, and a Grow, Advanced or Plus plan. Merchants have reported this repeatedly in public: a First Class International parcel in February 2023 with no File Claim option and USPS declining because unregistered First Class is not covered, the same experience reported again in March 2025 with the button present but refusing, and a January 2023 post from a merchant who could not find the button at all. Checking coverage at label purchase rather than at claim time is the only version of this that ends well.

Permalink: https://blog.dugong.live/how-to-file-shopify-shipping-claims-for-lost-and-damaged-parcels.html#faq-6

---

## Read next

- [How to catch Shopify orders stuck in transit before your customer does](https://blog.dugong.live/how-to-catch-shopify-orders-stuck-in-transit.html): The first scan comes in, then six days of silence, and the customer notices before you do. The AI playbook that catches stuck Shopify shipments in time.
- [How to handle delivered but not received claims on Shopify](https://blog.dugong.live/how-to-handle-delivered-but-not-received-claims-on-shopify.html): Tracking says delivered, the customer says nothing came. The AI playbook that pulls carrier proof, runs the 48 hour play, and decides with evidence.
- [How to catch Shopify shipping labels you paid for and never used](https://blog.dugong.live/how-to-catch-shopify-shipping-labels-you-never-used.html): You cancelled the order and refunded the customer, and the label is still paid for. The AI playbook that voids every unused Shopify label before day 30.
