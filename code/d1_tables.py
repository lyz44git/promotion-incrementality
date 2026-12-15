"""Write the README tables from the saved results, so no table number is typed by hand.

Run from the project root after a1, b1, b2, b4, b5, b7: python3 -I code/d1_tables.py
Each table replaces the text between `<!-- table:NAME -->` and `<!-- /table:NAME -->` in README.md and is also
written to results/tables.md.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"


def load(name):
    return json.loads((R / name).read_text())


def num(x, d=2):
    if x is None:
        return "n/a"
    s = f"{x:.{d}f}"
    if float(s) == 0:
        s = f"{0:.{d}f}" if abs(x) < 0.5 * 10 ** -(d + 2) else f"{x:.{d + 1}f}"   # keep the sign of small values
    return s.replace("-", "−")


def ci(c, d=2, unbounded=(False, False)):
    lo = "−∞" if (unbounded[0] or c[0] is None) else num(c[0], d)
    hi = "+∞" if (unbounded[1] or c[1] is None) else num(c[1], d)
    return f"[{lo}, {hi}]"


def ec(e, d=2):
    return f"{num(e['est'], d)} {ci(e['ci'], d, e.get('ci_unbounded', (False, False)))}"


def pct(x, d=2):
    return f"{100 * x:.{d}f}%"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def build():
    a, b1 = load("a1_hillstrom.json"), load("b1_panel_info.json")
    b2, b4, b5 = load("b2_estimates.json"), load("b4_posthoc_placebo.json"), load("b5_posthoc_sensitivity.json")
    T = {}

    arms = [("any", "Any e-mail"), ("M", "Men's e-mail"), ("W", "Women's e-mail")]
    T["randomized_main"] = table(
        [""] + [n for _, n in arms],
        [["Mean spend, e-mail / no e-mail ($, 2 weeks)"] +
         [f"{num(a[k]['spend']['mean_T'])} / {num(a[k]['spend']['mean_C'])}" for k, _ in arms],
         ["Difference in mean spend ($), HC2 interval"] +
         [f"{num(a[k]['spend']['diff'])} {ci(a[k]['spend']['ci'])}" for k, _ in arms],
         ["Conversion, e-mail / no e-mail"] +
         [f"{pct(a[k]['conversion']['mean_T'])} / {pct(a[k]['conversion']['mean_C'])}" for k, _ in arms],
         ["Difference in conversion (pp), HC2 interval"] +
         [f"{num(100 * a[k]['conversion']['diff'])} {ci([100 * x for x in a[k]['conversion']['ci']])}" for k, _ in arms],
         ["Visit, e-mail / no e-mail"] +
         [f"{pct(a[k]['visit']['mean_T'], 1)} / {pct(a[k]['visit']['mean_C'], 1)}" for k, _ in arms],
         ["Difference in visits (pp), HC2 interval"] +
         [f"{num(100 * a[k]['visit']['diff'], 1)} {ci([100 * x for x in a[k]['visit']['ci']], 1)}" for k, _ in arms],
         ["θ_spend: mean spend, no e-mail / e-mail"] +
         [f"{num(a[k]['theta_spend'])} {ci(a[k]['theta_spend_ci'])}" for k, _ in arms],
         ["θ_conv: conversion, no e-mail / e-mail"] +
         [f"{num(a[k]['theta_conv'])} {ci(a[k]['theta_conv_ci'])}" for k, _ in arms]])

    by = a["any"]["by_tercile"]
    q = a["history_tercile_cutpoints"]
    labels = {"1": f"Bottom third (≤ ${q[0]:.2f})", "2": "Middle third", "3": f"Top third (> ${q[1]:.2f})"}
    rows = [[labels[k], f"{num(by[k]['att_spend'])} {ci(by[k]['att_spend_ci'])}",
             f"{num(by[k]['theta_spend'])} {ci(by[k]['theta_spend_ci'])}",
             f"{num(by[k]['theta_conv'])} {ci(by[k]['theta_conv_ci'])}",
             f"{num(100 * by[k]['att_conv'])} {ci([100 * x for x in by[k]['att_conv_ci']])}",
             f"{num(100 * by[k]['att_visit'], 1)} {ci([100 * x for x in by[k]['att_visit_ci']], 1)}"] for k in "123"]
    s = a["any"]
    rows.append(["Top − bottom", ec(s["att_spend_top_minus_bottom"]), ec(s["P1_theta_spend_top_minus_bottom"]),
                 ec(s["P1_theta_conv_top_minus_bottom"]),
                 f"{num(100 * s['att_conv_top_minus_bottom']['est'])} "
                 f"{ci([100 * x for x in s['att_conv_top_minus_bottom']['ci']])}",
                 f"{num(100 * s['att_visit_top_minus_bottom']['est'], 1)} "
                 f"{ci([100 * x for x in s['att_visit_top_minus_bottom']['ci']], 1)}"])
    T["randomized_by_third"] = table(["Prior-year spend", "Difference in mean spend ($)", "θ_spend", "θ_conv",
                                      "Difference in conversion (pp)", "Difference in visits (pp)"], rows)

    rows = []
    for k, n in arms[1:]:
        s = a[k]
        rows.append([n, " / ".join(num(s["by_tercile"][t]["theta_spend"]) for t in "123"),
                     ec(s["P1_theta_spend_top_minus_bottom"]), ec(s["P1_theta_conv_top_minus_bottom"]),
                     " / ".join(num(s["by_tercile"][t]["att_spend"]) for t in "123"),
                     ec(s["att_spend_top_minus_bottom"]),
                     f"{num(100 * s['att_visit_top_minus_bottom']['est'], 1)} "
                     f"{ci([100 * x for x in s['att_visit_top_minus_bottom']['ci']], 1)}"])
    T["randomized_by_arm"] = table(["", "θ_spend by third (bottom / middle / top)", "θ_spend, top − bottom",
                                    "θ_conv, top − bottom",
                                    "Spend difference by third ($)", "Spend difference, top − bottom ($)",
                                    "Visit difference, top − bottom (pp)"], rows)

    m = b2["main"]
    es = m["event_study"]

    def prow(label, o, d=2):
        p = es[o]["pretrend_p"]
        mark = "" if o == "spend" else " (post hoc)"
        return [label] + [ec(m[f"att_{o}|{w}"], d) for w in ("during", "post1", "post2")] + [
            (num(p) + mark) if p is not None else "n/a"]

    T["panel_main"] = table(
        ["Difference-in-differences per household-week", "During campaign", "Weeks 1–4 after", "Weeks 5–8 after", "Pre-trend p"],
        [prow("Total spend ($)", "spend"), prow("Spend on promoted products ($)", "spend_P"),
         prow("Spend on other products ($)", "spend_other"), prow("Trips (baskets, count)", "trips", 3),
         prow("Estimated campaign coupon value redeemed, any campaign ($)", "coupon_campaign", 3),
         prow("of which coupons of campaigns starting on the first targeting date ($, post hoc)", "coupon_first", 3),
         prow("Coupon discounts recorded on purchases, any source ($)", "coupon_all", 3)])

    def rrow(label, key, src=m):
        r = src[key]
        return [label, num(r["est"], 1), ci(r["ci"], 0, r["ci_unbounded"]), pct(r["share_draws_denominator_le_0"], 1)]

    T["panel_ratio"] = table(
        ["Sales DiD / coupon-value DiD (weekly campaign estimates unless otherwise specified)", "Estimate", "95% interval", "Draws with denominator ≤ 0"],
        [rrow("Planned weekly formula with the main positive-discount filter (Section 3.2)", "ratio_spend_per_coupon_dollar"),
         rrow("R4: spend winsorized at the 99th percentile", "ratio_R4_winsorized"),
         rrow("R5: weekly DiD in recorded coupon discounts from all sources as denominator", "ratio_R5_all_coupon_denominator"),
         rrow("Post hoc: campaign totals with the main positive-discount filter", "posthoc_ratio_cumulative"),
         rrow("Post hoc: coupons of campaigns starting on the first targeting date only, weekly", "posthoc_ratio_first_campaign_coupons"),
         rrow("Post hoc: coupons of campaigns starting on the first targeting date only, totals", "posthoc_ratio_cumulative_first_campaign_coupons"),
         rrow("Post hoc: shared lines split between redemptions", "posthoc_ratio_split_valuation")])

    specs = [("Planned (main)", m), ("R1: within prior-spend third", b2["R1_within_tercile"]),
             ("R2: no follow-on campaign through week 8 after (descriptive)", b2["R2_no_followon_campaign"]),
             ("R3: never-targeted controls only", b2["R3_never_treated_controls"])]
    rows = [[n] + [ec(r[f"att_spend|{w}"]) for w in ("during", "post1", "post2")]
            + [num(r["event_study"]["spend"]["pretrend_p"]) + ("" if r is m else " (post hoc)")] for n, r in specs]
    rows.append([f"R4: spend winsorized at the 99th percentile (${num(b2['winsor_cap_weekly_spend'])} a week)"]
                + [ec(m[f"att_spend_w|{w}"]) for w in ("during", "post1", "post2")]
                + [num(es["spend_w"]["pretrend_p"]) + " (post hoc)"])
    T["panel_robustness"] = table(
        ["Total-spend DiD ($ per treated household per week)", "During campaign", "Weeks 1–4 after", "Weeks 5–8 after", "Pre-trend p"], rows)

    rows = []
    for g, n in [(1, "Bottom third"), (2, "Middle third"), (3, "Top third")]:
        r = b2[f"tercile_{g}"]
        rows.append([n, str(r["n_treated"]), num(r["treated_mean_spend_pre"], 1)]
                    + [ec(r[f"att_spend|{w}"]) for w in ("during", "post1", "post2")]
                    + [ec(r["theta_inframarginal"]),
                       f"{num(r['ratio_spend_per_coupon_dollar']['est'], 0)} "
                       f"{ci(r['ratio_spend_per_coupon_dollar']['ci'], 0, r['ratio_spend_per_coupon_dollar']['ci_unbounded'])}",
                       " / ".join(pct(r["treated_share_new_campaign"][w], 0) for w in ("during", "post1", "post2"))])
    tb = b2["top_minus_bottom"]
    p2 = b2["P2_ratio_top_minus_bottom"]
    rows.append(["Top − bottom", "", ""] + [ec(tb[f"spend|{w}"]) for w in ("during", "post1", "post2")]
                + [ec(b2["P1_theta_top_minus_bottom"]), f"{num(p2['est'], 0)} {ci(p2['ci'], 0, p2['ci_unbounded'])}", "next table"])
    T["panel_by_third"] = table(
        ["Pre-window spend", "Treated households", "Pre spend ($/week)", "Weekly spend DiD, during", "Weekly spend DiD, weeks 1–4 after",
         "Weekly spend DiD, weeks 5–8 after", "Panel θ", "Weekly sales DiD / weekly estimated coupon-value DiD (main rule)",
         "Starting another campaign (during, post hoc / 1–4 / 5–8)"], rows)
    T["panel_by_third_other"] = table(
        ["Top − bottom third (weekly DiD differences in dollars, window shares in pp)", "During campaign", "Weeks 1–4 after", "Weeks 5–8 after"],
        [[n] + [ec(tb[f"{o}|{w}"], d) for w in ("during", "post1", "post2")]
         for n, o, d in [("Spend on promoted products ($)", "spend_P", 2), ("Spend on other products ($)", "spend_other", 2),
                         ("Estimated campaign coupon value ($)", "coupon_campaign", 3),
                         ("Coupon discounts, any source ($)", "coupon_all", 3)]]
        + [["Share of treated households starting another campaign (pp; during: post hoc)"]
           + [f"{num(100 * tb[f'share_new_campaign|{w}']['est'], 0)} "
              f"{ci([100 * x for x in tb[f'share_new_campaign|{w}']['ci']], 0)}" for w in ("during", "post1", "post2")]])

    sfx = "_sample_active_in_base_weeks"
    n = b4["n_household_stacks"]
    T["placebo"] = table(
        ["Post hoc placebo, weeks −4 to −1 vs. −8 to −5 (spending gaps in $ per household-week)", "Main sample", "Positive spend in weeks −8..−5 (thirds re-formed)"],
        [["Household-stacks", f"{n['main']:,}", f"{n['active_in_base_weeks']:,}"],
         ["No split", ec(b4["overall_by_stack"][0]), ec(b4["overall_by_stack" + sfx][0])],
         ["Within prior-spend third", ec(b4["overall_within_tercile"][0]), ec(b4["overall_within_tercile" + sfx][0])],
         ["Bottom / middle / top third", " / ".join(num(x["est"]) for x in b4["by_tercile"]),
          " / ".join(num(x["est"]) for x in b4["by_tercile" + sfx])]])

    lt, pr = b5["linear_pretrend_adjusted"], b5["proportional"]
    T["trend_sensitivity"] = table(
        ["Untreated trend (spending gaps in $ per household-week)", "During campaign", "Weeks 1–4 after", "Weeks 5–8 after"],
        [["Planned: common dollar trends, total spend"] + [ec(m[f"att_spend|{w}"]) for w in ("during", "post1", "post2")],
         ["Post hoc: linear pre-trend continues, total spend"] + [ec(lt[f"spend|{w}"]) for w in ("during", "post1", "post2")],
         ["… promoted products"] + [ec(lt[f"spend_P|{w}"]) for w in ("during", "post1", "post2")],
         ["… other products"] + [ec(lt[f"spend_other|{w}"]) for w in ("during", "post1", "post2")],
         ["Post hoc: common percentage trends, total spend"] + [ec(pr[w]) for w in ("during", "post1", "post2")]])

    ty, lo = b5["theta_by_campaign_type"], b5["theta_leave_one_stack_out"]
    T["theta_concentration"] = table(
        ["Sample", "Treated households", "Panel θ"],
        [["All 12 stacks (planned estimate)", str(b2["n_treated"]), ec(m["theta_inframarginal"])],
         ["Type A stacks only (11, 15)", str(ty["A"]["n_treated"]), ec(ty["A"]["theta"])],
         ["Type B and C stacks only", str(ty["BC"]["n_treated"]), ec(ty["BC"]["theta"])],
         [f"Without stack 11 ({pct(lo['11']['share_of_treated_promoted_spend'], 0)} of treated promoted-product spend)",
          str(b2["n_treated"] - lo["11"]["n_treated_dropped"]), ec(lo["11"]["theta"])],
         [f"Without stack 15 ({pct(lo['15']['share_of_treated_promoted_spend'], 0)} of treated promoted-product spend)",
          str(b2["n_treated"] - lo["15"]["n_treated_dropped"]), ec(lo["15"]["theta"])]])

    b7 = load("b7_posthoc_literal_matching.json")
    rules = ("current", "literal")

    window = b7["first_window_redemptions_by_treated"]
    if window["current"]["n"] != window["literal"]["n"]:
        raise ValueError("Matching rules must use the same number of records.")
    n_window = window["current"]["n"]

    def thirds(r):
        return " / ".join(num(b7[f"tercile_{g}"][r]["ratio"]["est"], 0) for g in (1, 2, 3))

    T["literal_matching"] = table(
        ["Matching rule for campaign redemptions", "Positive coupon discount required (main)",
         "No positive-discount filter (literal wording, post hoc)"],
        [[f"Redemptions by treated households in their first windows (of {n_window})"]
         + [f"{b7['first_window_redemptions_by_treated'][r]['matched']} matched, "
            f"{b7['first_window_redemptions_by_treated'][r]['matched_at_zero']} of them at $0" for r in rules],
         ["Estimated coupon value per treated household over the window ($)"]
         + [num(b7["main"][r]["treated_mean_coupon_value_over_window"]) for r in rules],
         ["Weekly coupon value difference-in-differences ($)"]
         + [ec(b7["main"][r]["weekly_coupon_value_difference"], 3) for r in rules],
         ["Weekly ratio, all treated households"]
         + [f"{num(b7['main'][r]['ratio']['est'], 1)} {ci(b7['main'][r]['ratio']['ci'], 0)}" for r in rules],
         ["Weekly ratio by pre-window third (bottom / middle / top)"] + [thirds(r) for r in rules],
         ["P2, weekly ratio difference (top − bottom third)"]
         + [f"{num(b7['P2_ratio_top_minus_bottom'][r]['est'], 0)} "
            f"{ci(b7['P2_ratio_top_minus_bottom'][r]['ci'], 0, b7['P2_ratio_top_minus_bottom'][r]['ci_unbounded'])}"
            for r in rules]])
    return T


def main():
    T = build()
    note = {k: " (planned)" for k in ("randomized_main", "randomized_by_third", "randomized_by_arm")}
    note["panel_main"] = " (planned; only estimated campaign coupon values use the main matching filter, which the plan does not state; entries marked post hoc are not in the plan)"
    note["panel_ratio"] = " (row labels give the plan status; R4 and R5 are planned robustness checks)"
    note["panel_robustness"] = " (planned estimates; the pre-trend p-values for R1–R4 are post hoc)"
    note["panel_by_third"] = " (planned; only estimated campaign coupon values use the main matching filter, which the plan does not state; the share starting another campaign during the window is post hoc)"
    note["panel_by_third_other"] = note["panel_by_third"]
    note["placebo"] = " (post hoc, not in the plan)"
    note["literal_matching"] = (" (post hoc, not in the plan; the main column repeats the main estimates, which use"
                                " the positive-discount filter)")
    for k in ("trend_sensitivity", "theta_concentration"):
        note[k] = " (post hoc, not in the plan, except the first row, which repeats the planned estimate)"
    (R / "tables.md").write_text("Generated by code/d1_tables.py from results/. Labels in parentheses give the plan status.\n\n"
                                 + "\n\n".join(f"### {k}{note.get(k, '')}\n\n{v}" for k, v in T.items()) + "\n",
                                 encoding="utf-8")
    p = ROOT / "README.md"
    s = p.read_text(encoding="utf-8")
    for k, v in T.items():
        pat = re.compile(rf"(<!-- table:{k} -->\n).*?(<!-- /table:{k} -->)", re.S)  # blank lines keep the table a block
        if not pat.search(s):
            print("no marker in README for", k)
            continue
        s = pat.sub(lambda mm: mm.group(1) + "\n" + v + "\n\n" + mm.group(2), s)
    p.write_text(s, encoding="utf-8")
    print("tables written:", ", ".join(T))


if __name__ == "__main__":
    main()
