"""Checks of redemption valuation, the randomized-test bootstrap, ratio intervals and the saved results.
Run from the project root: python3 -m pytest -q code/tests
Synthetic data here are test fixtures only; no reported result uses them.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
import a1_hillstrom as a1  # noqa: E402
import b1_build_panel as b1  # noqa: E402
import b2_estimate as b2  # noqa: E402
from stacked import Stacked  # noqa: E402
from jsonio import clean  # noqa: E402


def _valuation_fixture():
    d = pd.Timestamp("2017-05-01")
    tr = pd.DataFrame({
        "household_id": ["h1", "h1", "h1", "h1", "h2"],
        "date": [d, d, d, d, d],
        "product_id": ["p1", "p1", "p2", "p9", "p1"],        # h1 buys p1 on two lines
        "coupon_disc": [1.0, 0.5, 2.0, 0.0, 0.0],
        "coupon_match_disc": [0.0, 0.25, 0.0, 0.0, 0.0]})
    tr["coupon_all"] = tr["coupon_disc"] + tr["coupon_match_disc"]
    cp = pd.DataFrame({"coupon_upc": ["u1", "u1", "u2", "u2", "u3"], "campaign_id": ["c1", "c1", "c1", "c1", "c2"],
                       "product_id": ["p1", "p1", "p2", "p1", "p7"]})      # u1-p1 repeated; u2 also covers p1
    cr = pd.DataFrame({"household_id": ["h1", "h1", "h2"], "coupon_upc": ["u1", "u2", "u3"],
                       "campaign_id": ["c1", "c1", "c2"], "redemption_date": [d, d, d]})
    return tr, cp, cr


def test_redemption_values_follow_the_plan_rule_and_ignore_row_order():
    tr, cp, cr = _valuation_fixture()
    out, info = b1.value_redemptions(tr, cp, cr)
    v = out.set_index("coupon_upc")
    assert v.loc["u1", "value"] == pytest.approx(1.75)          # both p1 lines: 1.0 + 0.75
    assert v.loc["u2", "value"] == pytest.approx(3.75)          # p2 line + both p1 lines
    assert not v.loc["u3", "linked"]                             # no covered line: imputed
    assert v.loc["u3", "value"] == pytest.approx((1.75 + 3.75) / 2)
    # split rule: the two p1 lines are shared by u1 and u2, so linked values add up to the matched discounts
    assert v.loc[["u1", "u2"], "value_split"].sum() == pytest.approx(1.0 + 0.75 + 2.0)
    assert info["matched_lines_shared_by_two_or_more_redemptions"] == 2
    assert info["redemption_product_pairs_with_more_than_one_line"] == 2
    for seed in range(5):                                        # any row order gives the same values
        rng = np.random.default_rng(seed)
        o2, _ = b1.value_redemptions(tr.sample(frac=1, random_state=seed), cp.sample(frac=1, random_state=seed),
                                     cr.iloc[rng.permutation(len(cr))])
        o2 = o2.set_index("coupon_upc").loc[v.index]
        assert np.allclose(o2["value"], v["value"]) and np.allclose(o2["value_split"], v["value_split"])


def test_pooled_email_bootstrap_keeps_each_randomization_arm_at_its_size():
    # spend is constant within arm, so the pooled e-mail mean is the same in every draw only if the men's and
    # women's arms are each resampled at their own size
    h = pd.DataFrame({"arm": ["M"] * 10 + ["W"] * 30 + ["C"] * 20,
                      "spend": [1.0] * 10 + [3.0] * 30 + [1.0] * 20,
                      "conversion": [1.0] * 60, "visit": [1.0] * 60, "tercile": [1, 2, 3] * 20})
    dr = a1.bootstrap(h, ["M", "W"], 50, 1)
    assert np.allclose(dr["all"]["theta_spend"], 1.0 / 2.5)


def test_household_in_two_stacks_is_resampled_with_all_its_copies():
    rng = np.random.default_rng(3)
    stack = np.array([0] * 6 + [1] * 6)
    treated = np.array([1, 1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0], bool)
    hh = np.array(["a", "b", "x", "c", "d", "e", "x", "f", "g", "h", "i", "j"])  # x: control in 0, treated in 1
    delta = rng.normal(size=(12, 1))
    m = Stacked(stack, treated, hh, delta, delta)
    mult = np.ones(12)
    mult[hh == "x"] = 0.0
    keep = hh != "x"
    m2 = Stacked(stack[keep], treated[keep], hh[keep], delta[keep], delta[keep])
    assert m.estimate(mult)[0][0, 0] == pytest.approx(m2.estimate()[0][0, 0])
    assert len(set(m.hh_idx[hh == "x"])) == 1


def test_ratio_summary_flags_unbounded_intervals_and_non_finite_draws():
    den = np.array([0.0] * 10 + [1.0] * 90)
    with np.errstate(divide="ignore"):
        draws = np.where(den > 0, 2.0, 1.0 / den)
    r = b2.ratio_summary(2.0, draws, den)
    assert r["ci_unbounded"] == [False, True]
    assert r["share_draws_not_finite"] == pytest.approx(0.10)
    assert r["share_draws_denominator_le_0"] == pytest.approx(0.10)
    assert "ci_status" not in r
    nothing = b2.ratio_summary(np.nan, np.full(5, np.nan), np.zeros(5))   # every draw is 0/0: flagged, not unbounded
    assert nothing["ci_unbounded"] == [False, False] and nothing["ci_status"].startswith("not computable")
    assert np.isnan(nothing["ci"]).all()
    assert clean(nothing)["ci"] == [None, None]
    assert clean(nothing)["ci_unbounded"] == [False, False]
    assert clean(r)["ci"] == [2.0, None] and clean(r)["ci_unbounded"] == [False, True]


@pytest.mark.skipif(not all((ROOT / "results" / n).exists() for n in
                           ("b2_estimates.json", "b7_posthoc_literal_matching.json")), reason="b2 or b7 not run")
def test_saved_main_matching_ratios_and_diagnostics_agree():
    b = json.loads((ROOT / "results" / "b2_estimates.json").read_text())
    alt = json.loads((ROOT / "results" / "b7_posthoc_literal_matching.json").read_text())
    window = alt["first_window_redemptions_by_treated"]
    assert window["current"]["n"] == window["literal"]["n"]
    for key in ("main", "tercile_1", "tercile_2", "tercile_3", "P2_ratio_top_minus_bottom"):
        x, y = b[key], alt[key]["current"]
        if key != "P2_ratio_top_minus_bottom":
            x, y = x["ratio_spend_per_coupon_dollar"], y["ratio"]
            assert x["share_draws_denominator_le_0"] == y["share_draws_denominator_le_0"]
        assert x["est"] == pytest.approx(y["est"], abs=1e-9)
        assert x["ci_unbounded"] == y["ci_unbounded"]
        assert x.get("ci_status") == y.get("ci_status")
        assert x["share_draws_not_finite"] == y["share_draws_not_finite"]
        assert len(x["ci"]) == len(y["ci"]) == 2
        if x.get("ci_status", "").startswith("not computable"):
            assert x["ci"] == y["ci"] == [None, None]
            assert x["ci_unbounded"] == [False, False]
            assert x["share_draws_not_finite"] == 1.0
            continue
        for a, c, unbounded in zip(x["ci"], y["ci"], x["ci_unbounded"]):
            if unbounded:
                assert a is None and c is None
            else:
                assert a is not None and a == pytest.approx(c, abs=1e-9)


def _strict(_):
    raise ValueError("non-standard JSON constant")


def test_matching_requires_a_coupon_discount_unless_the_literal_wording_is_used():
    tr, cp, cr = _valuation_fixture()
    d = cr["redemption_date"].iloc[0]
    cp = pd.concat([cp, pd.DataFrame({"coupon_upc": ["u4"], "campaign_id": ["c2"], "product_id": ["p1"]})])
    cr = pd.concat([cr, pd.DataFrame({"household_id": ["h2"], "coupon_upc": ["u4"], "campaign_id": ["c2"],
                                      "redemption_date": [d]})], ignore_index=True)
    v = b1.value_redemptions(tr, cp, cr)[0].set_index("coupon_upc")
    assert not v.loc["u4", "linked"]                             # h2's p1 line carries no coupon discount
    lit = b1.value_redemptions(tr, cp, cr, positive_discount_only=False)[0].set_index("coupon_upc")
    assert lit.loc["u4", "linked"] and lit.loc["u4", "value"] == 0.0   # the plan's literal wording: matched at $0
    assert lit.loc["u1", "value"] == pytest.approx(v.loc["u1", "value"])  # lines with a discount are unchanged
    # u3 remains unlinked. A new zero match in c2 replaces the global fallback with a campaign mean of zero.
    assert not v.loc["u3", "linked"] and not lit.loc["u3", "linked"]
    assert v.loc["u3", "value"] == pytest.approx(2.75)
    assert lit.loc["u3", "value"] == pytest.approx(0.0)


@pytest.mark.parametrize("name", sorted(p.name for p in (ROOT / "results").glob("*.json")))
def test_results_files_are_strict_json(name):
    json.loads((ROOT / "results" / name).read_text(), parse_constant=_strict)


@pytest.mark.skipif(not (ROOT / "results" / "b2_estimates.json").exists(), reason="estimates not run")
def test_degenerate_pretrend_test_is_marked_not_computable():
    r = json.loads((ROOT / "results" / "b2_estimates.json").read_text())
    es = r["main"]["event_study"]["coupon_campaign"]
    assert es["pretrend_p"] is None and es["pretrend_status"].startswith("not computable")
    assert r["main"]["event_study"]["spend"]["pretrend_status"] == "ok"


@pytest.mark.skipif(not (ROOT / "data" / "derived" / "panel.parquet").exists(), reason="panel not built")
def test_event_weeks_are_complete_and_unique_and_first_campaign_coupons_are_a_subset():
    p = pd.read_parquet(ROOT / "data" / "derived" / "panel.parquet")
    st = pd.read_csv(ROOT / "results" / "b1_stacks.csv").set_index("stack")
    assert not p.duplicated(["stack", "household_id", "k"]).any()
    for sid, g in p.groupby("stack"):
        H = int(st.loc[sid, "D_weeks"]) + 8
        assert sorted(g["k"].unique()) == list(range(-8, H))
        assert (g.groupby("household_id")["k"].nunique() == H + 8).all()
    assert (p["coupon_first"] <= p["coupon_campaign"] + 1e-9).all()
    assert (p["coupon_campaign_split"] <= p["coupon_campaign"] + 1e-9).all()


@pytest.mark.skipif(not all((ROOT / "data" / "interim" / n).exists()
                           for n in ("transactions.parquet", "coupon_redemptions.parquet")), reason="interim data absent")
def test_interim_facts_stated_in_section_3():
    """Facts the README states about the converted Complete Journey tables: their row counts; no missing product ids
    in the transactions (so the 17 products outside the product table are real ids); no missing or negative
    manufacturer coupon discounts, so the pre-plan check's nonzero condition and the main rule's positive condition
    select the same lines (compared directly); and a redemption table with no amount field."""
    tr = pd.read_parquet(ROOT / "data" / "interim" / "transactions.parquet", columns=["product_id", "coupon_disc"])
    assert len(tr) == 1_469_307
    assert tr["product_id"].notna().all()
    assert tr["coupon_disc"].notna().all()
    assert (tr["coupon_disc"] >= 0).all()
    assert (tr["coupon_disc"] != 0).equals(tr["coupon_disc"] > 0)
    cr = pd.read_parquet(ROOT / "data" / "interim" / "coupon_redemptions.parquet")
    assert len(cr) == 2_102
    assert list(cr.columns) == ["household_id", "coupon_upc", "campaign_id", "redemption_date"]
