# Analysis plan: incrementality, inframarginal share and persistence of customer promotions

Written 2026-12-13 after the structural checks in `code/s01_verify_structure.py` (variable meanings, coverage,
campaign timing, linkage of coupon redemptions to transaction lines) and **before** any outcome was compared between
promoted and non-promoted customers in either dataset. The economics and predictions are in `00_framework.md`,
written before any dataset was opened. The SHA-256 of this file is recorded in `logs/plan_hash.txt` before the first
estimation run. Every analysis below is reported whatever its result. Anything added later is labelled post hoc.

What was known before this plan: the arm-level averages of the Hillstrom data are widely reported (the 2008
challenge and the uplift-modelling literature), so the overall email effects were known in rough terms. The
prior-spend analyses below were not run on either dataset before the plan was fixed.

## Data

**A. Hillstrom (2008) e-mail experiment.** 64,000 customers of a US retailer who purchased in the previous twelve
months, randomly assigned in equal thirds to a men's-merchandise e-mail, a women's-merchandise e-mail, or no e-mail.
Outcomes over the following two weeks: visit, conversion, spend (dollars). Pre-treatment covariates: recency, prior
year spend (`history`), men's/women's purchase flags, zip type, newbie, channel. Source: CSV linked from the
challenge post (blog.minethatdata.com, 2008-03-20). No licence is stated; the file is used for analysis only and
is not redistributed. SHA-256 in `data/README.md`.

**B. The Complete Journey (84.51°).** Grocery transactions of 2,469 frequent-shopper households, 2017-01-01 to
2017-12-31, with direct-marketing campaign receipt (27 campaigns, 6,589 household-campaign receipts, 1,559
households), campaign dates, coupon-to-product lists and 2,102 coupon redemptions. Obtained through the CRAN package
`completejourney` 1.1.1 (package licence CC0; data originate from the 84.51° Complete Journey 2.0 release) from its
GitHub data folder. Not redistributed. Campaign targeting is **not random**; this part is observational.

## Part A — randomized benchmark (Hillstrom)

- Arms: Men's e-mail (M), Women's e-mail (W), any e-mail (M ∪ W), each against No e-mail (C).
- **ATT** (here ATE, by randomization): difference in means of spend, conversion and visit, HC2 robust SEs.
- **Inframarginal share**: θ_conv = conv(C)/conv(E), the share of buyers among e-mailed customers who would have
  bought anyway; θ_spend = spend(C)/spend(E), the share of e-mailed customers' spend that would have occurred anyway.
  95% CIs from 2,000 bootstrap draws stratified by arm (seed 20261213), percentile intervals.
- **Heterogeneity by prior spend**: terciles of `history` with cut points from the pooled sample (all arms;
  pre-treatment). ATT, θ_conv and θ_spend by tercile; differences top − bottom with bootstrap CIs.
- **Design check**: covariate balance across the three arms (per-covariate F-tests and a joint multinomial-logit
  likelihood-ratio test).
- **Robustness (fixed)**: covariate-adjusted ATT using the fully interacted estimator (Lin, 2013).

## Part B — observational panel (Complete Journey)

**Event and stacks.** A household's event is the start date s of its first campaign. Households whose first
campaign started before 2017 are dropped. A stack is all households first treated on date s plus clean controls.
Event time is in 7-day bins k = floor((date − s)/7). Windows, fixed per stack:
- pre: k = −8 … −1 (8 weeks);
- during: k = 0 … D_s − 1, with D_s = ceil(length in days / 7) of the longest campaign starting on s;
- post1: the 4 weeks after the during window; post2: the next 4 weeks.
A stack is used only if its whole window lies inside 2017. With the observed campaign dates this keeps first
campaigns starting from March to August 2017.

**Controls.** Households never treated in the data, plus households whose first campaign starts after the end of
the stack's post2 window (not yet treated through the window). Households first treated earlier or inside the
window are not controls for that stack.

