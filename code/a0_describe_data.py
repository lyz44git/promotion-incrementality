"""Descriptive statistics for the data section of the README (added in version 2, after the plan).

Pooled descriptions of both datasets: sample sizes, covariate distributions, coverage and campaign structure. Nothing
here compares treated with untreated customers, and no estimate in the README depends on this script.
Run from the project root: python3 -I code/a0_describe_data.py
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from jsonio import write_json  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
I = ROOT / "data" / "interim"
out = {}

# ---------- A. Hillstrom e-mail test ----------
h = pd.read_csv(ROOT / "data" / "raw" / "hillstrom" / "hillstrom_2008.03.20.csv")
buyers = h[h.conversion == 1]
out["hillstrom"] = {
    "customers": len(h),
    "arms": h.segment.value_counts().to_dict(),
    "recency_months": {"min": int(h.recency.min()), "median": float(h.recency.median()), "max": int(h.recency.max())},
    "prior_year_spend": {"mean": round(float(h.history.mean()), 2), "median": round(float(h.history.median()), 2),
                         "min": round(float(h.history.min()), 2), "max": round(float(h.history.max()), 2)},
    "share_bought_mens": round(float(h.mens.mean()), 3),
    "share_bought_womens": round(float(h.womens.mean()), 3),
    "share_bought_both": round(float(((h.mens == 1) & (h.womens == 1)).mean()), 3),
    "share_bought_neither": round(float(((h.mens == 0) & (h.womens == 0)).mean()), 3),
    "customers_bought_neither": int(((h.mens == 0) & (h.womens == 0)).sum()),
    "history_segment_shares": h.history_segment.value_counts(normalize=True).sort_index().round(3).to_dict(),
    "share_new_customer": round(float(h.newbie.mean()), 3),
    "zip_code_shares": h.zip_code.value_counts(normalize=True).round(3).to_dict(),
    "channel_shares": h.channel.value_counts(normalize=True).round(3).to_dict(),
    "pooled_visit_rate": round(float(h.visit.mean()), 4),
    "pooled_conversion_rate": round(float(h.conversion.mean()), 4),
    "buyers": len(buyers),
    "spend_among_buyers": {"mean": round(float(buyers.spend.mean()), 2), "median": round(float(buyers.spend.median()), 2),
                           "max": round(float(buyers.spend.max()), 2)},
}

# ---------- B. The Complete Journey ----------
tr = pd.read_parquet(I / "transactions.parquet")
cd = pd.read_parquet(I / "campaign_descriptions.parquet")
ca = pd.read_parquet(I / "campaigns.parquet")
cp = pd.read_parquet(I / "coupons.parquet")
cr = pd.read_parquet(I / "coupon_redemptions.parquet")
pr = pd.read_parquet(I / "products.parquet")
dm = pd.read_parquet(I / "demographics.parquet")

days = (pd.to_datetime(tr.transaction_timestamp.str[:10]).max()
        - pd.to_datetime(tr.transaction_timestamp.str[:10]).min()).days + 1
weekly = tr.groupby("household_id").sales_value.sum() / (days / 7)
cd["days_inclusive"] = (pd.to_datetime(cd.end_date) - pd.to_datetime(cd.start_date)).dt.days + 1
per_hh = ca.groupby("household_id").size()
out["complete_journey"] = {
    "transaction_lines": len(tr),
    "households": int(tr.household_id.nunique()),
    "stores": int(tr.store_id.nunique()),
    "baskets": int(tr.basket_id.nunique()),
    "products_bought": int(tr.product_id.nunique()),
    "products_in_product_table": len(pr),
    "distinct_product_ids_in_product_table": int(pr.product_id.nunique()),
    "households_with_demographics": len(dm),
    "distinct_households_in_demographics": int(dm.household_id.nunique()),
    "days_covered": int(days),
    "first_transaction_date": str(pd.to_datetime(tr.transaction_timestamp.str[:10]).min().date()),
    "last_transaction_date": str(pd.to_datetime(tr.transaction_timestamp.str[:10]).max().date()),
    "products_bought_not_in_product_table": int((~tr.product_id.drop_duplicates().isin(pr.product_id)).sum()),
    "sales_value_total": round(float(tr.sales_value.sum())),
    "retail_disc_total": round(float(tr.retail_disc.sum())),
    "coupon_disc_total": round(float(tr.coupon_disc.sum())),
    "coupon_match_disc_total": round(float(tr.coupon_match_disc.sum())),
    "coupon_disc_share_of_sales": round(float(tr.coupon_disc.sum() / tr.sales_value.sum()), 4),
    "weekly_spend_per_household": {"mean": round(float(weekly.mean()), 1), "median": round(float(weekly.median()), 1)},
    "campaigns_by_type": cd.campaign_type.value_counts().sort_index().to_dict(),
    "campaign_days_inclusive_by_type": {t: {"min": int(g.min()), "max": int(g.max())}
                                        for t, g in cd.groupby("campaign_type").days_inclusive},
    "coupon_codes_per_campaign_by_type": {t: {"min": int(g.min()), "max": int(g.max())} for t, g in
                                          cp.merge(cd[["campaign_id", "campaign_type"]], on="campaign_id")
                                          .groupby(["campaign_type", "campaign_id"]).coupon_upc.nunique()
                                          .groupby(level=0)},
    "campaigns_starting_2016": sorted(int(c) for c in cd.loc[pd.to_datetime(cd.start_date).dt.year == 2016, "campaign_id"]),
    "campaigns_ending_2018": sorted(int(c) for c in cd.loc[pd.to_datetime(cd.end_date).dt.year == 2018, "campaign_id"]),
    "receipts_by_type": ca.merge(cd, on="campaign_id").campaign_type.value_counts().sort_index().to_dict(),
    "campaigns_per_targeted_household": {"mean": round(float(per_hh.mean()), 1), "median": float(per_hh.median()),
                                         "max": int(per_hh.max())},
    "coupon_rows": len(cp),
    "coupon_rows_unique": len(cp.drop_duplicates()),
    "coupon_upcs": int(cp.coupon_upc.nunique()),
    "redemptions": len(cr),
    "redeeming_households": int(cr.household_id.nunique()),
    "redemptions_by_type": cr.merge(cd, on="campaign_id").campaign_type.value_counts().sort_index().to_dict(),
}

write_json(ROOT / "results" / "a0_data_description.json", out)
print("wrote results/a0_data_description.json")
