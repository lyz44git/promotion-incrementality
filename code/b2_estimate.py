"""Part B, step 2: stacked event study of first campaign receipt (The Complete Journey).

Plan: docs/01_analysis_plan.md, Part B. Run from the project root after b1: python3 -I code/b2_estimate.py
Writes results/b2_estimates.json, results/b2_event_study.csv, results/b2_by_tercile.csv.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from stacked import Stacked, ci  # noqa: E402
from jsonio import write_json  # noqa: E402

CFG = json.loads((ROOT / "code" / "config.json").read_text())
CJ = CFG["complete_journey"]
B, SEED = CJ["bootstrap_draws"], CFG["seed"]
OUT = ["spend", "spend_P", "spend_other", "trips", "coupon_all", "coupon_campaign", "spend_w",
       "coupon_first", "coupon_campaign_split"]  # the last two were added after the first release (post hoc)
PERIODS = ["during", "post1", "post2"]
KS = list(range(-CJ["pre_weeks"], 13))  # all stacks cover k = -8..12


def build_features():
    p = pd.read_parquet(ROOT / "data" / "derived" / "panel.parquet")
    a = pd.read_parquet(ROOT / "data" / "derived" / "hh_stack.parquet")
    cap = p["spend"].quantile(CJ["winsor_quantile"])
    p["spend_w"] = p["spend"].clip(upper=cap)
    st = pd.read_csv(ROOT / "results" / "b1_stacks.csv")
    D = st.set_index("stack")["D_weeks"]
    key = ["stack", "household_id"]
    pm = p.groupby(key + ["period"])[OUT].mean().unstack("period")
    ev = p[p["k"].isin(KS)].pivot_table(index=key, columns="k", values=OUT)
    wide = pd.concat([pm, ev], axis=1)
    a = a.set_index(key)
    a.columns = pd.MultiIndex.from_tuples([(c, "") for c in a.columns])
    f = a.join(wide, how="left")
    f = f.reset_index()
    f.columns = pd.MultiIndex.from_tuples([c if isinstance(c, tuple) else (c, "") for c in f.columns])
    cols_delta, cols_level, names = [], [], []
    for o in OUT:
        for per in PERIODS:
            names.append(f"{o}|{per}")
            cols_delta.append(f[(o, per)] - f[(o, "pre")])
            cols_level.append(f[(o, per)])
        # cumulative over the during window (per-week change x D_s weeks)
        names.append(f"{o}|cum_during")
        Ds = f["stack"].map(D).to_numpy()
        cols_delta.append((f[(o, "during")] - f[(o, "pre")]) * Ds)
        cols_level.append(f[(o, "during")] * Ds)
        for k in KS:
            names.append(f"{o}|k{k}")
            cols_delta.append(f[(o, k)] - f[(o, -1)])
            cols_level.append(f[(o, k)])
    # share of treated households redeeming any campaign coupon in the during window
    for nm, col in [("any_redemption|during", "coupon_campaign"), ("any_first_redemption|during", "coupon_first")]:
        names.append(nm)
        anyred = (f[(col, "during")] > 0).astype(float)
        cols_delta.append(anyred)
        cols_level.append(anyred)
    delta = np.column_stack([np.asarray(c, float) for c in cols_delta])
    level = np.column_stack([np.asarray(c, float) for c in cols_level])
    meta = pd.DataFrame({c: f[(c, "")].to_numpy() for c in
                         ["stack", "household_id", "treated", "never_treated", "tercile", "pre_mean_spend",
                          "new_camp_during", "new_camp_post1", "new_camp_post2"]})
    meta["treated"] = meta["treated"].astype(bool)
    meta["never_treated"] = meta["never_treated"].astype(bool)
    assert np.isfinite(delta).all() and np.isfinite(level).all()
    return meta, delta, level, names, float(cap)


def qci(x):
    """Percentile CI for ratio draws: order statistics (no interpolation, so +-inf draws from a zero denominator
    are handled); undefined (0/0) draws are dropped. If every draw is undefined, both ends are NaN."""
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    if x.size == 0:
        return [float("nan"), float("nan")]
    return [float(v) for v in np.percentile(x, [2.5, 97.5], method="inverted_cdf")]


def ratio_summary(est, draws, den_draws):
    """Ratio estimate with a percentile interval and the diagnostics needed to read it: an interval end that is
    infinite is written as null and flagged, and the shares of draws with a non-positive denominator and with a
    non-finite ratio are reported."""
    lo, hi = qci(draws)
    out = {"est": float(est), "ci": [lo, hi], "ci_unbounded": [bool(np.isinf(lo)), bool(np.isinf(hi))],
           "share_draws_denominator_le_0": float((den_draws <= 0).mean()),
           "share_draws_not_finite": float((~np.isfinite(draws)).mean())}
    if np.isnan(lo):  # not an unbounded interval: no draw defines the ratio
        out["ci_status"] = "not computable: every draw is undefined (0/0)"
    return out


def run(meta, delta, level, names, rows=None, cell="stack", groups=None):
    m = meta if rows is None else meta[rows]
    d = delta if rows is None else delta[rows.to_numpy()]
    lv = level if rows is None else level[rows.to_numpy()]
    c = m["stack"].astype(str) if cell == "stack" else m["stack"].astype(str) + "_" + m["tercile"].astype(str)
    model = Stacked(c.to_numpy(), m["treated"].to_numpy(), m["household_id"].to_numpy(), d, lv)
    if groups is not None:
        model.set_groups(m[groups].to_numpy() - 1)
    att, tm = model.estimate()
    batt, btm = model.bootstrap(B, SEED)
    ix = {n: i for i, n in enumerate(names)}
    return {"att": att, "tm": tm, "batt": batt, "btm": btm, "ix": ix,
            "n_treated": int(m["treated"].sum()), "n_rows": int(len(m))}


def summ(r, g=0):
    ix, att, batt, tm, btm = r["ix"], r["att"][g], r["batt"][:, g], r["tm"][g], r["btm"][:, g]

    def est(name):
        i = ix[name]
        lo, hi = ci(batt[:, i])
        return {"est": float(att[i]), "se": float(batt[:, i].std(ddof=1)), "ci": [float(lo), float(hi)]}

    def tmean(name):
        i = ix[name]
        return float(tm[i])

    out = {f"att_{n}": est(n) for n in [f"{o}|{p}" for o in OUT for p in PERIODS + ["cum_during"]]}
    out.update({f"treated_mean_{n}": tmean(n) for n in [f"{o}|{p}" for o in OUT for p in PERIODS + ["cum_during"]]})
    out["treated_share_redeeming_during"] = tmean("any_redemption|during")
    out["treated_mean_spend_pre"] = None  # filled by caller from meta
    # ratios
    i_s, i_c, i_a, i_w = ix["spend|during"], ix["coupon_campaign|during"], ix["coupon_all|during"], ix["spend_w|during"]
    i_p = ix["spend_P|during"]
    def ratio(num, den):
        with np.errstate(divide="ignore", invalid="ignore"):
            r = batt[:, num] / batt[:, den]
            e = att[num] / att[den]
        return ratio_summary(e, r, batt[:, den]), r

    out["ratio_spend_per_coupon_dollar"], brat = ratio(i_s, i_c)
    out["ratio_R4_winsorized"], _ = ratio(i_w, i_c)
    out["ratio_R5_all_coupon_denominator"], _ = ratio(i_s, i_a)
    # POST HOC (added after the first release): the same ratio on campaign totals instead of weekly averages
    # (campaigns last 5 to 9 weeks, so the two weight stacks differently), and with other coupon denominators
    out["posthoc_ratio_cumulative"], _ = ratio(ix["spend|cum_during"], ix["coupon_campaign|cum_during"])
    out["posthoc_ratio_first_campaign_coupons"], _ = ratio(i_s, ix["coupon_first|during"])
    out["posthoc_ratio_cumulative_first_campaign_coupons"], _ = ratio(ix["spend|cum_during"],
                                                                      ix["coupon_first|cum_during"])
    out["posthoc_ratio_split_valuation"], _ = ratio(i_s, ix["coupon_campaign_split|during"])
    out["treated_share_redeeming_first_campaign_during"] = tmean("any_first_redemption|during")
    th = 1 - att[i_p] / tm[i_p]
    bth = 1 - batt[:, i_p] / btm[:, i_p]
    out["theta_inframarginal"] = {"est": float(th), "ci": [float(x) for x in ci(bth)]}
    # event study and pre-trend test, per outcome
    es = {}
    for o in OUT:
        idx = [ix[f"{o}|k{k}"] for k in KS]
        b = att[idx]
        bb = batt[:, idx]
        pre_idx = [j for j, k in enumerate(KS) if k <= -2]
        v = np.cov(bb[:, pre_idx], rowvar=False)
        bp = b[pre_idx]
        es[o] = {"k": KS, "beta": b.tolist(), "lo": ci(bb)[0].tolist(), "hi": ci(bb)[1].tolist()}
        rank = int(np.linalg.matrix_rank(v))
        if rank < len(pre_idx):  # no pre-period variation (campaign coupons are zero before the campaign)
            es[o].update({"pretrend_wald": None, "pretrend_df": rank, "pretrend_p": None,
                          "pretrend_status": "not computable: pre-period covariance is rank-deficient"})
        else:
            wald = float(bp @ np.linalg.pinv(v) @ bp)
            es[o].update({"pretrend_wald": wald, "pretrend_df": len(pre_idx),
                          "pretrend_p": float(stats.chi2.sf(wald, len(pre_idx))), "pretrend_status": "ok"})
    out["event_study"] = es
    se = out["att_spend|during"]["se"]
    out["mde_spend_during_80pct"] = float(2.8 * se)  # approximate: 2.8 x the realized bootstrap SE
    draws = {"ratio": brat, "theta": bth, "spend_during": batt[:, i_s], "spend_post1": batt[:, ix["spend|post1"]],
             "spend_post2": batt[:, ix["spend|post2"]]}
    draws.update({f"att|{o}|{p}": batt[:, ix[f"{o}|{p}"]] for o in OUT for p in PERIODS})
    return out, draws


def main():
    meta, delta, level, names, cap = build_features()
    res = {"winsor_cap_weekly_spend": cap, "n_household_stacks": int(len(meta)),
           "n_treated": int(meta["treated"].sum()), "stacks": int(meta["stack"].nunique())}

    main_r = run(meta, delta, level, names)
    res["main"], dmain = summ(main_r)
    tr = meta[meta["treated"]]
    res["main"]["treated_mean_spend_pre"] = float(tr["pre_mean_spend"].mean())
    res["main"]["treated_share_new_campaign"] = {
        "during": float((tr["new_camp_during"] > 0).mean()),
        "post1": float((tr["new_camp_post1"] > 0).mean()),
        "post2": float((tr["new_camp_post2"] > 0).mean())}
    res["main"]["P3_post1_minus_during"] = {
        "est": res["main"]["att_spend|post1"]["est"] - res["main"]["att_spend|during"]["est"],
        "ci": [float(x) for x in ci(dmain["spend_post1"] - dmain["spend_during"])]}

    # R1: comparison within prior-spend tercile
    r1, _ = summ(run(meta, delta, level, names, cell="stack_tercile"))
    res["R1_within_tercile"] = r1
    # R2: treated without any further campaign start before the end of post2
    clean = (~meta["treated"]) | ((meta["new_camp_during"] + meta["new_camp_post1"] + meta["new_camp_post2"]) == 0)
    r2, _ = summ(run(meta, delta, level, names, rows=clean))
    res["R2_no_followon_campaign"] = r2
    res["R2_no_followon_campaign"]["n_treated"] = int((clean & meta["treated"]).sum())
    # R3: never-treated controls only
    r3rows = meta["treated"] | meta["never_treated"]
    r3, _ = summ(run(meta, delta, level, names, rows=r3rows))
    res["R3_never_treated_controls"] = r3

    # heterogeneity by prior-spend tercile (cells: stack x tercile; estimates per tercile)
    het = run(meta, delta, level, names, cell="stack_tercile", groups="tercile")
    rows, dr = [], {}
    for g in range(3):
        s, d = summ(het, g)
        s["treated_mean_spend_pre"] = float(tr.loc[tr["tercile"] == g + 1, "pre_mean_spend"].mean())
        s["n_treated"] = int((tr["tercile"] == g + 1).sum())
        tg = tr[tr["tercile"] == g + 1]
        s["treated_share_new_campaign"] = {w: float((tg[f"new_camp_{w}"] > 0).mean())
                                           for w in ["during", "post1", "post2"]}
        res[f"tercile_{g + 1}"] = s
        dr[g + 1] = d
        rows.append({"tercile": g + 1, "n_treated": s["n_treated"], "pre_mean_spend": s["treated_mean_spend_pre"],
                     **{f"{k}_{x}": (v["est"] if x == "est" else v["ci"][0 if x == "lo" else 1])
                        for k, v in s.items() if k.startswith("att_spend|") or k.startswith("att_coupon_campaign|")
                        or k in ("ratio_spend_per_coupon_dollar", "theta_inframarginal") for x in ("est", "lo", "hi")}})
    pd.DataFrame(rows).to_csv(ROOT / "results" / "b2_by_tercile.csv", index=False)
    res["P1_theta_top_minus_bottom"] = {"est": res["tercile_3"]["theta_inframarginal"]["est"]
                                        - res["tercile_1"]["theta_inframarginal"]["est"],
                                        "ci": [float(x) for x in ci(dr[3]["theta"] - dr[1]["theta"])]}
    with np.errstate(invalid="ignore"):
        d_ratio = dr[3]["ratio"] - dr[1]["ratio"]
    lo, hi = qci(d_ratio)
    res["P2_ratio_top_minus_bottom"] = {"est": res["tercile_3"]["ratio_spend_per_coupon_dollar"]["est"]
                                        - res["tercile_1"]["ratio_spend_per_coupon_dollar"]["est"],
                                        "ci": [lo, hi], "ci_unbounded": [bool(np.isinf(lo)), bool(np.isinf(hi))],
                                        "share_draws_not_finite": float((~np.isfinite(d_ratio)).mean())}
    # the other planned estimands, top minus bottom third
    res["top_minus_bottom"] = {
        f"{o}|{per}": {"est": res["tercile_3"][f"att_{o}|{per}"]["est"] - res["tercile_1"][f"att_{o}|{per}"]["est"],
                       "ci": [float(x) for x in ci(dr[3][f"att|{o}|{per}"] - dr[1][f"att|{o}|{per}"])]}
        for o in ["spend", "spend_P", "spend_other", "coupon_campaign", "coupon_all"] for per in PERIODS}
    # share of treated households starting another campaign, top minus bottom: planned for the two later windows
    # (estimand 4 by third); the during window was added later (post hoc). Same household cluster draws as the
    # estimates above (same seed and household order as Stacked)
    hh_u, hh_ix = np.unique(meta["household_id"].to_numpy(), return_inverse=True)
    rng = np.random.default_rng(SEED)
    T_, terc = meta["treated"].to_numpy(), meta["tercile"].to_numpy()
    flags = {w: (meta[f"new_camp_{w}"].to_numpy() > 0) for w in ["during", "post1", "post2"]}
    sh_draws = {w: [] for w in flags}
    for _ in range(B):
        cnt = np.bincount(rng.integers(0, len(hh_u), len(hh_u)), minlength=len(hh_u)).astype(float)[hh_ix]
        for w, f in flags.items():
            sh = []
            for g in (1, 3):
                wgt = cnt * T_ * (terc == g)
                sh.append((wgt * f).sum() / wgt.sum() if wgt.sum() > 0 else np.nan)
            sh_draws[w].append(sh[1] - sh[0])
    for w in flags:
        x = np.asarray(sh_draws[w], float)
        res["top_minus_bottom"][f"share_new_campaign|{w}"] = {
            "est": res["tercile_3"]["treated_share_new_campaign"][w] - res["tercile_1"]["treated_share_new_campaign"][w],
            "ci": [float(v) for v in ci(x[~np.isnan(x)])]}
    for per in ["during", "post1", "post2"]:
        res[f"spend_{per}_top_minus_bottom"] = {
            "est": res["tercile_3"][f"att_spend|{per}"]["est"] - res["tercile_1"][f"att_spend|{per}"]["est"],
            "ci": [float(x) for x in ci(dr[3][f"spend_{per}"] - dr[1][f"spend_{per}"])]}

    es = res["main"]["event_study"]
    pd.DataFrame({"k": KS, **{f"{o}_{s}": es[o][s] for o in ["spend", "spend_P", "spend_other", "trips",
                                                               "coupon_all", "coupon_campaign"]
                              for s in ["beta", "lo", "hi"]}}).to_csv(ROOT / "results" / "b2_event_study.csv",
                                                                       index=False)
    write_json(ROOT / "results" / "b2_estimates.json", res)

    def r3(x):  # a pre-trend p is None when its covariance is rank-deficient
        return None if x is None else round(x, 3)

    m = res["main"]
    print("treated", res["n_treated"], "stacks", res["stacks"], "pre mean spend treated", round(m["treated_mean_spend_pre"], 2))
    for o in ["spend", "spend_P", "spend_other", "trips", "coupon_all", "coupon_campaign", "spend_w"]:
        print(o, {p: (round(m[f"att_{o}|{p}"]["est"], 3), [round(x, 3) for x in m[f"att_{o}|{p}"]["ci"]])
                  for p in PERIODS}, "| pretrend p", m["event_study"][o]["pretrend_p"])
    print("cum during spend", m["att_spend|cum_during"], "campaign coupon $ cum", m["att_coupon_campaign|cum_during"])
    print("ratio", m["ratio_spend_per_coupon_dollar"], "theta", m["theta_inframarginal"],
          "share redeeming", round(m["treated_share_redeeming_during"], 3), "MDE", round(m["mde_spend_during_80pct"], 2))
    print("new campaign shares", m["treated_share_new_campaign"], "P3", m["P3_post1_minus_during"])
    for key in ["R1_within_tercile", "R2_no_followon_campaign", "R3_never_treated_controls"]:
        r = res[key]
        print(key, {p: round(r[f"att_spend|{p}"]["est"], 3) for p in PERIODS},
              "pretrend p", r3(r["event_study"]["spend"]["pretrend_p"]),
              "ratio", round(r["ratio_spend_per_coupon_dollar"]["est"], 2), "theta", round(r["theta_inframarginal"]["est"], 3))
    print("R4 winsorized ratio", m["ratio_R4_winsorized"], "R5", m["ratio_R5_all_coupon_denominator"])
    for k in ["posthoc_ratio_cumulative", "posthoc_ratio_first_campaign_coupons",
              "posthoc_ratio_cumulative_first_campaign_coupons", "posthoc_ratio_split_valuation"]:
        print(k, m[k])
    print("coupons from campaigns starting on the first targeting date: cum", m["att_coupon_first|cum_during"], "share redeeming",
          round(m["treated_share_redeeming_first_campaign_during"], 3))
    for g in [1, 2, 3]:
        r = res[f"tercile_{g}"]
        print(f"tercile {g}: n {r['n_treated']} pre {r['treated_mean_spend_pre']:.1f}",
              {p: (round(r[f'att_spend|{p}']['est'], 2), [round(x, 2) for x in r[f'att_spend|{p}']['ci']]) for p in PERIODS},
              "ratio", round(r["ratio_spend_per_coupon_dollar"]["est"], 1), [round(x, 1) for x in r["ratio_spend_per_coupon_dollar"]["ci"]],
              "theta", round(r["theta_inframarginal"]["est"], 3), [round(x, 3) for x in r["theta_inframarginal"]["ci"]],
              "pretrend p", r3(r["event_study"]["spend"]["pretrend_p"]))
    print("P1", res["P1_theta_top_minus_bottom"], "P2", res["P2_ratio_top_minus_bottom"])


if __name__ == "__main__":
    main()
