"""Figures from saved results. Run from the project root after a1, b2, b4, b5: python3 -I code/c1_figures.py"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
R, F = ROOT / "results", ROOT / "figures"
F.mkdir(exist_ok=True)
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
                     "figure.dpi": 150, "savefig.bbox": "tight"})


def load(name):
    return json.loads((R / name).read_text())


def fig1():
    a = load("a1_hillstrom.json")
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 3.8), gridspec_kw={"wspace": 0.32})
    q = a["history_tercile_cutpoints"]
    labels = ["Bottom third", "Middle third", "Top third"]
    for arm, col, mk, off, name in [("any", INK2, "D", 0.0, "Any e-mail (pooled)"), ("M", BLUE, "o", -0.16, "Men's e-mail"),
                                    ("W", ORANGE, "s", 0.16, "Women's e-mail")]:
        by = a[arm]["by_tercile"]
        x = np.arange(3) + off
        for ax, key, cik in [(axes[0], "att_spend", "att_spend_ci"), (axes[1], "theta_spend", "theta_spend_ci")]:
            y = np.array([by[str(k)][key] for k in (1, 2, 3)])
            lo = np.array([by[str(k)][cik][0] for k in (1, 2, 3)])
            hi = np.array([by[str(k)][cik][1] for k in (1, 2, 3)])
            ax.errorbar(x, y, yerr=[y - lo, hi - y], fmt=mk, color=col, ms=7, lw=2, capsize=0,
                        markeredgecolor="white", markeredgewidth=1.5, label=name)
    axes[0].axhline(0, color=INK2, lw=1)
    axes[0].set_ylabel("Incremental spend per customer, 2 weeks ($)")
    axes[0].set_title("A. Effect of the e-mail on mean spend", loc="left", fontsize=10.5, color=INK)
    axes[1].set_ylabel("Mean spend, no e-mail / e-mail (θ_spend)")
    axes[1].set_ylim(0, 1.2)
    axes[1].axhline(1, color=INK2, lw=1, ls=":")
    axes[1].set_title("B. Control-to-e-mail ratio of mean spend", loc="left", fontsize=10.5, color=INK)
    for ax in axes:
        ax.set_xticks(range(3), labels)
        ax.set_xlim(-0.5, 2.5)
        ax.set_xlabel("Third of prior-year spend")
    axes[0].legend(frameon=False, loc="upper left", fontsize=8.5, ncols=3, columnspacing=1.0, handletextpad=0.3)
    axes[0].set_ylim(top=axes[0].get_ylim()[1] * 1.15)
    fig.text(0.01, -0.06, "Hillstrom (2008) randomized e-mail test, 64,000 customers in two e-mail arms and a no-e-mail "
             f"arm. Thirds of prior-year spend are cut at \\${q[0]:.2f} and \\${q[1]:.2f}.\nPoints: estimates; bars: "
             "pointwise 95% bootstrap intervals (2,000 draws, stratified by randomization arm).", fontsize=8.5,
             color=INK2, va="top")
    fig.savefig(F / "fig1_randomized_by_prior_spend.png")
    plt.close(fig)


def fig2():
    e = pd.read_csv(R / "b2_event_study.csv")
    st = pd.read_csv(R / "b1_stacks.csv")
    st = st[st["feasible"]]
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.6))
    for ax, o, title in [(axes[0], "spend", "A. Total weekly spend ($)"),
                         (axes[1], "spend_P", "B. Spend on promoted products ($)"),
                         (axes[2], "coupon_campaign", "C. Estimated campaign coupon value ($)")]:
        ax.axvspan(-0.5, st["D_weeks"].min() - 0.5, color=BLUE, alpha=0.07, lw=0)
        ax.fill_between(e["k"], e[f"{o}_lo"], e[f"{o}_hi"], color=BLUE, alpha=0.18, lw=0)
        ax.plot(e["k"], e[f"{o}_beta"], color=BLUE, lw=2, marker="o", ms=4)
        ax.axhline(0, color=INK2, lw=1)
        ax.axvline(-0.5, color=INK2, lw=1, ls=":")
        ax.set_title(title, loc="left", fontsize=10.5, color=INK)
        ax.set_xlabel("Weeks since first campaign start")
    axes[0].set_ylabel("Treated − control, relative to week −1")
    axes[0].text(0, axes[0].get_ylim()[1] * 0.92, " inside every stack's window", fontsize=8, color=INK2)
    fig.text(0.01, -0.07, f"The Complete Journey (84.51°), {int(st['n_treated'].sum())} households first targeted "
             "March–August 2017 in 12 stacks; controls never or not yet targeted. Week −1 is the reference.\n"
             "Campaign windows last 5–9 weeks by stack (campaign length rounded up to whole weeks): weeks 0–4 (shaded) are "
             "inside every window, weeks 5–8 mix window and later weeks\nacross stacks, and weeks 9–12 are after every window. "
             "Band: pointwise 95% household-cluster bootstrap interval (999 draws). The targeting rule is not documented; the panel is observational.", fontsize=8.5, color=INK2, va="top")
    fig.savefig(F / "fig2_event_study.png")
    plt.close(fig)


def fig3():
    b2, b4, b5 = load("b2_estimates.json"), load("b4_posthoc_placebo.json"), load("b5_posthoc_sensitivity.json")
    rows = [("Planned: parallel trends in dollars", b2["main"]),
            ("R2: no follow-on through week 8 after (descriptive)", b2["R2_no_followon_campaign"]),
            ("R3: never-targeted controls only", b2["R3_never_treated_controls"]),
            ("R1: within prior-spend third", b2["R1_within_tercile"])]
    vals = []
    for name, r in rows:
        vals.append((name, [(r[f"att_spend|{p}"]["est"], *r[f"att_spend|{p}"]["ci"]) for p in ("during", "post1", "post2")]))
    lt = b5["linear_pretrend_adjusted"]
    vals.append(("Post hoc: linear pre-trend extrapolated", [(lt[f"spend|{p}"]["est"], *lt[f"spend|{p}"]["ci"])
                                                             for p in ("during", "post1", "post2")]))
    mp = b5["proportional"]
    vals.append(("Post hoc: common % trends", [(mp[p]["est"], *mp[p]["ci"]) for p in ("during", "post1", "post2")]))
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.4), gridspec_kw={"width_ratios": [1.9, 1], "wspace": 0.55})
    ax = axes[0]
    n = len(vals)
    for j, (p, col, mk, name) in enumerate([("during", BLUE, "o", "During campaign"),
                                            ("post1", ORANGE, "s", "Weeks 1–4 after"),
                                            ("post2", AQUA, "D", "Weeks 5–8 after")]):
        y = np.arange(n)[::-1] + (0.22 - 0.22 * j)
        est = np.array([v[1][j][0] for v in vals])
        lo = np.array([v[1][j][1] for v in vals])
        hi = np.array([v[1][j][2] for v in vals])
        ax.errorbar(est, y, xerr=[est - lo, hi - est], fmt=mk, color=col, ms=6, lw=2, capsize=0,
                    markeredgecolor="white", markeredgewidth=1.2, label=name)
    ax.axvline(0, color=INK2, lw=1)
    ax.set_yticks(np.arange(n)[::-1], [v[0] for v in vals])
    ax.axhline(1.5, color=INK2, lw=0.8, ls=":")
    ax.set_xlabel("Estimated difference in weekly spend per treated household ($)")
    ax.set_title("A. Estimates by specification", loc="left", fontsize=10.5, color=INK)
    ax.legend(frameon=False, loc="lower right", fontsize=8.5)
    ax.grid(axis="y", visible=False)
    ax2 = axes[1]
    sfx = "_sample_active_in_base_weeks"
    r1 = b2["R1_within_tercile"]["att_spend|during"]
    pl = [("R1 estimate, during campaign\n(for comparison)", r1, BLUE, "o"),
          ("Placebo, within third", b4["overall_within_tercile"][0], INK2, "o"),
          ("Placebo, within third,\npositive spend in weeks −8..−5", b4["overall_within_tercile" + sfx][0], INK2, "s"),
          ("Placebo, no split", b4["overall_by_stack"][0], INK2, "o"),
          ("Placebo, no split,\npositive spend in weeks −8..−5", b4["overall_by_stack" + sfx][0], INK2, "s")]
    for i, (lab, r, col, mk) in enumerate(pl):
        yy = len(pl) - 1 - i
        ax2.errorbar(r["est"], yy, xerr=[[r["est"] - r["ci"][0]], [r["ci"][1] - r["est"]]], fmt=mk, color=col,
                     ms=7, lw=2, capsize=0, markeredgecolor="white")
        near0 = abs(r["est"]) < 1.0  # keep the label clear of the zero line
        ax2.annotate(f"{r['est']:+.1f}", (r["est"], yy), xytext=(10 if near0 else 0, 8), textcoords="offset points",
                     ha="left" if near0 else "center",
                     fontsize=9, color=INK)
    ax2.axvline(0, color=INK2, lw=1)
    ax2.set_yticks(range(len(pl) - 1, -1, -1), [p[0] for p in pl], fontsize=8.5)
    ax2.set_ylim(-0.6, len(pl) - 0.4)
    ax2.set_xlabel("Difference in weekly spend per treated household ($)")
    ax2.set_title("B. Post hoc placebo (weeks −4..−1 vs −8..−5) and R1", loc="left", fontsize=10.5, color=INK)
    ax2.grid(axis="y", visible=False)
    r4 = f"{b2['main']['att_spend_w|during']['est']:.2f}".replace("-", "−")
    fig.text(0.01, -0.06, "95% household-cluster bootstrap intervals (999 draws). Rows below the dotted line in A are post "
             f"hoc and not in the analysis plan. R4 (spend winsorized, {r4} during) is in the robustness table, not "
             "shown.\nB: with no campaign yet, the within-third point estimate exceeds R1's, so R1 and the by-third "
             "estimates are not given a causal reading.",
             fontsize=8.5, color=INK2, va="top")
    fig.savefig(F / "fig3_sensitivity_and_placebo.png")
    plt.close(fig)


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("figures written:", sorted(p.name for p in F.glob("*.png")))
