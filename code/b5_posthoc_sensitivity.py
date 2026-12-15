"""POST HOC (not in the analysis plan): sensitivity of the Part B estimates to the pre-campaign trend.

The planned joint pre-trend test does not reject (p = 0.61), but the spend coefficients fall from about +3.5 at
week -8 to 0 at week -1, and the post hoc placebo in b4 finds a relative decline before any campaign. Three checks:
 1. Multiplicative common trends: the controls' growth factor is applied to the treated baseline, so that a
    common percentage shock moves heavy and light shoppers alike.
 2. Linear extrapolation of the pre-period event-study coefficients (levels), subtracted from each window.
 3. Inframarginal share by campaign type: the two Type A pools in the sample cover 17,178 and 35,616 of the
    92,331 products in the product table; single Type B and C campaigns in the sample cover 18 to 825.
Run from the project root after b1 and b2: python3 -I code/b5_posthoc_sensitivity.py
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
import b2_estimate as b2  # noqa: E402

CFG = json.loads((ROOT / "code" / "config.json").read_text())
B, SEED = CFG["complete_journey"]["bootstrap_draws"], CFG["seed"]
KS = b2.KS


def proportional():
    """Multiplicative common trends. For stack s and window P, the treated counterfactual is the treated baseline
    mean times the controls' growth factor, ybar_C,P / ybar_C,base; the dollar ATT is the treated mean minus that
    counterfactual, averaged over stacks with treated-count weights. This is what a Poisson regression with
    group-by-period means gives in each 2 x 2. (A first version that averaged household-level ratios to each
    household's own pre mean was dropped: households with near-zero pre spend dominate such an average.)"""
    p = pd.read_parquet(ROOT / "data" / "derived" / "panel.parquet")
    key = ["stack", "household_id"]
    win = {"pre": p["k"] < 0, "during": p["period"] == "during", "post1": p["period"] == "post1",
           "post2": p["period"] == "post2", "plc_base": p["k"] <= -5, "plc_post": (p["k"] >= -4) & (p["k"] < 0)}
    win.update({f"k{k}": p["k"] == k for k in KS})
    cols = {n: p[m].groupby(key)["spend"].mean() for n, m in win.items()}
    a = pd.read_parquet(ROOT / "data" / "derived" / "hh_stack.parquet").set_index(key)
    X = pd.DataFrame(cols).reindex(a.index)
    stack = a.reset_index()["stack"].to_numpy()
    T = a["treated"].to_numpy()
    _, hh_idx = np.unique(a.reset_index()["household_id"].to_numpy(), return_inverse=True)
    stacks = np.unique(stack)
    S = np.equal.outer(stacks, stack).astype(float)  # stacks x rows
    contrasts = {"during": ("during", "pre"), "post1": ("post1", "pre"), "post2": ("post2", "pre"),
                 "placebo": ("plc_post", "plc_base")}
    contrasts.update({f"k{k}": (f"k{k}", "k-1") for k in KS})
    Y = X.to_numpy()
    cix = {c: i for i, c in enumerate(X.columns)}

    def est(mult):
        wt, wc = mult * T, mult * (~T)
        nT, nC = S @ wt, S @ wc
        ok = (nT > 0) & (nC > 0)  # a resample can leave a small stack without treated households
        nT, nC = nT[ok], nC[ok]
        mT = (S[ok] @ (Y * wt[:, None])) / nT[:, None]
        mC = (S[ok] @ (Y * wc[:, None])) / nC[:, None]
        out = {}
        for name, (post, base) in contrasts.items():
            cf = mT[:, cix[base]] * mC[:, cix[post]] / mC[:, cix[base]]
            out[name] = float((nT * (mT[:, cix[post]] - cf)).sum() / nT.sum())
            out[name + "_pct"] = float((nT * (mT[:, cix[post]] - cf)).sum() / (nT * cf).sum())
        return out

    point = est(np.ones(len(T)))
    rng = np.random.default_rng(SEED)
    n_hh = hh_idx.max() + 1
    draws = []
    for _ in range(B):
        cnt = np.bincount(rng.integers(0, n_hh, n_hh), minlength=n_hh).astype(float)
        draws.append(est(cnt[hh_idx]))
    draws = pd.DataFrame(draws)
    out = {n: {"est": point[n], "ci": [float(x) for x in ci(draws[n].to_numpy())]} for n in point}
    pre_names = [f"k{k}" for k in KS if k <= -2]
    v = np.cov(draws[pre_names].to_numpy(), rowvar=False)
    b = np.array([point[n] for n in pre_names])
    w = float(b @ np.linalg.pinv(v) @ b)
    out["pretrend_wald"], out["pretrend_p"] = w, float(stats.chi2.sf(w, len(pre_names)))
    return out


def trend_adjusted(meta, delta, level, names):
    r = b2.run(meta, delta, level, names)
    ix, att, batt = r["ix"], r["att"][0], r["batt"][:, 0]
    st = pd.read_csv(ROOT / "results" / "b1_stacks.csv").set_index("stack")["D_weeks"]
    Dt = meta.loc[meta["treated"], "stack"].map(st)
    kbar = {"pre": -4.5, "during": float(((Dt - 1) / 2).mean()), "post1": float((Dt + 1.5).mean()),
            "post2": float((Dt + 5.5).mean())}
    pre_k = np.array([k for k in KS if k < 0], float)
    out = {"kbar": kbar}
    for o in ["spend", "spend_P", "spend_other"]:
        cols = [ix[f"{o}|k{int(k)}"] for k in pre_k]

        def slope(b):
            return np.polyfit(pre_k, b, 1)[0]

        s0 = slope(att[cols])
        sb = np.array([slope(x) for x in batt[:, cols]])
        lo, hi = ci(sb)
        out[f"{o}|pre_slope_per_week"] = {"est": float(s0), "ci": [float(lo), float(hi)]}
        for per in ["during", "post1", "post2"]:
            adj = kbar[per] - kbar["pre"]
            e = att[ix[f"{o}|{per}"]] - s0 * adj
            eb = batt[:, ix[f"{o}|{per}"]] - sb * adj
            lo, hi = ci(eb)
            out[f"{o}|{per}"] = {"est": float(e), "ci": [float(lo), float(hi)]}
    return out


def theta_by_type(meta, delta, level, names):
    st = pd.read_csv(ROOT / "results" / "b1_stacks.csv").set_index("stack")
    cd = pd.read_parquet(ROOT / "data" / "interim" / "campaign_descriptions.parquet")
    cd = cd.set_index(cd["campaign_id"].astype(int))
    typ = st["campaigns"].astype(str).map(lambda c: "A" if any(cd.loc[int(x), "campaign_type"] == "Type A"
                                                                for x in c.split(",")) else "BC")
    out = {}
    for g in ["A", "BC"]:
        rows = meta["stack"].map(typ) == g
        r = b2.run(meta, delta, level, names, rows=rows)
        s, _ = b2.summ(r)
        out[g] = {"n_treated": r["n_treated"], "stacks": sorted(meta.loc[rows, "stack"].unique().tolist()),
                  "theta": s["theta_inframarginal"],
                  "att_spend_P_during": s["att_spend_P|during"], "att_spend_during": s["att_spend|during"],
                  "treated_mean_spend_P_during": s["treated_mean_spend_P|during"],
                  "treated_mean_spend_during": s["treated_mean_spend|during"],
                  "att_coupon_campaign_cum_during": s["att_coupon_campaign|cum_during"],
                  "share_redeeming": s["treated_share_redeeming_during"]}
    return out


def theta_leave_one_stack_out(meta, delta, level, names):
    """Added after the first release: theta with each stack dropped in turn, and each stack's share of the
    treated households' promoted-product spend (the denominator of theta)."""
    full = b2.run(meta, delta, level, names)
    i = full["ix"]["spend_P|during"]
    tr = meta["treated"].to_numpy()
    lvl = level[:, i]
    tot = lvl[tr].sum()
    out = {}
    for sid in sorted(meta["stack"].unique()):
        rows = meta["stack"] != sid
        s, _ = b2.summ(b2.run(meta, delta, level, names, rows=rows))
        m = (meta["stack"] == sid).to_numpy() & tr
        out[str(int(sid))] = {"n_treated_dropped": int(m.sum()),
                              "share_of_treated_promoted_spend": float(lvl[m].sum() / tot),
                              "theta": s["theta_inframarginal"], "att_spend_during": s["att_spend|during"]}
    return out


def main():
    meta, delta, level, names, _ = b2.build_features()
    res = {"note": "POST HOC; not in the analysis plan",
           "proportional": proportional(),
           "linear_pretrend_adjusted": trend_adjusted(meta, delta, level, names),
           "theta_by_campaign_type": theta_by_type(meta, delta, level, names),
           "theta_leave_one_stack_out": theta_leave_one_stack_out(meta, delta, level, names)}
    write_json(ROOT / "results" / "b5_posthoc_sensitivity.json", res)
    pr = res["proportional"]
    print("multiplicative:", {k: (round(v["est"], 3), [round(x, 3) for x in v["ci"]]) for k, v in pr.items()
                              if k.split("_")[0] in ("during", "post1", "post2", "placebo")},
          "pretrend p", round(pr["pretrend_p"], 3))
    print("multiplicative pre coefs:", [round(pr[f"k{k}"]["est"], 2) for k in KS if k < 0])
    print("trend-adjusted:", json.dumps(res["linear_pretrend_adjusted"], indent=1))
    print("theta by type:", json.dumps(res["theta_by_campaign_type"], indent=1))
    print("theta leave-one-stack-out:", {k: (v["n_treated_dropped"], round(v["share_of_treated_promoted_spend"], 3),
                                             round(v["theta"]["est"], 3), [round(x, 3) for x in v["theta"]["ci"]],
                                             round(v["att_spend_during"]["est"], 2))
                                         for k, v in res["theta_leave_one_stack_out"].items()})


if __name__ == "__main__":
    main()
