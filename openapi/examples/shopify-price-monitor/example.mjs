// export APIFY_TOKEN=... first; node example.mjs
const res = await fetch("https://api.apify.com/v2/acts/minvaro~shopify-price-monitor/run-sync-get-dataset-items?timeout=120", {
  method: "POST",
  headers: { Authorization: `Bearer ${process.env.APIFY_TOKEN}`, "Content-Type": "application/json" },
  body: JSON.stringify({"stores": ["https://www.allbirds.com"], "maxProductsPerStore": 20, "outputLevel": "product"}),
});
if (!res.ok) throw new Error(`${res.status} ${await res.text()}`);
const rows = await res.json();
console.log(rows.length, rows[0]);
