"""Export lean, dashboard-ready CSVs from results already established in
olist_pricing_analysis.ipynb (Phases 3-5).

This script does not change or extend any analysis. Every computation here uses the
exact same data, formulas, category list, and random seed already validated in the
notebook (Phase 3's category/freight aggregates, Phase 4's per-category log-log
elasticity regressions, Phase 5's bootstrap revenue simulation for garden_tools).
It exists only because a notebook's kernel state cannot be reused from a separate
process — re-running this deterministic code reproduces, rather than recomputes,
those results, purely to reshape them into flat CSVs for Power BI. No new modeling,
no new categories, and no methodology changes happen here.

Output: ../output/dashboard_data/{category_summary, elasticity_results,
pricing_simulation_results}.csv
"""
import os

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

RAW_CLEANED = "../output/cleaned_data/olist_pricing_analysis_dataset.csv"
OUT_DIR = "../output/dashboard_data"
os.makedirs(OUT_DIR, exist_ok=True)

df = pd.read_csv(RAW_CLEANED)
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.to_period("M").astype(str)

# ---------------------------------------------------------------------------
# 1. category_summary.csv  — Phase 3 category + freight aggregates, all categories
# ---------------------------------------------------------------------------
df["freight_ratio"] = df["freight_value"] / df["price"]

category_summary = (
    df.groupby("product_category")
    .agg(
        order_items=("order_id", "size"),
        revenue=("price", "sum"),
        avg_price=("price", "mean"),
        avg_freight_value=("freight_value", "mean"),
        avg_freight_ratio=("freight_ratio", "mean"),
        price_cv=("price", lambda s: s.std() / s.mean()),
    )
    .reset_index()
    .sort_values("order_items", ascending=False)
)

category_summary = category_summary.round({
    "revenue": 2, "avg_price": 2, "avg_freight_value": 2, "avg_freight_ratio": 4, "price_cv": 4,
})
category_summary.to_csv(f"{OUT_DIR}/category_summary.csv", index=False)
print(f"category_summary.csv: {category_summary.shape[0]} rows x {category_summary.shape[1]} cols")

# ---------------------------------------------------------------------------
# 2. elasticity_results.csv — Phase 4 per-category regressions
# ---------------------------------------------------------------------------
CATEGORIES = ["electronics", "telephony", "garden_tools", "housewares"]


def build_panel(data: pd.DataFrame, category: str) -> pd.DataFrame:
    sub = data[data["product_category"] == category]
    panel = (
        sub.groupby(["product_id", "month"])
        .agg(qty=("order_id", "size"), avg_price=("price", "mean"))
        .reset_index()
    )
    panel["log_qty"] = np.log(panel["qty"])
    panel["log_price"] = np.log(panel["avg_price"])
    return panel


panels = {cat: build_panel(df, cat) for cat in CATEGORIES}
models = {
    cat: smf.ols("log_qty ~ log_price + C(month)", data=panel).fit(cov_type="HC1")
    for cat, panel in panels.items()
}

elasticity_rows = []
for cat, model in models.items():
    ci = model.conf_int().loc["log_price"]
    p = model.pvalues["log_price"]
    elasticity_rows.append({
        "product_category": cat,
        "n_obs": len(panels[cat]),
        "elasticity": model.params["log_price"],
        "ci_low": ci[0],
        "ci_high": ci[1],
        "p_value": p,
        "significant": bool(p < 0.05),
        "r_squared": model.rsquared,
    })

elasticity_results = pd.DataFrame(elasticity_rows).round({
    "elasticity": 4, "ci_low": 4, "ci_high": 4, "p_value": 4, "r_squared": 4,
})
elasticity_results.to_csv(f"{OUT_DIR}/elasticity_results.csv", index=False)
print(f"elasticity_results.csv: {elasticity_results.shape[0]} rows x {elasticity_results.shape[1]} cols")

# ---------------------------------------------------------------------------
# 3. pricing_simulation_results.csv — Phase 5 garden_tools scenario + bootstrap CIs
# ---------------------------------------------------------------------------
SIM_CATEGORY = "garden_tools"
PRICE_CHANGES = [-0.10, -0.05, 0.05, 0.10]

elasticity_hat = models[SIM_CATEGORY].params["log_price"]
baseline = df[df["product_category"] == SIM_CATEGORY]
baseline_qty = len(baseline)
baseline_avg_price = baseline["price"].mean()
baseline_revenue = baseline["price"].sum()

rng = np.random.default_rng(42)
panel = panels[SIM_CATEGORY]
n = len(panel)
N_BOOT = 2000
boot_elasticities = np.empty(N_BOOT)
for i in range(N_BOOT):
    sample = panel.iloc[rng.integers(0, n, n)]
    boot_elasticities[i] = smf.ols("log_qty ~ log_price + C(month)", data=sample).fit().params["log_price"]

sim_rows = []
for p in PRICE_CHANGES:
    qty_new = baseline_qty * (1 + p) ** elasticity_hat
    price_new = baseline_avg_price * (1 + p)
    rev_new = baseline_revenue * (1 + p) ** (1 + elasticity_hat)
    rev_delta_pct_boot = baseline_revenue * (1 + p) ** (1 + boot_elasticities) / baseline_revenue - 1

    sim_rows.append({
        "product_category": SIM_CATEGORY,
        "price_change_pct": p,
        "new_avg_price": price_new,
        "qty_change_pct": qty_new / baseline_qty - 1,
        "revenue_point": rev_new,
        "revenue_change_pct": rev_new / baseline_revenue - 1,
        "revenue_change_pct_ci_low": np.percentile(rev_delta_pct_boot, 2.5),
        "revenue_change_pct_ci_high": np.percentile(rev_delta_pct_boot, 97.5),
    })

pricing_simulation_results = pd.DataFrame(sim_rows).round({
    "new_avg_price": 2, "qty_change_pct": 4, "revenue_point": 2, "revenue_change_pct": 4,
    "revenue_change_pct_ci_low": 4, "revenue_change_pct_ci_high": 4,
})
pricing_simulation_results.to_csv(f"{OUT_DIR}/pricing_simulation_results.csv", index=False)
print(f"pricing_simulation_results.csv: {pricing_simulation_results.shape[0]} rows x {pricing_simulation_results.shape[1]} cols")

print("\nSanity check (should match notebook Phase 4/5 outputs):")
print(elasticity_results.round(3))
print(pricing_simulation_results.round(4))
