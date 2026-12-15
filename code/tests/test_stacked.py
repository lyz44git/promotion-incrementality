"""Checks of the stacked estimator and of the analysis inputs. Run from the project root:
python3 -m pytest -q code/tests
Synthetic data here are test fixtures only; no reported result uses them.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
import statsmodels.api as sm

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
from stacked import Stacked  # noqa: E402


def synthetic(seed=0, effect=3.0):
    """Two stacks, unequal sizes, household and stack-period shocks, one pre and one post period."""
    rng = np.random.default_rng(seed)
    rows = []
    hid = 0
    for s, (nt, nc, shock) in enumerate([(30, 200, 2.0), (120, 150, -1.0)]):
        for t in range(nt + nc):
            treated = t < nt
            alpha = rng.normal(50, 10)
            for per in (0, 1):
                y = alpha + shock * per + (effect * (1 + s) if (treated and per) else 0) + rng.normal(0, 5)
                rows.append((s, hid, treated, per, y))
            hid += 1
    return pd.DataFrame(rows, columns=["stack", "hh", "treated", "post", "y"])


def closed_form(df):
    w = df.pivot_table(index=["stack", "hh", "treated"], columns="post", values="y").reset_index()
    d = (w[1] - w[0]).to_numpy()[:, None]
    m = Stacked(w["stack"].to_numpy(), w["treated"].to_numpy(), w["hh"].to_numpy(), d, w[[1]].to_numpy())
    return m.estimate()[0][0, 0], m


def test_closed_form_equals_weighted_fe_regression():
    df = synthetic()
    est, _ = closed_form(df)
    nT = df[df.treated & (df.post == 0)].groupby("stack").size()
    nC = df[~df.treated & (df.post == 0)].groupby("stack").size()
    wc = (nT / nT.sum()) / (nC / nC.sum())
    df["w"] = np.where(df["treated"], 1.0, df["stack"].map(wc))
    X = pd.get_dummies(df["hh"].astype(str), prefix="h", dtype=float)
    # household-by-stack fixed effects (households are nested in stacks) and a post effect for each stack
    sp_post = pd.get_dummies(df["stack"].astype(str), prefix="post_s", dtype=float).mul(df["post"], axis=0)
    X = pd.concat([X, sp_post, (df["treated"] & (df["post"] == 1)).astype(float).rename("D")], axis=1)
    fit = sm.WLS(df["y"], X, weights=df["w"]).fit()
    assert abs(fit.params["D"] - est) < 1e-8


def test_recovers_known_effect():
    # true ATT weighted by treated counts: (30*3 + 120*6)/150 = 5.4
    ests = [closed_form(synthetic(seed=s))[0] for s in range(20)]
    assert abs(np.mean(ests) - 5.4) < 0.3


def test_bootstrap_is_seeded():
    _, m = closed_form(synthetic())
    a1, _ = m.bootstrap(20, 7)
    a2, _ = m.bootstrap(20, 7)
    assert np.array_equal(a1, a2)


def test_groups_match_separate_runs():
    df = synthetic()
    w = df.pivot_table(index=["stack", "hh", "treated"], columns="post", values="y").reset_index()
    w["g"] = (w["hh"] % 2)
    d = (w[1] - w[0]).to_numpy()[:, None]
    cell = (w["stack"].astype(str) + "_" + w["g"].astype(str)).to_numpy()
    m = Stacked(cell, w["treated"].to_numpy(), w["hh"].to_numpy(), d, w[[1]].to_numpy()).set_groups(w["g"].to_numpy())
    att, _ = m.estimate()
    for g in (0, 1):
        sub = w[w.g == g]
        s = Stacked(sub["stack"].to_numpy(), sub["treated"].to_numpy(), sub["hh"].to_numpy(),
                    (sub[1] - sub[0]).to_numpy()[:, None], sub[[1]].to_numpy())
        assert abs(s.estimate()[0][0, 0] - att[g, 0]) < 1e-10


@pytest.mark.skipif(not (ROOT / "data" / "derived" / "panel.parquet").exists(), reason="panel not built")
def test_controls_have_no_campaign_coupons_and_balanced_windows():
    p = pd.read_parquet(ROOT / "data" / "derived" / "panel.parquet")
    assert p.loc[~p["treated"], "coupon_campaign"].sum() == 0
    assert p.loc[p["k"] < 0, "coupon_campaign"].sum() == 0  # first campaign: nothing redeemed before
    n = p.groupby(["stack", "household_id"]).size()
    per_stack = n.groupby(level="stack").nunique()
    assert (per_stack == 1).all()  # every household-stack has the full window


@pytest.mark.skipif(not (ROOT / "data" / "raw" / "hillstrom" / "hillstrom_2008.03.20.csv").is_file(),
                    reason="Hillstrom data not downloaded")
def test_hillstrom_file_and_arms():
    h = pd.read_csv(ROOT / "data" / "raw" / "hillstrom" / "hillstrom_2008.03.20.csv")
    assert len(h) == 64000
    assert h["segment"].value_counts().to_dict() == {"Womens E-Mail": 21387, "Mens E-Mail": 21307,
                                                     "No E-Mail": 21306}
