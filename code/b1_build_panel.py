"""Part B, step 1: build the stacked household x event-week panel from The Complete Journey.

Plan: docs/01_analysis_plan.md, Part B. Run from the project root: python3 -I code/b1_build_panel.py
Writes data/derived/panel.parquet (household-stack-week), data/derived/hh_stack.parquet (household-stack
attributes) and results/b1_stacks.csv (stack composition).
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from jsonio import write_json  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CFG = json.loads((ROOT / "code" / "config.json").read_text())["complete_journey"]
I = ROOT / "data" / "interim"
D = ROOT / "data" / "derived"
D.mkdir(exist_ok=True)
DATA_START, DATA_END = pd.Timestamp(CFG["data_start"]), pd.Timestamp(CFG["data_end"])
PRE, P1, P2 = CFG["pre_weeks"], CFG["post1_weeks"], CFG["post2_weeks"]


def load():
    tr = pd.read_parquet(I / "transactions.parquet")
    tr["date"] = pd.to_datetime(tr["transaction_timestamp"].str[:10])
    tr["coupon_all"] = tr["coupon_disc"] + tr["coupon_match_disc"]
    cd = pd.read_parquet(I / "campaign_descriptions.parquet")
    cd["start_date"] = pd.to_datetime(cd["start_date"])
    cd["end_date"] = pd.to_datetime(cd["end_date"])
    cd["len_days"] = (cd["end_date"] - cd["start_date"]).dt.days + 1  # inclusive of the end date
    ca = pd.read_parquet(I / "campaigns.parquet").merge(cd, on="campaign_id")
    cp = pd.read_parquet(I / "coupons.parquet")
    cr = pd.read_parquet(I / "coupon_redemptions.parquet")
    cr["redemption_date"] = pd.to_datetime(cr["redemption_date"])
    return tr, cd, ca, cp, cr


def value_redemptions(tr, cp, cr, positive_discount_only=True):
    """Value each campaign coupon redemption (plan: sum of coupon_disc + coupon_match_disc on the household's
    same-day transaction lines whose product the coupon covers); unlinked redemptions get the campaign mean linked
    value. Lines and redemptions carry unique ids, so the result does not depend on row order.

    The main rule requires coupon_disc > 0. The pre-plan check in s01 used coupon_disc != 0 and reported no
    negative discounts in these data. The written plan omits the filter. Setting positive_discount_only=False
    removes the filter (post hoc sensitivity, used by
    code/b7_posthoc_literal_matching.py): every same-day line of a covered product then counts, so a redemption whose
    covered lines carry no coupon discount is matched at $0 instead of imputed.

    value        the plan's formula, with the coupon_disc > 0 condition above. A line covered by two coupons redeemed
                 on the same day counts for both.
    value_split  post hoc sensitivity: such a line's discount is split equally between the redemptions it matches,
                 so linked values add up to the discounts on the matched lines."""
    tr = tr.reset_index(drop=True)
    keep = tr["coupon_disc"] > 0 if positive_discount_only else np.ones(len(tr), bool)
    lines = tr.loc[keep, ["household_id", "date", "product_id", "coupon_all"]].copy()
    lines["line_id"] = lines.index
    cr = cr.reset_index(drop=True)
    cr["red_id"] = cr.index
    cpu = cp.drop_duplicates(["coupon_upc", "campaign_id", "product_id"])  # the coupon table repeats some rows
    link = (cr.merge(cpu, on=["coupon_upc", "campaign_id"])
              .merge(lines, left_on=["household_id", "redemption_date", "product_id"],
                     right_on=["household_id", "date", "product_id"])
              .drop_duplicates(["red_id", "line_id"]))
    n_red = link.groupby("line_id")["red_id"].transform("nunique")
    link["split"] = link["coupon_all"] / n_red
    v = link.groupby("red_id").agg(value=("coupon_all", "sum"), value_split=("split", "sum"))
    cr = cr.merge(v, left_on="red_id", right_index=True, how="left")
    cr["linked"] = cr["value"].notna()
    for c in ["value", "value_split"]:
        camp_mean = cr.groupby("campaign_id")[c].mean()
        cr[c] = cr[c].fillna(cr["campaign_id"].map(camp_mean)).fillna(cr.loc[cr["linked"], c].mean())
    info = {"redemptions": int(len(cr)), "linked": int(cr["linked"].sum()),
            "mean_linked_value": float(cr.loc[cr["linked"], "value"].mean()),
            "total_value": float(cr["value"].sum()),
            "mean_linked_value_split": float(cr.loc[cr["linked"], "value_split"].mean()),
            "total_value_split": float(cr["value_split"].sum()),
            "duplicate_rows_in_coupon_table": int(len(cp) - len(cpu)),
            "duplicate_redemption_keys": int(cr.duplicated(["household_id", "coupon_upc", "campaign_id",
                                                             "redemption_date"]).sum()),
            "matched_lines": int(link["line_id"].nunique()),
            "matched_lines_shared_by_two_or_more_redemptions": int((link.groupby("line_id")["red_id"].nunique() > 1).sum()),
            "redemption_product_pairs_with_more_than_one_line": int((link.groupby(["red_id", "product_id"]).size() > 1).sum()),
            "lines_per_linked_redemption": float(len(link) / link["red_id"].nunique()),
            "retailer_match_share_of_linked_discount": float(
                tr.loc[link["line_id"].unique(), "coupon_match_disc"].sum()
                / tr.loc[link["line_id"].unique(), ["coupon_disc", "coupon_match_disc"]].sum().sum())}
    return cr, info


def main():
    tr, cd, ca, cp, cr = load()
    cr, red_info = value_redemptions(tr, cp, cr)

    first = ca.groupby("household_id")["start_date"].min().rename("first_start")
    all_hh = pd.Index(tr["household_id"].unique(), name="household_id")
    first = first.reindex(all_hh)  # NaT = never treated in the data
    starts = sorted(first.dropna().unique())

    hh_day = tr.groupby(["household_id", "date"]).agg(trips=("basket_id", "nunique")).reset_index()
    # redemptions per household, day and campaign: value under the rule used (the plan's formula with the coupon_disc
    # > 0 condition), the split rule, and the imputed part
    cr["imputed_value"] = np.where(cr["linked"], 0.0, cr["value"])
    red_day = (cr.groupby(["household_id", "redemption_date", "campaign_id"])
                 .agg(coupon_campaign=("value", "sum"), coupon_campaign_split=("value_split", "sum"),
                      coupon_imputed=("imputed_value", "sum"), n_red=("value", "size"),
                      n_unlinked=("linked", lambda x: int((~x).sum()))).reset_index())
    main_red = []

    stack_rows, panels, attrs = [], [], []
    for sid, s in enumerate(starts):
        s = pd.Timestamp(s)
        cohort = first.index[first == s]
        camps_s = ca[(ca["start_date"] == s) & ca["household_id"].isin(cohort)]
        cids = sorted(camps_s["campaign_id"].unique())
        Ds = int(np.ceil(cd.loc[cd["campaign_id"].isin(cids), "len_days"].max() / 7))
        H = Ds + P1 + P2
        w0 = s - pd.Timedelta(days=7 * PRE)
        w1 = s + pd.Timedelta(days=7 * H - 1)
        feasible = (w0 >= DATA_START) and (w1 <= DATA_END)
        row = {"stack": sid, "start": s.date(), "campaigns": ",".join(map(str, cids)), "D_weeks": Ds,
               "window_start": w0.date(), "window_end": w1.date(), "feasible": feasible,
               "cohort_size": len(cohort)}
        if not feasible:
            stack_rows.append(row)
            continue
        ctrl = first.index[first.isna() | (first > w1)]
        never = first.index[first.isna()]
        hh = pd.Index(cohort).append(pd.Index(ctrl))
        treated = pd.Series(hh.isin(cohort), index=hh)
        # active rule: at least one purchase in the pre window
        pre_buy = tr.loc[(tr["date"] >= w0) & (tr["date"] < s) & tr["household_id"].isin(hh), "household_id"].unique()
        keep = hh[hh.isin(pre_buy)]
        treated = treated.loc[keep]
        Ps = set(cp.loc[cp["campaign_id"].isin(cids), "product_id"])

        t = tr[(tr["date"] >= w0) & (tr["date"] <= w1) & tr["household_id"].isin(keep)].copy()
        t["k"] = ((t["date"] - s).dt.days // 7).astype(int)
        t["promoted"] = t["product_id"].isin(Ps)
        t["spend_P"] = np.where(t["promoted"], t["sales_value"], 0.0)
        g = t.groupby(["household_id", "k"]).agg(spend=("sales_value", "sum"), spend_P=("spend_P", "sum"),
                                                  coupon_all=("coupon_all", "sum"),
                                                  trips=("basket_id", "nunique"))
        r = red_day[(red_day["redemption_date"] >= w0) & (red_day["redemption_date"] <= w1)
                    & red_day["household_id"].isin(keep)].copy()
        r["k"] = ((r["redemption_date"] - s).dt.days // 7).astype(int)
        # coupon_campaign: coupons of any direct-marketing campaign (plan). coupon_first: only the coupons of the
        # campaigns that start on s, the household's first campaign(s) (post hoc split of the same total).
        r["coupon_first"] = np.where(r["campaign_id"].isin(cids), r["coupon_campaign"], 0.0)
        g = g.join(r.groupby(["household_id", "k"])[["coupon_campaign", "coupon_campaign_split", "coupon_first"]].sum(),
                   how="outer")
        rd = r[(r["k"] >= 0) & (r["k"] < Ds) & r["household_id"].isin(cohort)]
        main_red.append({"stack": sid, "n_red": int(rd["n_red"].sum()), "n_unlinked": int(rd["n_unlinked"].sum()),
                         "value": float(rd["coupon_campaign"].sum()), "imputed": float(rd["coupon_imputed"].sum()),
                         "value_first": float(rd["coupon_first"].sum())})
        full = pd.MultiIndex.from_product([keep, range(-PRE, H)], names=["household_id", "k"])
        g = g.reindex(full).fillna(0.0).reset_index()
        g["spend_other"] = g["spend"] - g["spend_P"]
        g["stack"] = sid
        g["treated"] = g["household_id"].map(treated).astype(bool)
        g["period"] = np.select([g["k"] < 0, g["k"] < Ds, g["k"] < Ds + P1], ["pre", "during", "post1"], "post2")
        panels.append(g)

        # household-stack attributes
        pre_mean = g[g["k"] < 0].groupby("household_id")["spend"].mean()
        later = ca[ca["household_id"].isin(cohort) & (ca["start_date"] > s) & (ca["start_date"] <= w1)].copy()
        later["k0"] = ((later["start_date"] - s).dt.days // 7).astype(int)
        new_during = later[later["k0"] < Ds].groupby("household_id").size()
        new_post1 = later[(later["k0"] >= Ds) & (later["k0"] < Ds + P1)].groupby("household_id").size()
        new_post2 = later[(later["k0"] >= Ds + P1)].groupby("household_id").size()
        a = pd.DataFrame({"household_id": keep, "stack": sid, "treated": treated.loc[keep].to_numpy(),
                          "never_treated": keep.isin(never), "pre_mean_spend": pre_mean.reindex(keep).to_numpy()})
        for nm, ser in [("new_camp_during", new_during), ("new_camp_post1", new_post1),
                        ("new_camp_post2", new_post2)]:
            a[nm] = ser.reindex(keep).fillna(0).astype(int).to_numpy()
        a["tercile"] = pd.qcut(a["pre_mean_spend"].rank(method="first"), 3, labels=[1, 2, 3]).astype(int)
        attrs.append(a)
        row.update({"n_treated": int(treated.sum()), "n_controls": int((~treated).sum()),
                    "n_controls_never": int(a.loc[~a["treated"], "never_treated"].sum()),
                    "dropped_inactive_treated": int(len(cohort) - treated.sum()),
                    "n_promoted_products": len(Ps)})
        stack_rows.append(row)
        print(row)

    panel = pd.concat(panels, ignore_index=True)
    attrs = pd.concat(attrs, ignore_index=True)
    panel.to_parquet(D / "panel.parquet", index=False)
    attrs.to_parquet(D / "hh_stack.parquet", index=False)
    st = pd.DataFrame(stack_rows)
    st.to_csv(ROOT / "results" / "b1_stacks.csv", index=False)
    mr = pd.DataFrame(main_red)
    tr_hh = set(attrs.loc[attrs["treated"], "household_id"])
    co_hh = set(attrs.loc[~attrs["treated"], "household_id"])
    during = {"redemptions_by_treated_in_during_window": int(mr["n_red"].sum()),
              "share_of_those_redemptions_unlinked": float(mr["n_unlinked"].sum() / mr["n_red"].sum()),
              "share_of_their_value_imputed": float(mr["imputed"].sum() / mr["value"].sum()),
              "share_of_their_value_from_first_campaign": float(mr["value_first"].sum() / mr["value"].sum())}
    info = {"redemption_valuation": red_info, "main_sample_redemptions": during,
            "households_treated_in_one_stack_and_control_in_another": int(len(tr_hh & co_hh)),
            "panel_rows": int(len(panel)),
            "household_stacks": int(len(attrs)), "treated_households": int(attrs["treated"].sum()),
            "distinct_households": int(attrs["household_id"].nunique()),
            "distinct_control_households": int(attrs.loc[~attrs["treated"], "household_id"].nunique()),
            "feasible_stacks": int(st["feasible"].sum())}
    write_json(ROOT / "results" / "b1_panel_info.json", info)
    print(json.dumps(info, indent=2))


if __name__ == "__main__":
    main()
