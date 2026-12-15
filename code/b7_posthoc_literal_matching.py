"""POST HOC (added after the sixth review, 2026-12-14; not in the analysis plan): the per-dollar ratio under the
plan's literal matching wording.

The plan values a redemption at coupon_disc + coupon_match_disc on the household's same-day lines of covered
products. The main rule in b1 also requires coupon_disc > 0. The pre-plan check used coupon_disc != 0 and
reported no negative manufacturer coupon discounts. Without the filter, a redemption matched only to covered
lines with zero coupon discounts enters the campaign mean at $0 in these data. This script rebuilds the value under
the literal wording, with the same de-duplication, shared-line rule and two-level imputation, maps it onto the same
household-stack-weeks as b1, and re-estimates the planned weekly ratio, the ratio by third of pre-window spend and
its top - bottom difference (P2), on the same household cluster bootstrap draws (same seed and household set).

Inputs: b1's load() reads transactions, campaign_descriptions, campaigns, coupons and coupon_redemptions in
data/interim/. Also required are data/derived/panel.parquet, data/derived/hh_stack.parquet, results/b1_stacks.csv
and results/b2_estimates.json.
Checks: the current rule, rebuilt here, must reproduce b1's coupon_campaign column and b2's ratios (all treated
households, each third, and P2). Writes results/b7_posthoc_literal_matching.json. Run from the project root after b1
and b2:
python3 -I code/b7_posthoc_literal_matching.py
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from stacked import Stacked, ci  # noqa: E402
from jsonio import write_json  # noqa: E402
from b1_build_panel import load, value_redemptions  # noqa: E402
from b2_estimate import ratio_summary, qci  # noqa: E402

CFG = json.loads((ROOT / "code" / "config.json").read_text())
B, SEED, PRE = CFG["complete_journey"]["bootstrap_draws"], CFG["seed"], CFG["complete_journey"]["pre_weeks"]


def weekly(cr, st, hs):
    """Campaign coupon value per household-stack-week (k = week since the stack's start), as in b1."""
    red = cr.groupby(["household_id", "redemption_date"])["value"].sum().reset_index()
    out = []
    for r in st.itertuples():
        s = pd.Timestamp(r.start)
        w0, w1 = s - pd.Timedelta(days=7 * PRE), pd.Timestamp(r.window_end)
        hh = hs.loc[hs["stack"] == r.stack, "household_id"]
        x = red[(red["redemption_date"] >= w0) & (red["redemption_date"] <= w1) & red["household_id"].isin(hh)].copy()
        x["k"] = ((x["redemption_date"] - s).dt.days // 7).astype(int)
        x["stack"] = r.stack
        out.append(x.groupby(["stack", "household_id", "k"])["value"].sum())
    return pd.concat(out)


def main():
    tr, cd, ca, cp, cr0 = load()
    val = {}
    for name, flag in [("current", True), ("literal", False)]:
        cr, info = value_redemptions(tr, cp, cr0.copy(), positive_discount_only=flag)
        val[name] = (cr, info)
    st = pd.read_csv(ROOT / "results" / "b1_stacks.csv")
    st = st[st["feasible"]]
    hs = pd.read_parquet(ROOT / "data" / "derived" / "hh_stack.parquet")
    p = pd.read_parquet(ROOT / "data" / "derived" / "panel.parquet",
                        columns=["stack", "household_id", "k", "period", "spend", "coupon_campaign"])
    key = ["stack", "household_id", "k"]
    p = p.set_index(key)
    for name in val:
        p[f"cc_{name}"] = weekly(val[name][0], st, hs).reindex(p.index).fillna(0.0).to_numpy()
    rebuild_gap = float((p["cc_current"] - p["coupon_campaign"]).abs().max())
    assert rebuild_gap < 1e-9, rebuild_gap
    p = p.reset_index()

    # redemptions by treated households in their first campaign window: how each is valued under the two rules
    D = st.set_index("stack")["D_weeks"]
    a = hs.copy()
    win = []
    for name in val:
        cr = val[name][0]
        for r in st.itertuples():
            s = pd.Timestamp(r.start)
            hh = a.loc[(a["stack"] == r.stack) & a["treated"], "household_id"]
            x = cr[cr["household_id"].isin(hh) & (cr["redemption_date"] >= s)
                   & (cr["redemption_date"] < s + pd.Timedelta(days=7 * int(r.D_weeks)))]
            win.append({"rule": name, "n": len(x), "matched": int(x["linked"].sum()),
                        "matched_at_zero": int((x["linked"] & (x["value"] == 0)).sum()),
                        "value": float(x["value"].sum()),
                        "imputed_value": float(x.loc[~x["linked"], "value"].sum())})
    win = pd.DataFrame(win).groupby("rule").sum()

    # household-stack changes from the pre window to the campaign window, per week (as in b2)
    pm = p.groupby(["stack", "household_id", "period"])[["spend", "cc_current", "cc_literal"]].mean().unstack("period")
    pm.columns = [f"{o}|{per}" for o, per in pm.columns]
    f = a.set_index(["stack", "household_id"]).join(pm, how="left").reset_index()
    names = ["spend", "cc_current", "cc_literal"]
    delta = np.column_stack([f[f"{o}|during"] - f[f"{o}|pre"] for o in names]).astype(float)
    Dm = f["stack"].map(D).to_numpy()
    level = np.column_stack([f[f"{o}|during"] * (Dm if o != "spend" else 1) for o in names]).astype(float)
    assert np.isfinite(delta).all()

    def fit(cell, groups=None):
        m = Stacked(cell, f["treated"].to_numpy(), f["household_id"].to_numpy(), delta, level)
        if groups is not None:
            m.set_groups(groups)
        att, tm = m.estimate()
        batt, btm = m.bootstrap(B, SEED)
        return att, tm, batt

    def ratios(att, tm, batt, g=0):
        res, draws = {}, {}
        for den in ["current", "literal"]:
            j = names.index(f"cc_{den}")
            with np.errstate(divide="ignore", invalid="ignore"):
                r = batt[:, g, 0] / batt[:, g, j]
            res[den] = {"weekly_coupon_value_difference": {"est": float(att[g, j]),
                                                           "ci": [float(x) for x in ci(batt[:, g, j])]},
                        "treated_mean_coupon_value_over_window": float(tm[g, j]),
                        "ratio": ratio_summary(att[g, 0] / att[g, j], r, batt[:, g, j])}
            draws[den] = r
        return res, draws

    out = {"note": "post hoc; not in the analysis plan",
           "valuation": {n: {k: v[1][k] for k in ["redemptions", "linked", "mean_linked_value", "total_value"]}
                         for n, v in val.items()},
           "rebuild_check_max_abs_gap_current_rule": rebuild_gap,
           "first_window_redemptions_by_treated": win.to_dict(orient="index")}
    att, tm, batt = fit(f["stack"].astype(str).to_numpy())
    out["main"], _ = ratios(att, tm, batt)
    out["main"]["weekly_spend_difference"] = {"est": float(att[0, 0]), "ci": [float(x) for x in ci(batt[:, 0, 0])]}
    b2_all = json.loads((ROOT / "results" / "b2_estimates.json").read_text())

    def same_as_b2(mine, theirs):
        """Compare point estimates and endpoints for the published data, where null endpoints are unbounded."""
        assert abs(mine["est"] - theirs["est"]) < 1e-9, (mine, theirs)
        for x, y in zip(mine["ci"], theirs["ci"]):
            assert (x is None and y is None) or (np.isinf(x) and y is None) or abs(x - y) < 1e-9, (mine, theirs)

    same_as_b2(out["main"]["current"]["ratio"], b2_all["main"]["ratio_spend_per_coupon_dollar"])

    cell = (f["stack"].astype(str) + "_" + f["tercile"].astype(str)).to_numpy()
    att, tm, batt = fit(cell, f["tercile"].to_numpy() - 1)
    dr = {}
    for g in range(3):
        out[f"tercile_{g + 1}"], dr[g + 1] = ratios(att, tm, batt, g)
        same_as_b2(out[f"tercile_{g + 1}"]["current"]["ratio"], b2_all[f"tercile_{g + 1}"]["ratio_spend_per_coupon_dollar"])
    out["P2_ratio_top_minus_bottom"] = {}
    for den in ["current", "literal"]:
        with np.errstate(invalid="ignore"):
            d = dr[3][den] - dr[1][den]
        lo, hi = qci(d)
        out["P2_ratio_top_minus_bottom"][den] = {
            "est": out["tercile_3"][den]["ratio"]["est"] - out["tercile_1"][den]["ratio"]["est"], "ci": [lo, hi],
            "ci_unbounded": [bool(np.isinf(lo)), bool(np.isinf(hi))],
            "share_draws_not_finite": float((~np.isfinite(d)).mean())}
        if np.isnan(lo):
            out["P2_ratio_top_minus_bottom"][den]["ci_status"] = "not computable: every draw is undefined (0/0)"
    same_as_b2(out["P2_ratio_top_minus_bottom"]["current"], b2_all["P2_ratio_top_minus_bottom"])
    write_json(ROOT / "results" / "b7_posthoc_literal_matching.json", out)
    print(json.dumps({k: out[k] for k in ["valuation", "first_window_redemptions_by_treated"]}, indent=1))
    for k in ["main", "tercile_1", "tercile_2", "tercile_3"]:
        for den in ["current", "literal"]:
            r = out[k][den]
            print(k, den, "den", round(r["weekly_coupon_value_difference"]["est"], 4),
                  "ratio", round(r["ratio"]["est"], 2), [None if x is None else round(x, 1) for x in r["ratio"]["ci"]],
                  "den<=0", r["ratio"]["share_draws_denominator_le_0"])
    print("P2", out["P2_ratio_top_minus_bottom"])


if __name__ == "__main__":
    main()
