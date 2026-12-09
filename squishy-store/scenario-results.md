# Scenario test: selling the $28 batch

3,000 simulated runs per model, 12-week horizon starting Nov 30 (weeks 1–3 finals rush, weeks 4–7 winter break with no sales, week 8+ spring term).

**Assumptions (guesses, not data):** the $28 batch is 120 mini mochis + 25 stress balls + 15 gift bags; weekly demand is a random range per model; hours include posting, packing and handoff. Unit costs are your real costs. Script: `scenario_test.py`, raw numbers: `scenario_results.json`.

| Model | Median profit | Hours | Profit / hour | Sold out before break | Stock left over |
|---|---|---|---|---|---|
| **NEW: Finals Drop menu (pre-order pack + set + mystery + trio)** | **$143** | **8** | **$17.28** | **97%** | $0.13 |
| NEW: Finals Drop menu + dorm delivery ($1 fee) | $177 | 17 | $10.59 | 100% | $0.13 |
| Pop-up table | $143 | 12 | $11.79 | 96% | $0 |
| NEW: Pop-up + pre-order sign-up sheet | $141 | 15 | $9.46 | 100% | $0.13 |
| Pre-order drops (squish set only) | $96 | 7 | $13.77 | 82% | $5.85 |
| Finals care packs only | $92 | 4 | $24.21 | 100%* | $8.26 |
| Mystery bags only | $91 | 6 | $15.08 | 39% | $6.90 |
| Bulk orders for orgs | $32 | 24 | $1.33 | 4% | $11.40 |

\*Packs use up the stress balls first, leaving about 60 mochis unsold.

**Winner: the Finals Drop menu, sold as a pre-order with campus pickup.** It ties for the most profit (the whole batch sold, about $171 in sales) in the fewest hours and almost always sells out before break. Single-product models leave stock stranded because they use mochis and stress balls in a fixed ratio; a mixed menu soaks up both. Dorm delivery adds about $34 but doubles your hours (about $4/hour for the extra time), so it's offered as an option on the storefront and you can turn it off.
