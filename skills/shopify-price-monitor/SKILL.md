---
name: shopify-price-monitor
description: Read the full catalog, prices, compare-at prices, discounts and stock of any Shopify store, or only what changed since the last run, using the Minvaro Shopify Product & Price Monitor Actor on Apify. Use when the user asks to track competitor prices on Shopify, export a Shopify store's products, find discounted items, or get alerts on price drops, new products or stock changes.
---

# Shopify product and price monitor

Runs `minvaro/shopify-price-monitor` on Apify.
Store page: https://apify.com/minvaro/shopify-price-monitor

## Requirements

- An Apify API token in `APIFY_TOKEN` (the user's own account; runs are billed there under the pricing on the Store page).
- Python 3 (standard library only) or curl.

## Steps

1. Collect store domains or URLs (a collection URL limits the run to that collection).
2. Catalog snapshot:

```bash
python3 scripts/run_actor.py '{"stores": ["allbirds.com"], "maxProductsPerStore": 200, "outputLevel": "variant"}' --max-charge 1.00
```

3. Change tracking on a schedule: set `"monitorMode": true` and a fixed `"monitorId"` (for example `"competitors-eu"`). The first run returns the full catalog as the baseline; later runs with the same `monitorId` return only changes, with `changeType`, `previousPrice` and `priceChangePercent`.
4. Useful fields: `store`, `productTitle`, `variantTitle`, `sku`, `price`, `compareAtPrice`, `discountPercent`, `available`, `url`, `changeType`. With `includeSummary` (default true) each store also gets one summary row (`type` = `store-summary`) with counts, price range, median price and share on sale.

## Input options

- `stores` (array), `maxProductsPerStore` (default 500), `outputLevel` (`variant` or `product`), `minDiscountPercent` (0 keeps all), `monitorMode`, `monitorId`, `includeSummary`, `maxItems` (cost cap).

## Notes

- Uses the public Shopify storefront feed; no login. Works only on Shopify stores.
- OpenAPI 3.1 spec: https://minvaro-hq.github.io/api/shopify-price-monitor.openapi.json
