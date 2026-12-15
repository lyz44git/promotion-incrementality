"""Implementation checks added after the fourth review (2026-12-14, extended after the fifth); not in the analysis
plan. No new main estimates: the only estimate recomputed is the post hoc within-third placebo point estimate, with
the tie order reversed.

Writes results/b6_implementation_checks.json so the claims in docs/02_deviations.md can be verified from the
repository:
 1. The full campaign calendar (27 campaigns, inclusive lengths).
 2. Same-day campaigns: for each usable stack, the campaigns starting on its date in the full calendar against the
    campaigns the code uses (those received by the households first targeted that day), and the window length in
    weeks under each set.
 3. Window length: for every first-campaign date in results/b1_stacks.csv, the weeks the code used (D_weeks) against
    whole weeks from inclusive campaign length (end - start + 1) and from exclusive length (end - start).
 4. Ties in the spend thirds: rank(method="first") breaks ties by row order. For each usable stack, the number of
    household-stacks whose spend value is shared across a cut point, for the main analysis (8 pre weeks) and for
    the post hoc placebo (weeks -8..-5, both samples), and the placebo point estimates with the tie order reversed
    (point estimates only; the intervals were not recomputed).
 5. Redemption matching: how many redemptions share a matched line with another, and how many unmatched redemptions
    have a same-day purchase of a covered product without a manufacturer coupon discount, which the code excludes
    (coupon_disc > 0) and the plan's wording does not.
Run from the project root after b1: python3 -I code/b6_implementation_checks.py
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from stacked import Stacked  # noqa: E402
from jsonio import write_json  # noqa: E402

I, D, RES = ROOT / "data" / "interim", ROOT / "data" / "derived", ROOT / "results"


def thirds(x):
    return pd.qcut(x.rank(method="first"), 3, labels=[1, 2, 3]).astype(int)


def ties_across_cuts(df, col):
    out = {}
    for s, g in df.groupby("stack"):
        t = thirds(g[col])
        n_tied = int(sum(m.sum() for v in g[col].unique()
                         if t[(m := (g[col] == v).to_numpy())].nunique() > 1))
        out[int(s)] = {"n": int(len(g)), "share_zero": round(float((g[col] == 0).mean()), 3),
                       "n_tied_across_a_cut": n_tied}
    return out


def placebo_within_third(a, reverse=False):
    b = a.iloc[::-1] if reverse else a
    b = b.assign(tercile=b.groupby("stack")["base"].transform(thirds))
    cell = (b["stack"].astype(str) + "_" + b["tercile"].astype(str)).to_numpy()
    m = Stacked(cell, b["treated"].to_numpy(), b["household_id"].to_numpy(),
                (b["placebo_post"] - b["base"]).to_numpy()[:, None], b[["placebo_post"]].to_numpy())
    return float(m.estimate()[0][0, 0])


def redemption_matching():
    tr = pd.read_parquet(I / "transactions.parquet",
                         columns=["household_id", "transaction_timestamp", "product_id", "coupon_disc",
                                  "coupon_match_disc"]).reset_index(drop=True)
    tr["date"] = pd.to_datetime(tr["transaction_timestamp"].str[:10])
    tr["line_id"] = tr.index
    cp = pd.read_parquet(I / "coupons.parquet").drop_duplicates(["coupon_upc", "campaign_id", "product_id"])
    cr = pd.read_parquet(I / "coupon_redemptions.parquet").reset_index(drop=True)
    cr["redemption_date"] = pd.to_datetime(cr["redemption_date"])
    cr["red_id"] = cr.index
    link = (cr.merge(cp, on=["coupon_upc", "campaign_id"])
              .merge(tr, left_on=["household_id", "redemption_date", "product_id"],
                     right_on=["household_id", "date", "product_id"])
              .drop_duplicates(["red_id", "line_id"]))
    pos = link[link["coupon_disc"] > 0]
    per_line = pos.groupby("line_id")["red_id"].nunique()
    unmatched = set(cr["red_id"]) - set(pos["red_id"])
    zero = link[link["red_id"].isin(unmatched)]
    # The plan's wording without the coupon_disc > 0 condition: every same-day covered line counts, so these
    # redemptions would be matched at $0 instead of imputed. Descriptive only; no ratio is estimated under it.
    v = (link["coupon_disc"] + link["coupon_match_disc"]).groupby(link["red_id"]).sum()
    lit = cr.merge(v.rename("value"), left_on="red_id", right_index=True, how="left")
    lit["linked"] = lit["value"].notna()
    camp = lit.groupby("campaign_id")["value"].mean()
    lit["value"] = lit["value"].fillna(lit["campaign_id"].map(camp)).fillna(lit.loc[lit["linked"], "value"].mean())
    return {"redemptions": int(len(cr)), "matched_with_coupon_disc_gt_0": int(pos["red_id"].nunique()),
            "links_with_coupon_disc_gt_0": int(len(pos)), "distinct_matched_lines": int(len(per_line)),
            "matched_lines_by_number_of_redemptions": {str(k): int(v) for k, v in per_line.value_counts().sort_index().items()},
            "unmatched_with_a_same_day_covered_line_without_coupon_disc": int(zero["red_id"].nunique()),
            "coupon_disc_plus_match_on_those_lines": round(float((zero["coupon_disc"] + zero["coupon_match_disc"]).sum()), 2),
            "plan_wording_without_the_condition": {"matched": int(lit["linked"].sum()),
                                                   "mean_matched_value": round(float(lit.loc[lit["linked"], "value"].mean()), 4),
                                                   "total_value": round(float(lit["value"].sum()), 2)}}


def main():
    cd = pd.read_parquet(I / "campaign_descriptions.parquet")
    for c in ["start_date", "end_date"]:
        cd[c] = pd.to_datetime(cd[c])
    cd["len_days_inclusive"] = (cd["end_date"] - cd["start_date"]).dt.days + 1
    cd["campaign_id"] = cd["campaign_id"].astype(int)
    out = {"calendar": [{"campaign_id": int(r.campaign_id), "type": r.campaign_type, "start": str(r.start_date.date()),
                         "end": str(r.end_date.date()), "len_days_inclusive": int(r.len_days_inclusive)}
                        for r in cd.sort_values(["start_date", "campaign_id"]).itertuples()]}

    L = cd.set_index("campaign_id")["len_days_inclusive"]
    st_all = pd.read_csv(RES / "b1_stacks.csv")
    window = []
    for r in st_all.itertuples():
        used = sorted(int(c) for c in str(r.campaigns).split(","))
        incl = int(L[used].max())
        window.append({"stack": int(r.stack), "start": r.start, "feasible": bool(r.feasible),
                       "n_treated": None if pd.isna(r.n_treated) else int(r.n_treated), "D_weeks_used": int(r.D_weeks),
                       "D_weeks_inclusive": int(np.ceil(incl / 7)), "D_weeks_exclusive": int(np.ceil((incl - 1) / 7))})
    st = st_all[st_all["feasible"]]
    same_day = []
    for r in st.itertuples():
        used = sorted(int(c) for c in str(r.campaigns).split(","))
        all_s = sorted(int(c) for c in cd.loc[cd["start_date"] == pd.Timestamp(r.start), "campaign_id"])
        same_day.append({"stack": int(r.stack), "start": r.start, "campaigns_used": used,
                         "campaigns_starting_that_day": all_s, "identical": used == all_s,
                         "D_weeks_used": int(r.D_weeks),
                         "D_weeks_all_same_day": int(np.ceil(L[all_s].max() / 7))})
    out["same_day_campaigns"] = {"all_identical": all(x["identical"] for x in same_day), "by_stack": same_day}
    out["window_length"] = {
        "all_stacks_use_inclusive_length": all(w["D_weeks_used"] == w["D_weeks_inclusive"] for w in window),
        "stacks_where_inclusive_length_adds_a_week": [w for w in window
                                                      if w["D_weeks_inclusive"] != w["D_weeks_exclusive"]]}
    out["redemption_matching"] = redemption_matching()

    hs = pd.read_parquet(D / "hh_stack.parquet")
    p = pd.read_parquet(D / "panel.parquet")
    p = p[p["k"] < 0]
    key = ["stack", "household_id"]
    a = p[p["k"] <= -5].groupby(key).agg(base=("spend", "mean"), treated=("treated", "first"))
    a["placebo_post"] = p[p["k"] >= -4].groupby(key)["spend"].mean()
    a = a.reset_index()
    act = a[a["base"] > 0]
    out["tercile_ties"] = {
        "main_analysis_pre8": ties_across_cuts(hs, "pre_mean_spend"),
        "placebo_main_sample_weeks_m8_m5": ties_across_cuts(a, "base"),
        "placebo_active_sample_weeks_m8_m5": ties_across_cuts(act, "base"),
        "placebo_within_third_point_estimate": {
            "main_sample": {"original_order": placebo_within_third(a), "reversed_order": placebo_within_third(a, True)},
            "active_sample": {"original_order": placebo_within_third(act),
                              "reversed_order": placebo_within_third(act, True)}}}
    write_json(RES / "b6_implementation_checks.json", out)
    tt = out["tercile_ties"]
    print("same-day sets identical in all usable stacks:", out["same_day_campaigns"]["all_identical"])
    print("window length:", out["window_length"])
    print("redemption matching:", out["redemption_matching"])
    for k in ["main_analysis_pre8", "placebo_main_sample_weeks_m8_m5", "placebo_active_sample_weeks_m8_m5"]:
        print(k, "tied across a cut:", sum(v["n_tied_across_a_cut"] for v in tt[k].values()),
              "max share zero:", max(v["share_zero"] for v in tt[k].values()))
    print("placebo within third:", tt["placebo_within_third_point_estimate"])


if __name__ == "__main__":
    main()
