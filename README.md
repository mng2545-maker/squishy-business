# Squishy Business

A small side business selling squishies (mini mochis, stress balls, big mochis and a few specialty squishies) to students on campus.

## What's here

- **`squishy-store/`** – the customer storefront for the **Finals Drop**, a pre-order menu timed for finals week. `index.html` is the current version (a full-screen, one-product-per-scene scroll with a pre-order checkout). `index.v1`–`index.v8.html` are earlier design versions.
  - `photos/` – product photos and cutouts (`cut-*.webp` are the ones the current site uses; `original/` holds the untouched source crops).
  - `reference/` – design reference screenshots and previews.
  - `scenario_test.py`, `scenario_results.json`, `scenario-results.md` – a simple simulation comparing selling models and menus, which picked the Finals Drop pre-order approach.
- **`squishy-site/`** – a comparison site that lays out the different ways to sell (pre-order drops, finals care packs, mystery bags, bulk club orders, pop-up table) with costs and expected profit.

## Viewing

Each site is a single HTML file. Open `squishy-store/index.html` or `squishy-site/index.html` in a browser.
