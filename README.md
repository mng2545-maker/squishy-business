# Squishy Business

A small side business selling squishies (mini mochis, stress balls, big mochis and a few specialty squishies) to students on campus.

## What's here

- **`squishy-store/`** – the customer storefront for the **Finals Drop**, a pre-order menu timed for finals week. `index.html` is the current version (a full-screen, one-product-per-scene scroll with a pre-order checkout). `index.v1`–`index.v8.html` are earlier design versions.
  - `photos/` – product photos and cutouts (`cut-*.webp` are the ones the current site uses; `original/` holds the untouched source crops).
  - `reference/` – design reference screenshots and previews.
  - `scenario_test.py`, `scenario_results.json`, `scenario-results.md` – a simple simulation comparing selling models and menus, which picked the Finals Drop pre-order approach.
- **`squishy-site/`** – a comparison site that lays out the different ways to sell (pre-order drops, finals care packs, mystery bags, bulk club orders, pop-up table) with costs and expected profit.

## Live site

- **`docs/`** – the public copy of the storefront, served by GitHub Pages at https://mng2545-maker.github.io/squishy-business/. On this copy orders are not saved anywhere: customers get an order code and copy the order message to send by DM or text. Edit the `SITE` line near the top of `docs/index.html` to add the Venmo handle, Instagram, phone, pickup spot and time, and to mark items sold out.

## Viewing

Each site is a single HTML file. Open `squishy-store/index.html` or `squishy-site/index.html` in a browser.
