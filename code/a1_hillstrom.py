"""Part A: randomized benchmark on the Hillstrom (2008) e-mail experiment.

Plan: docs/01_analysis_plan.md, Part A. Run from the project root: python3 -I code/a1_hillstrom.py
Writes results/a1_hillstrom.json, results/a1_by_tercile.csv, results/a1_balance.csv.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from jsonio import write_json  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CFG = json.loads((ROOT / "code" / "config.json").read_text())
RES = ROOT / "results"
RES.mkdir(exist_ok=True)

ARMS = {"M": "Mens E-Mail", "W": "Womens E-Mail", "C": "No E-Mail"}
OUTCOMES = ["spend", "conversion", "visit"]
COVS_NUM = ["recency", "history", "mens", "womens", "newbie"]
COVS_CAT = ["zip_code", "channel"]


def load():
    h = pd.read_csv(ROOT / "data" / "raw" / "hillstrom" / "hillstrom_2008.03.20.csv")
    inv = {v: k for k, v in ARMS.items()}
    h["arm"] = h["segment"].map(inv)
    assert h["arm"].notna().all()
    q = h["history"].quantile(CFG["hillstrom"]["tercile_quantiles"]).to_numpy()
    h["tercile"] = np.where(h["history"] <= q[0], 1, np.where(h["history"] <= q[1], 2, 3))
    return h, q


def balance(h):
    rows = []
    X = pd.get_dummies(h[COVS_NUM + COVS_CAT], columns=COVS_CAT, drop_first=True, dtype=float)
    for c in X.columns:
        f = smf.ols("y ~ C(arm)", data=pd.DataFrame({"y": X[c], "arm": h["arm"]})).fit()
        means = X[c].groupby(h["arm"]).mean()
        rows.append({"covariate": c, "mean_C": means["C"], "mean_M": means["M"], "mean_W": means["W"],
                     "F": f.fvalue, "p": f.f_pvalue})
    bal = pd.DataFrame(rows)
    y = h["arm"].map({"C": 0, "M": 1, "W": 2})
    Xc = sm.add_constant(X)
    full = sm.MNLogit(y, Xc).fit(disp=0, maxiter=200)
    null = sm.MNLogit(y, np.ones((len(y), 1))).fit(disp=0)
    lr = 2 * (full.llf - null.llf)
    dof = (Xc.shape[1] - 1) * 2
    cat = {}
    for c in COVS_CAT:  # one test per whole categorical variable
        chi2, pval, df_c, _ = stats.chi2_contingency(pd.crosstab(h["arm"], h[c]))
        cat[c] = {"chi2": float(chi2), "df": int(df_c), "p": float(pval)}
    return bal, {"lr_stat": lr, "df": dof, "p": float(stats.chi2.sf(lr, dof)), "categorical_chi2": cat}


def diff_hc2(y_t, y_c):
    """Difference in means with HC2 SE (equals the Neyman variance for a binary regressor)."""
    d = y_t.mean() - y_c.mean()
    se = np.sqrt(y_t.var(ddof=1) / len(y_t) + y_c.var(ddof=1) / len(y_c))
    return d, se


def lin_adjusted(h, treat_arms, outcome):
    d = h[h["arm"].isin(treat_arms + ["C"])].copy()
    d["T"] = d["arm"].isin(treat_arms).astype(float)
    X = pd.get_dummies(d[COVS_NUM + COVS_CAT], columns=COVS_CAT, drop_first=True, dtype=float)
    X = X - X.mean()
    inter = X.mul(d["T"], axis=0).add_prefix("T_x_")
    M = sm.add_constant(pd.concat([d[["T"]], X, inter], axis=1))
    f = sm.OLS(d[outcome].astype(float), M).fit(cov_type="HC2")
    return float(f.params["T"]), float(f.bse["T"])


def summarize(h, treat_arms):
    t = h[h["arm"].isin(treat_arms)]
    c = h[h["arm"] == "C"]
    out = {}
    for y in OUTCOMES:
        d, se = diff_hc2(t[y].to_numpy(float), c[y].to_numpy(float))
        out[y] = {"mean_T": float(t[y].mean()), "mean_C": float(c[y].mean()), "diff": float(d), "se": float(se),
                  "ci": [float(d - 1.96 * se), float(d + 1.96 * se)], "p": float(2 * stats.norm.sf(abs(d / se)))}
    out["theta_spend"] = float(c["spend"].mean() / t["spend"].mean())
    out["theta_conv"] = float(c["conversion"].mean() / t["conversion"].mean())
    out["n_T"], out["n_C"] = int(len(t)), int(len(c))
    return out


def bootstrap(h, treat_arms, B, seed):
    """Bootstrap of theta and ATT overall and by tercile, stratified by the original randomization arms: each of
    the men's, women's and no-e-mail arms is resampled at its own size, so the pooled "any e-mail" group keeps the
    realized mix of the two e-mail arms in every draw."""
    rng = np.random.default_rng(seed)
    d = h[h["arm"].isin(treat_arms + ["C"])].reset_index(drop=True)
    arm = d["arm"].to_numpy()
    y = {"spend": d["spend"].to_numpy(float), "conv": d["conversion"].to_numpy(float),
         "visit": d["visit"].to_numpy(float)}
    terc = d["tercile"].to_numpy()
    idx_arms = [np.flatnonzero(arm == a) for a in treat_arms]
    idx_c = np.flatnonzero(arm == "C")
    keys = ["all", 1, 2, 3]
    names = ["theta_spend", "theta_conv", "att_spend", "att_conv", "att_visit"]
    draws = {k: {n: [] for n in names} for k in keys}
    for _ in range(B):
        it = np.concatenate([rng.choice(ix, size=len(ix), replace=True) for ix in idx_arms])
        ic = rng.choice(idx_c, size=len(idx_c), replace=True)
        for k in keys:
            st = it if k == "all" else it[terc[it] == k]
            sc = ic if k == "all" else ic[terc[ic] == k]
            ms_t, ms_c = y["spend"][st].mean(), y["spend"][sc].mean()
            mc_t, mc_c = y["conv"][st].mean(), y["conv"][sc].mean()
            draws[k]["theta_spend"].append(ms_c / ms_t)
            draws[k]["theta_conv"].append(mc_c / mc_t)
            draws[k]["att_spend"].append(ms_t - ms_c)
            draws[k]["att_conv"].append(mc_t - mc_c)
            draws[k]["att_visit"].append(y["visit"][st].mean() - y["visit"][sc].mean())
    draws = {k: {m: np.array(v) for m, v in dd.items()} for k, dd in draws.items()}
    return draws


def pct_ci(x):
    return [float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))]


def main():
    h, q = load()
    bal, joint = balance(h)
    bal.to_csv(RES / "a1_balance.csv", index=False)
    res = {"n": int(len(h)), "arm_counts": h["arm"].value_counts().to_dict(),
           "history_tercile_cutpoints": [float(x) for x in q],
           "balance_joint_mnlogit": joint,
           "balance_min_p": float(bal["p"].min()),
           "balance_min_p_covariate": bal.loc[bal["p"].idxmin(), "covariate"]}
    B, seed = CFG["hillstrom"]["bootstrap_draws"], CFG["seed"]
    rows = []
    for name, arms in {"any": ["M", "W"], "M": ["M"], "W": ["W"]}.items():
        s = summarize(h, arms)
        adj = {y: dict(zip(["diff", "se"], lin_adjusted(h, arms, y))) for y in OUTCOMES}
        dr = bootstrap(h, arms, B, seed)
        s["theta_spend_ci"] = pct_ci(dr["all"]["theta_spend"])
        s["theta_conv_ci"] = pct_ci(dr["all"]["theta_conv"])
        s["lin_adjusted"] = adj
        by = {}
        for k in [1, 2, 3]:
            sub = h[h["tercile"] == k]
            sk = summarize(sub, arms)
            by[k] = {"n_T": sk["n_T"], "n_C": sk["n_C"],
                     "mean_spend_T": sk["spend"]["mean_T"], "mean_spend_C": sk["spend"]["mean_C"],
                     "att_spend": sk["spend"]["diff"], "att_spend_ci": pct_ci(dr[k]["att_spend"]),
                     "conv_T": sk["conversion"]["mean_T"], "conv_C": sk["conversion"]["mean_C"],
                     "att_conv": sk["conversion"]["diff"], "att_conv_ci": pct_ci(dr[k]["att_conv"]),
                     "visit_T": sk["visit"]["mean_T"], "visit_C": sk["visit"]["mean_C"],
                     "att_visit": sk["visit"]["diff"], "att_visit_ci": pct_ci(dr[k]["att_visit"]),
                     "theta_spend": sk["theta_spend"], "theta_spend_ci": pct_ci(dr[k]["theta_spend"]),
                     "theta_conv": sk["theta_conv"], "theta_conv_ci": pct_ci(dr[k]["theta_conv"])}
            rows.append({"arm": name, "tercile": k, **{kk: (vv if not isinstance(vv, list) else None)
                                                       for kk, vv in by[k].items()},
                         "theta_spend_lo": by[k]["theta_spend_ci"][0], "theta_spend_hi": by[k]["theta_spend_ci"][1],
                         "theta_conv_lo": by[k]["theta_conv_ci"][0], "theta_conv_hi": by[k]["theta_conv_ci"][1],
                         "att_spend_lo": by[k]["att_spend_ci"][0], "att_spend_hi": by[k]["att_spend_ci"][1],
                         "att_conv_lo": by[k]["att_conv_ci"][0], "att_conv_hi": by[k]["att_conv_ci"][1],
                         "att_visit_lo": by[k]["att_visit_ci"][0], "att_visit_hi": by[k]["att_visit_ci"][1]})
        dts = dr[3]["theta_spend"] - dr[1]["theta_spend"]
        dtc = dr[3]["theta_conv"] - dr[1]["theta_conv"]
        das = dr[3]["att_spend"] - dr[1]["att_spend"]
        s["by_tercile"] = by
        s["P1_theta_spend_top_minus_bottom"] = {"est": by[3]["theta_spend"] - by[1]["theta_spend"], "ci": pct_ci(dts)}
        s["P1_theta_conv_top_minus_bottom"] = {"est": by[3]["theta_conv"] - by[1]["theta_conv"], "ci": pct_ci(dtc)}
        s["att_spend_top_minus_bottom"] = {"est": by[3]["att_spend"] - by[1]["att_spend"], "ci": pct_ci(das)}
        for nm in ["att_conv", "att_visit"]:
            s[f"{nm}_top_minus_bottom"] = {"est": by[3][nm] - by[1][nm], "ci": pct_ci(dr[3][nm] - dr[1][nm])}
        s["bootstrap"] = {"draws": B, "strata": "original randomization arms: " + ", ".join(arms + ["C"])}
        res[name] = s
    pd.DataFrame(rows).to_csv(RES / "a1_by_tercile.csv", index=False)
    write_json(RES / "a1_hillstrom.json", res)
    # compact console summary for the log
    for name in ["any", "M", "W"]:
        s = res[name]
        print(f"[{name}] spend T {s['spend']['mean_T']:.3f} C {s['spend']['mean_C']:.3f} "
              f"ATT {s['spend']['diff']:.3f} (SE {s['spend']['se']:.3f}); conv ATT {s['conversion']['diff']:.4f}; "
              f"theta_spend {s['theta_spend']:.3f} {np.round(s['theta_spend_ci'], 3)}; "
              f"theta_conv {s['theta_conv']:.3f} {np.round(s['theta_conv_ci'], 3)}")
        for k in [1, 2, 3]:
            b = s["by_tercile"][k]
            print(f"   tercile {k}: ATT spend {b['att_spend']:.3f} {np.round(b['att_spend_ci'], 3)} "
                  f"theta_spend {b['theta_spend']:.3f} {np.round(b['theta_spend_ci'], 3)} "
                  f"theta_conv {b['theta_conv']:.3f} {np.round(b['theta_conv_ci'], 3)}")
        print("   P1 spend top-bottom", np.round(s["P1_theta_spend_top_minus_bottom"]["est"], 3),
              np.round(s["P1_theta_spend_top_minus_bottom"]["ci"], 3),
              "| conv", np.round(s["P1_theta_conv_top_minus_bottom"]["est"], 3),
              np.round(s["P1_theta_conv_top_minus_bottom"]["ci"], 3))
    print("balance: min p", round(res["balance_min_p"], 3), res["balance_min_p_covariate"], "joint", joint)


if __name__ == "__main__":
    main()