**Sample rule.** Treated and control households must have at least one purchase in the stack's pre window (active
customers). Zero spend after that is kept as an outcome (attrition is part of retention).

**Outcomes** (per household-week): total spend (`sales_value`, dollars the retailer receives); spend on the
promoted products P_s (union of products covered by coupons of the campaigns starting on s); spend on other
products; campaign coupon dollars; all coupon dollars (`coupon_disc + coupon_match_disc`, any source); trips
(distinct baskets).

**Campaign coupon dollars.** Each redemption is valued at the sum of `coupon_disc + coupon_match_disc` on the
household's transaction lines of the same day whose product is covered by that coupon. Redemptions without such a
line (46% of all) are valued at the mean linked value of the same campaign (overall mean if a campaign has none).
Controls have no campaign coupons in the window by construction.

**Estimator.** Stacked difference-in-differences with the corrective weights of Wing, Freedman and Hollingsworth
(2024): treated weight 1; control weight (N_s^T/N^T)/(N_s^C/N^C). Equivalent to a weighted regression of the
outcome on treated × period (or × event week) with household-by-stack and stack-by-period fixed effects; computed
in closed form on household-stack differences from the pre-window mean. Event-study coefficients use week −1 as the
reference. Inference: household cluster bootstrap (households resampled with all their stack copies), B = 999,
seed 20261213, percentile 95% CIs.

**Estimands.**
1. ATT per week on total spend in during, post1, post2.
2. **Incremental spend per promotion dollar** = ATT(total spend, during) / ATT(campaign coupon dollars, during).
   Mailing and printing costs are not observed, so the denominator is redeemed coupon value only.
3. **Inframarginal share** θ = 1 − ATT(spend on P_s, during) / mean treated spend on P_s in during. Read as the
   share of coupon dollars paid on purchases that would have occurred anyway under the assumption in the framework.
4. **Persistence**: ATT on total spend in post1 and post2; also the ATT on campaign coupon dollars and the share of
   treated households starting another campaign in those windows, which show how much of the post period is itself
   promoted.
5. **Spillover (P4)**: ATT on spend on products outside P_s, during.
6. **Heterogeneity**: terciles of mean weekly total spend over the pre window, cut within each stack over treated
   and controls together; the estimands above by tercile, with the comparison made within tercile (stack ×
   tercile × period fixed effects). Differences top − bottom with bootstrap CIs.

**Checks.** Event-study pre coefficients (k = −8 … −2) for total spend, with a joint Wald test using the bootstrap
covariance. Rule: if p < 0.05, the during and post estimates are reported but labelled as not supported by the
parallel-trends check, and no causal reading is given for that outcome. A design-stage minimum detectable effect
(80% power, 5% two-sided) is reported from the bootstrap SE.

**Robustness (fixed list, all reported).** R1: comparison within prior-spend tercile for the overall ATT. R2:
persistence with treated households restricted to those starting no other campaign before the end of post2. R3:
never-treated controls only. R4: household-week spend winsorized at the pooled 99th percentile. R5: per-dollar
ratio with ATT(all coupon dollars) as the denominator.

## Decision rules for the predictions

A prediction is **supported** if the relevant 95% CI excludes zero in the predicted direction, **contradicted** if
it excludes zero in the other direction, and **not distinguishable** otherwise.
- P1: θ(top tercile) − θ(bottom tercile) > 0 (Part A, θ_spend and θ_conv; Part B, θ).
- P2: ratio(top) − ratio(bottom) < 0 (Part B).
- P3: ATT(post1) < ATT(during) overall; sign of post ATT by tercile (≥ 0 bottom, ≤ 0 top) described with CIs.
- P4: ATT on other-product spend small relative to ATT on P_s spend; described with CIs.

## Scope

Neither dataset comes from an experiment designed or run by the author of this analysis. Part A is a reanalysis of
public randomized data; Part B is an observational study of non-random targeting. No result is simulated.
