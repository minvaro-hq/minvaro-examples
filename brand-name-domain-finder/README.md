# Brand Name & Domain Finder

Generate brandable names from keywords and check domain availability in bulk across .com, .io, .ai, .co and 1,000+ TLDs via official registry RDAP with DNS fallback.

Apify Store: https://apify.com/minvaro/brand-name-domain-finder

## Input

All fields optional; give `keywords`, `names` or `domains`. Others: `nameStyle` (`mixed`, `invented`, `descriptive`), `maxGeneratedNames`, `tlds`, `onlyAvailable`, `maxDomains`. A `SHORTLIST` record with the best names is saved in the run's key-value store.

Example (`input.json`):

```json
{
  "keywords": [
    "data",
    "mine",
    "value"
  ],
  "nameStyle": "invented",
  "maxGeneratedNames": 20,
  "tlds": [
    "com",
    "io",
    "ai"
  ],
  "onlyAvailable": true
}
```

## Sample output item

```json
{
  "domain": "datora.com",
  "name": "datora",
  "tld": "com",
  "status": "available",
  "method": "rdap",
  "nameScore": 100,
  "registrar": null,
  "createdAt": null,
  "expiresAt": null,
  "source": "generated",
  "note": "Not registered at the registry. Premium or reserved names may still apply."
}
```

## Run it

- Python: `python/example.py`
- Node.js: `node/example.js`
- curl: see the root README.
