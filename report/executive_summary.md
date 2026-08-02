# Pricing Strategy Analysis — Executive Summary

**Prepared for:** Head of Pricing / Business Management
**Data period:** September 2016 – August 2018
**Source:** Olist marketplace transaction data (Brazil)

---

## Business Problem

Sellers on the Olist marketplace currently set prices without a clear, data-driven view of how
sensitive customer demand actually is to price changes, or how much shipping cost adds to what
customers really pay on top of the listed price. This creates two risks: discounting categories
where it won't grow revenue, and leaving money on the table in categories where demand would
tolerate a higher price.

This analysis uses two years of real transaction history to answer two questions:

1. How much does sales volume actually change when price changes, for our highest-potential
   product categories?
2. If we changed price by a realistic amount, what would we expect to happen to revenue — and how
   confident can we be in that estimate?

---

## Dataset

| | |
|---|---|
| Source | Olist Brazilian e-commerce marketplace (public dataset, real transactions) |
| Period covered | Sep 2016 – Aug 2018 |
| Items analyzed | 108,660 purchased items, across 73 product categories |
| Scope | Only completed (delivered) orders with a known product category are included |
| Fields used | Price, shipping (freight) cost, product category, seller/customer location, order date |

The raw data required cleaning before analysis: incomplete orders and a small number of products
with missing catalog information (about 3.5% of raw records) were excluded, with the reasoning
documented in the supporting notebook.

---

## Methodology (High Level)

1. **Cleaned and consolidated** nine raw data files into a single, analysis-ready table.
2. **Explored the data** to understand which categories drive the business, and how much shipping
   cost adds on top of listed price.
3. **Built statistical models** for four selected product categories to measure how sensitive sales
   volume is to price ("price elasticity") — chosen because they had enough historical price
   variation to produce a reliable read.
4. **Simulated pricing scenarios** (5% and 10% price moves, up and down) for the one category with
   the clearest signal, including a *confidence range* around the projected revenue impact —
   not just a single guess.

No machine learning or predictive modeling was used; this is a statistical analysis of historical
patterns.

---

## Key Findings

**1. The business is concentrated in a small number of categories.**
The top 10 of 73 categories account for roughly **65% of units sold** and **63% of revenue**. Any
pricing initiative gets more return on effort focused there than spread across the long tail.

**2. Shipping cost is a material, hidden add-on to price.**
Across all categories, shipping typically adds **23% on top of the listed item price** (and for
electronics, nearly **70%**). For about 1 in 28 items, shipping costs *more* than the item itself.
This wasn't yet factored into the pricing simulation below (see Next Steps) but should inform how
"the price" is thought about going forward.

**3. Demand is not very price-sensitive in the categories tested.**

| Category | Price sensitivity | What it means |
|---|---|---|
| Garden Tools | Low (statistically reliable) | A 10% price change moves volume by roughly 1% |
| Electronics | Low (statistically reliable) | Similar pattern to Garden Tools, slightly weaker |
| Housewares | Very low / negligible | Price barely moves volume in this category |
| Telephony | Inconclusive | Not enough evidence to draw a conclusion either way |

**4. Where demand is inelastic, price increases likely grow revenue more than discounts do.**
Because volume barely responds to price in these categories, a price cut mostly just gives away
margin, while a price increase mostly sticks as extra revenue — modeled in detail for Garden Tools
below.

---

## Pricing Recommendation

**Garden Tools** was selected for a detailed revenue simulation — it had the clearest, most
reliable price-sensitivity signal of the categories tested.

| Price change | Projected revenue impact | 95% confidence range |
|---|---|---|
| −10% | **−9.0%** | −9.3% to −8.7% |
| −5% | **−4.5%** | −4.6% to −4.3% |
| +5% | **+4.5%** | +4.3% to +4.6% |
| +10% | **+8.9%** | +8.6% to +9.2% |

**Recommendation: pilot a 5% price increase on a subset of Garden Tools products.**

- Discounting is not supported by this analysis — every discount scenario modeled loses revenue.
- A 5% (rather than 10%) increase is the more cautious first step, given the limitations below.
- Run it as a small, reversible pilot; measure actual results against the projected +4.5% before
  considering a larger or wider rollout.
- This recommendation applies to Garden Tools only — it should not be extended to other categories
  without running the same analysis for them specifically.

---

## Risks & Limitations

- **This is historical pattern analysis, not a controlled experiment.** We observed how price and
  sales moved together in the past; we did not test price changes directly. Other factors that
  happen to move with price (promotions, seasonality, competitor pricing) could be contributing to
  what looks like a price effect.
- **Price is only a small piece of what drives sales.** The statistical models explain a modest
  share of month-to-month sales variation — visibility, reviews, marketing, and stock levels likely
  matter more than price alone.
- **Results don't automatically transfer to other categories.** Telephony showed no reliable
  signal at all; Housewares showed almost none. Each category needs its own read before a pricing
  decision is made there.
- **This estimate is revenue, not profit**, and does not include shipping cost or margin — a
  revenue-positive move is not automatically a profit-positive one.
- **The confidence ranges shown reflect statistical sampling uncertainty only** — they do not
  guarantee the underlying relationship is exactly right, only how much the estimate would wobble
  if re-measured on similar data.

**Recommended approach given these limitations:** treat the numbers above as a well-supported
hypothesis worth testing in a small, reversible pilot — not as a guaranteed outcome to commit a
full rollout to.

---

## Next Steps

1. **Run the Garden Tools pilot** — a 5% price increase on a subset of products, with results
   compared against the +4.5% projection after 1–2 months.
2. **Extend the analysis to account for shipping cost** as part of the "real" price customers pay
   — flagged as material in this analysis but not yet built into the pricing simulation.
3. **Test additional categories** as more transaction history accumulates, particularly ones like
   Telephony where this round of analysis was inconclusive.
4. **Build the pricing dashboard** (in progress next) so category-level price, volume, and revenue
   trends are visible on an ongoing basis, not just as a one-time analysis.
5. **Consider a formal price-testing program** (staged or A/B price rollouts) to get a firmer,
   more reliable read on price sensitivity over time than historical-pattern analysis alone can
   provide.
