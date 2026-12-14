"""POST HOC (not in the analysis plan): placebo for the within-tercile comparison.

Motivation: the planned overall estimate is near zero while the planned within-tercile estimates are positive in
every tercile. Terciles are formed from spend in the same pre window that serves as the baseline, so treated and
control households in one tercile can revert to their own means at different rates. This placebo uses only weeks
before any campaign: terciles are formed on weeks -8..-5, and the "effect" is measured in weeks -4..-1, when no
household has received a campaign. A non-zero placebo shows how much the within-tercile design produces without
any treatment. Run from the project root: python3 -I code/b4_posthoc_placebo.py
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

CFG = json.loads((ROOT / "code" / "config.json").read_text())
B, SEED = CFG["complete_journey"]["bootstrap_draws"], CFG["seed"]


def main():
    p = pd.read_parquet(ROOT / "data" / "derived" / "panel.parquet")
    p = p[p["k"] < 0]
    key = ["stack", "household_id"]
    a = p[p["k"] <= -5].groupby(key).agg(base=("spend", "mean"), treated=("treated", "first"))
    a["placebo_post"] = p[p["k"] >= -4].groupby(key)["spend"].mean()
    a = a.reset_index()
    a["tercile"] = a.groupby("stack")["base"].transform(
        lambda x: pd.qcut(x.rank(method="first"), 3, labels=[1, 2, 3]).astype(int))
    d = (a["placebo_post"] - a["base"]).to_numpy()[:, None]
    lvl = a[["placebo_post"]].to_numpy()
    out = {}

    def run(a, d, lvl, suffix=""):
        for name, cell, grp in [("overall_by_stack", a["stack"].astype(str), None),
                                ("overall_within_tercile", a["stack"].astype(str) + "_" + a["tercile"].astype(str), None),
                                ("by_tercile", a["stack"].astype(str) + "_" + a["tercile"].astype(str), "tercile")]:
            m = Stacked(cell.to_numpy(), a["treated"].to_numpy(), a["household_id"].to_numpy(), d, lvl)
            if grp:
                m.set_groups(a[grp].to_numpy() - 1)
            att, _ = m.estimate()
            batt, _ = m.bootstrap(B, SEED)
            lo, hi = ci(batt[:, :, 0])
            out[name + suffix] = [{"est": float(att[g, 0]), "ci": [float(lo[g]), float(hi[g])]}
                                  for g in range(att.shape[0])]

    run(a, d, lvl)
    # Variant added after the first release: the main sample requires a purchase anywhere in weeks -8..-1, which
    # includes the placebo's own outcome weeks. Here the sample and the thirds use weeks -8..-5 only.
    b = a[a["base"] > 0].copy()
    b["tercile"] = b.groupby("stack")["base"].transform(
        lambda x: pd.qcut(x.rank(method="first"), 3, labels=[1, 2, 3]).astype(int))
    run(b, (b["placebo_post"] - b["base"]).to_numpy()[:, None], b[["placebo_post"]].to_numpy(),
        "_sample_active_in_base_weeks")
    out["n_household_stacks"] = {"main": int(len(a)), "active_in_base_weeks": int(len(b))}
    # composition of the planned terciles (formed on the full pre window): pre-window mean spend, treated vs controls
    hs = pd.read_parquet(ROOT / "data" / "derived" / "hh_stack.parquet")
    comp = hs.groupby(["tercile", "treated"])["pre_mean_spend"].agg(["mean", "median", "count"]).round(2)
    out["planned_tercile_composition"] = {f"t{t}_{'treated' if tr else 'control'}": r.to_dict()
                                          for (t, tr), r in comp.iterrows()}
    write_json(ROOT / "results" / "b4_posthoc_placebo.json", out)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
