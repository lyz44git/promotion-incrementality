"""Structural checks run before the analysis plan was fixed.

Only variable meanings, coverage, timing and linkage are checked here. No outcome is compared between households
that did and did not receive a campaign, and no outcome is compared across the Hillstrom arms.
Run from the project root: python3 -I code/s01_verify_structure.py
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
I = ROOT / "data" / "interim"
out = {}

tr = pd.read_parquet(I / "transactions.parquet")
tr["date"] = pd.to_datetime(tr["transaction_timestamp"].str[:10])
cd = pd.read_parquet(I / "campaign_descriptions.parquet")
ca = pd.read_parquet(I / "campaigns.parquet")
cp = pd.read_parquet(I / "coupons.parquet")
cr = pd.read_parquet(I / "coupon_redemptions.parquet")

out["transactions"] = {
    "rows": len(tr),
    "households": int(tr.household_id.nunique()),
    "date_min": str(tr.date.min().date()),
    "date_max": str(tr.date.max().date()),
    "columns": list(tr.columns),
    "sales_value_negative_share": float((tr.sales_value < 0).mean()),
    "retail_disc_sign": {"neg": float((tr.retail_disc < 0).mean()), "pos": float((tr.retail_disc > 0).mean())},
    "coupon_disc_sign": {"neg": float((tr.coupon_disc < 0).mean()), "pos": float((tr.coupon_disc > 0).mean())},
    "coupon_match_disc_sign": {"neg": float((tr.coupon_match_disc < 0).mean()),
                               "pos": float((tr.coupon_match_disc > 0).mean())},
    "lines_with_coupon_disc": int((tr.coupon_disc != 0).sum()),
    "lines_with_coupon_match_disc": int((tr.coupon_match_disc != 0).sum()),
    "match_only_when_coupon": int(((tr.coupon_match_disc != 0) & (tr.coupon_disc == 0)).sum()),
}

ca = ca.merge(cd, on="campaign_id")
ca["start_date"] = pd.to_datetime(ca.start_date)
ca["end_date"] = pd.to_datetime(ca.end_date)
first = ca.groupby("household_id").start_date.min()
hh_all = set(tr.household_id.unique())
out["campaigns"] = {
    "receipts": len(ca),
    "households_any_campaign": int(ca.household_id.nunique()),
    "households_in_transactions_never_campaign": len(hh_all - set(ca.household_id)),
    "campaign_households_not_in_transactions": len(set(ca.household_id) - hh_all),
    "first_campaign_before_2017": int((first < "2017-01-01").sum()),
    "first_campaign_month_counts": first.dt.to_period("M").astype(str).value_counts().sort_index().to_dict(),
    "campaign_length_days": (cd.assign(L=(pd.to_datetime(cd.end_date) - pd.to_datetime(cd.start_date)).dt.days)
                             .set_index("campaign_id").L.to_dict()),
    "products_per_campaign": cp.groupby("campaign_id").product_id.nunique().to_dict(),
    "coupons_per_campaign": cp.groupby("campaign_id").coupon_upc.nunique().to_dict(),
}

# Link campaign coupon redemptions to transaction lines: same household and date, product covered by the coupon,
# and a non-zero manufacturer coupon discount on the line.
cr["redemption_date"] = pd.to_datetime(cr.redemption_date)
link = (cr.merge(cp[["coupon_upc", "campaign_id", "product_id"]], on=["coupon_upc", "campaign_id"])
          .merge(tr[["household_id", "date", "product_id", "coupon_disc", "coupon_match_disc", "sales_value"]],
                 left_on=["household_id", "redemption_date", "product_id"],
                 right_on=["household_id", "date", "product_id"]))
link_c = link[link.coupon_disc != 0]
n_red = len(cr)
red_key = ["household_id", "coupon_upc", "campaign_id", "redemption_date"]
matched = link_c.drop_duplicates(red_key)
out["redemption_link"] = {
    "redemptions": n_red,
    "redemption_date_min": str(cr.redemption_date.min().date()),
    "redemption_date_max": str(cr.redemption_date.max().date()),
    "redemptions_linked_to_a_coupon_line": len(matched),
    "share_linked": len(matched) / n_red,
    "lines_per_linked_redemption_mean": float(link_c.groupby(red_key).size().mean()),
    "redeeming_households": int(cr.household_id.nunique()),
    "redemptions_by_households_without_campaign_receipt": int(
        (~cr.set_index(["household_id", "campaign_id"]).index.isin(
            ca.set_index(["household_id", "campaign_id"]).index)).sum()),
    "redemptions_outside_campaign_dates": int(
        cr.merge(cd, on="campaign_id").pipe(
            lambda d: ((d.redemption_date < pd.to_datetime(d.start_date)) |
                       (d.redemption_date > pd.to_datetime(d.end_date))).sum())),
}

# Pooled (all households) weekly spend scale, used only to size windows and groups.
hw = tr.groupby(["household_id", pd.Grouper(key="date", freq="W-SUN")]).sales_value.sum()
out["pooled_scale"] = {
    "household_weeks_with_purchase": int(len(hw)),
    "mean_spend_per_household_week_with_purchase": float(hw.mean()),
    "total_coupon_disc_all_lines": float(tr.coupon_disc.sum()),
    "total_coupon_match_disc_all_lines": float(tr.coupon_match_disc.sum()),
    "total_sales_value": float(tr.sales_value.sum()),
}

h = pd.read_csv(ROOT / "data" / "raw" / "hillstrom" / "hillstrom_2008.03.20.csv")
out["hillstrom"] = {
    "rows": len(h),
    "columns": list(h.columns),
    "arm_counts": h.segment.value_counts().to_dict(),
    "history_quantiles": h.history.quantile([0, .25, 1 / 3, .5, 2 / 3, .75, 1]).round(2).to_dict(),
    "history_segment_counts": h.history_segment.value_counts().sort_index().to_dict(),
    "missing": int(h.isna().sum().sum()),
}

def default(o):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    return str(o)

(ROOT / "results").mkdir(exist_ok=True)
(ROOT / "results" / "s01_structure.json").write_text(json.dumps(out, indent=2, default=default))
print(json.dumps(out, indent=2, default=default))
