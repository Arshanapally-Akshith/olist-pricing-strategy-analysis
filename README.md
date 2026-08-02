# Olist Pricing Strategy Analysis

End-to-end pricing analytics project on two years of real Brazilian marketplace transactions —
from raw data to a statistically grounded pricing recommendation, backed by a Power BI dashboard
and a business-facing report.

## Project Overview

This project analyzes ~108,660 purchased items across 73 product categories on the Olist
marketplace to answer a concrete pricing question: **how sensitive is demand to price, and what
would a realistic price change do to revenue?** The workflow moves from raw data cleaning through
exploratory analysis, statistical elasticity modeling, and a bootstrapped revenue simulation, ending
in a specific, confidence-bounded pricing recommendation for one product category — presented both
as a notebook-based technical analysis and as a two-page Power BI dashboard for a non-technical
audience.

## Business Problem

Sellers on the Olist marketplace set prices without a clear, data-driven view of two things: how
much sales volume actually responds to price changes, and how much shipping cost adds on top of the
listed price the customer really pays. This project quantifies both, for a small set of categories
with enough historical price variation to support a reliable estimate, and turns the result into a
specific, testable pricing recommendation rather than a general observation.

## Dataset

- **Source:** [Olist Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) (Kaggle) — real, anonymized marketplace orders.
- **Period:** September 2016 – August 2018.
- **Scope after cleaning:** 108,660 delivered order items, 73 product categories, price/freight/category/seller/customer/date fields.

Raw CSVs are not included in this repository (kept lean for GitHub). To reproduce the analysis,
download the dataset from Kaggle and place the CSVs in `data/raw/` before running the notebook.

## Tech Stack

| Purpose | Tools |
|---|---|
| Data cleaning & analysis | Python 3.11, pandas, numpy |
| Statistical modeling | statsmodels (OLS regression), scipy (bootstrap/CI) |
| Visualization | matplotlib |
| Environment | Jupyter Notebook |
| Dashboard | Power BI Desktop |

## Project Workflow

1. **Dataset Understanding** — explored each raw table's shape, keys, and data quality before touching anything.
2. **Data Cleaning** — filtered to delivered orders, resolved category/translation gaps, joined into one analysis-ready table.
3. **Exploratory Analysis** — business-focused EDA on category concentration, freight impact, and price patterns.
4. **Price Elasticity Modeling** — log-log OLS regression per category (`log(qty) ~ log(price) + month`) on a product-month panel, with full diagnostics.
5. **Pricing Simulation** — bootstrapped (2,000-resample) revenue-impact simulation for ±5%/±10% price changes on the strongest candidate category.
6. **Executive Report & Dashboard** — a plain-language business report and a 2-page Power BI dashboard built from exported, pre-computed summary tables (no re-analysis inside Power BI).

## Key Findings

- **Demand is concentrated:** the top 10 of 73 categories drive ~65% of order volume and ~63% of revenue.
- **Freight is economically material:** it adds an average of ~32% on top of the listed item price across categories, and in some categories exceeds the item's price outright.
- **Price elasticity by category** (log-log regression, 95% CI via robust SE):

  | Category | Elasticity | Significant? |
  |---|---|---|
  | Garden Tools | −0.106 | Yes |
  | Electronics | −0.090 | Yes |
  | Housewares | −0.022 | Yes (negligible effect) |
  | Telephony | +0.026 | No — inconclusive |

- **Demand is inelastic** where a reliable signal exists — quantity barely responds to price, so discounting tends to lose revenue rather than gain it.
- Four product categories with sufficient historical price variation were modeled (Garden Tools, Electronics, Housewares, and Telephony). Garden Tools was selected for the pricing simulation because it showed the largest statistically significant elasticity estimate among the analyzed categories. Electronics also exhibited a meaningful signal, while Housewares had only a negligible economic effect and Telephony's estimate was not statistically significant.
  
- **Recommendation:** pilot a **+5% price increase on Garden Tools**, the category with the clearest, largest reliable elasticity signal. Bootstrapped projection: **+4.5% revenue** (95% CI: +4.3% to +4.6%).

Full reasoning, diagnostics, and caveats are in the notebook and in `report/executive_summary.md`.

## Repository Structure

```
olist-pricing-strategy-analysis/
├── notebook/
│   └── olist_pricing_analysis.ipynb     # full technical analysis, phases 1-5
├── scripts/
│   └── export_dashboard_data.py         # reproduces the dashboard_data/ CSVs from the cleaned dataset
├── output/
│   ├── cleaned_data/                    # analysis-ready dataset (Phase 2 output)
│   └── dashboard_data/                  # lean summary CSVs feeding the Power BI dashboard
├── powerbi/
│   └── power_bi_dashboard.pbix          # 2-page dashboard
├── report/
│   └── executive_summary.md             # non-technical business report
├── assets/
│   ├── page1.png / page2.png            # dashboard screenshots
└── README.md
```

## Dashboard

Two-page Power BI dashboard, built only from the exported CSVs in `output/dashboard_data/` — no
statistical calculations are re-derived inside Power BI.

**Page 1 — Business Overview: Categories & Freight**
Revenue/volume by category, price-vs-volume by category, and freight ratio by category, with
category and order-volume slicers.

![Business Overview: Categories & Freight](assets/page1.png)

**Page 2 — Pricing Elasticity & Simulation**
The elasticity-by-category comparison, the Garden Tools revenue-impact simulation with confidence
intervals, and the headline pricing recommendation.

![Pricing Elasticity & Simulation](assets/page2.png)

## How to Run the Notebook

```bash
git clone https://github.com/Arshanapally-Akshith/olist-pricing-strategy-analysis
cd olist-pricing-strategy-analysis

# 1. Download the Olist dataset from Kaggle and place the CSVs in data/raw/

# 2. Install dependencies
pip install pandas numpy matplotlib statsmodels scipy jupyter ipykernel

# 3. Launch and run top-to-bottom
jupyter notebook notebook/olist_pricing_analysis.ipynb
```

To regenerate the dashboard CSVs from the cleaned dataset (already produced by the notebook), run:

```bash
cd scripts
python export_dashboard_data.py
```

## Future Improvements

- Extend the elasticity/simulation work to **effective price** (listed price + freight), not listed price alone.
- Add a category-month time series export so the dashboard can show a true price/quantity trend, not just a cross-category snapshot.
- Run the bootstrap revenue simulation for a second category (e.g. Electronics) to support comparing pilot candidates.
- Move from observational elasticity to a **controlled price experiment** (staged rollout or A/B test) for a causal estimate, addressing the endogeneity limitations documented in the notebook.
- Automate the raw-data → cleaned-data → dashboard-data pipeline as a scheduled job rather than a manual notebook run.
