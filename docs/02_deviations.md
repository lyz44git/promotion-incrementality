# Deviations from the analysis plan and revision log

The framework (`00_framework.md`) and plan (`01_analysis_plan.md`) are unchanged since their hashes were recorded in
`logs/plan_hash.txt` (2026-12-13 18:53:21 CST). The hash record is the author's own; it shows the files are
unchanged, not when the analysis was run. This file lists every difference between the plan and what was done.

- **Version 1**: 2026-12-13, first release.
- **Version 2**: 2026-12-14, after an external review of version 1.

"Before results" means the decision was taken before any treated–control comparison was seen. "After results"
means it was taken after.

## Execution and code

| # | Plan | Version 1 | Version 2 | When decided | Effect on reported numbers |
|---|---|---|---|---|---|
| 1 | Part A: bootstrap "stratified by arm". | The pooled "any e-mail" estimates resampled the men's and women's arms together, so their mix varied across draws. | Each of the three randomization arms is resampled at its own size. | After results (v2) | Pooled intervals change by at most 0.01 (for example θ_conv CI 0.44–0.65 becomes 0.43–0.65). Single-arm results are unchanged. |
| 2 | Part A: ATT for visit, conversion and spend by third, with top − bottom differences. | Visit by third, and the top − bottom differences for conversion and visit, were computed in part but not saved. | Saved and reported (Section 5). | After results (v2) | New numbers only. |
| 3 | Part A: per-covariate F-tests plus a joint multinomial-logit LR test. | One F-test per indicator; categorical variables were split into dummies. | Adds one chi-square test per whole categorical variable. | After results (v2) | Zip type p = 0.58 and channel p = 0.46. |
| 4 | Part B: each redemption is valued at the sum of `coupon_disc + coupon_match_disc` on the household's same-day lines of covered products. | Implemented with a de-duplication by product, without unique line ids. In these data it gives exactly the plan's values: no redemption matches two lines of the same product. In other data it would depend on row order. | Unique line and redemption ids; the result does not depend on row order (tested). | After results (v2) | None. Mean linked value $1.22 and total value are unchanged. |
| 5 | Part B: plan's valuation rule. | A line covered by two coupons redeemed on the same day counts for both (47 lines). | Kept as the main rule. Post hoc sensitivity: the line's discount is split equally between the two coupons. | After results (v2) | Mean linked value $1.18 instead of $1.22. The ratio is 1.1 under both rules. |
| 6 | Part B: "campaign coupon dollars", i.e. coupons of any campaign in the window. | As planned. | Adds coupons of the first campaign only (post hoc). | After results (v2) | $0.25 of the $0.29 per household comes from the first campaign. |
| 7 | Part B: per-dollar ratio = ATT(total spend, during) / ATT(campaign coupon dollars, during), both per week. The framework says "ATT on spend in the promotion window ÷ mean promotion dollars redeemed … in that window". | Weekly ratio only. | Weekly ratio kept as planned. Adds the ratio of campaign totals (post hoc); campaigns last 5–9 weeks, so the two weight stacks differently. | After results (v2) | 1.1 (CI −42 to 44) weekly; −1.4 (CI −45 to 41) on totals. |
| 8 | Ratio intervals: percentile. | After the first run, ratio draws with a zero denominator gave NaN. The interval was switched to order statistics, without interpolation, before version 1 was released. | Also reports the shares of draws with a non-positive denominator or a non-finite ratio, and flags unbounded interval ends. Infinite values are written as null; results files are strict JSON (tested). | v1: after the first run; v2: after results | Bottom-third and top − bottom ratios are reported as unbounded. Point estimates are unchanged. |
| 9 | Pre-trend Wald test "for total spend"; version 1 computed it for every outcome. | Campaign coupons are zero before the campaign, so the test is degenerate; the JSON reported p = 1.0. | Marked "not computable" when the pre-period covariance is rank-deficient. | After results (v2) | None (the README showed "–"). |
| 10 | Part B heterogeneity: "the estimands above by tercile", with top − bottom differences. | Saved: spend by third; θ, ratio and spend top − bottom. Not saved: follow-on campaign shares by third; top − bottom for promoted-product spend, other spend and coupon value. | Saved and reported (Section 6). | After results (v2) | New numbers only. |
| 11 | "A design-stage minimum detectable effect … from the bootstrap SE." | Reported as power. | Labelled approximate: 2.8 × the realized bootstrap SE. This is not a design-stage calculation. | After results (v2) | Wording only ($2.77). |
| 12 | Tables. | Typed by hand. One upper bound was mis-rounded (0.70 [0.26, 1.15]; the bound is 1.1447). Tercile cut points were rounded to $91 and $255 with exact inequality signs. | All README tables are generated from `results/` by `code/d1_tables.py`. Cut points are $91.14 and $254.61. | After results (v2) | Rounding only. |
| 13 | – | 6 tests. | 19 test cases (the strict-JSON check runs once per results file): valuation, three-arm bootstrap, households in two stacks, ratio flags, strict JSON, degenerate pre-trend test, complete event weeks. | v2 | – |

## Post hoc analyses (not in the plan)

| Analysis | Version | Why it was added |
|---|---|---|
| Within-third placebo, weeks −4..−1 against −8..−5 | 1 | The planned estimates were positive in every third while the overall estimate was near zero. |
| Same placebo on households active in weeks −8..−5 only | 2 | The main sample requires a purchase anywhere in weeks −8..−1, which includes the placebo's outcome weeks. |
| Linear extrapolation of the pre-period trend; common percentage trends | 1 | The pre-period coefficients fall steadily, although the joint test passes. |
| Trend-adjusted estimate for non-promoted products | 2 | Needed to report the composition behind the trend-adjusted total. |
| θ by campaign type | 1 | The θ interval is narrow for a single campaign panel. |
| θ leaving out one stack at a time | 2 | Two Type A stacks hold 98% of the treated promoted-product spend. |
| First-campaign coupons; split valuation; campaign-total ratio | 2 | See rows 5–7 above. |
| Composition of the planned thirds ($68 vs $43 a week in the top third); sample needed for a ratio SE of one | 1 | Explaining the placebo and the per-dollar result. |

A first version of the percentage-trend check averaged each household's ratio to its own pre-window mean. It was
dropped before version 1 was released because households with near-zero pre-window spend dominate such an average.
The ratio-of-means version replaced it. This is recorded in `code/b5_posthoc_sensitivity.py`.

## Interpretation changes in version 2

- **θ in the randomized test.** θ_spend is stated as a ratio of mean spend without and with an e-mail. θ_conv is the
  share of e-mailed buyers who would have bought anyway only under monotonicity: no customer is deterred by the
  e-mail. Without it, θ_conv is an upper bound on that share. The sentence that carried θ over to discount dollars
  was removed: the e-mails had no discount.
- **θ in the panel.** Reported as the ratio of counterfactual to actual promoted-product spend. It can exceed one.
  The framework's reading as a share of coupon dollars is no longer used. Version 1's "at least 95% of coupon
  dollars" was removed.
- **Trend assumptions.** Version 1 said the total-spend effect "lies between about zero and +$4". Version 2 reports
  each estimate conditional on its trend assumption. The no-split placebo, which also fails in the main sample, is
  now in the abstract.
- **Persistence.** Version 1 said "no specification shows higher spend after the campaign". That was wrong: R1 and
  the trend-adjusted estimates are positive. Version 2 states that the data do not rule out positive persistence.
- **Mechanism.** The claim that any effect "worked through the mailer rather than the coupon price" was removed.
  The design does not separate the two.
- **Timing.** "Before any outcome was estimated" became "before any comparison between promoted and non-promoted
  customers". The structural checks run before the plan computed pooled spend scales and coupon totals that do not
  split households by treatment. The plan itself states that the Hillstrom arm-level averages were known in rough
  terms.
- **Equivalence of the estimator.** The equality with the weighted fixed-effects regression is stated for the
  collapsed household-stack data used here. It does not hold for a regression on raw household-weeks when campaign
  lengths differ.

## Text revision of version 2 (2026-12-14)

The README prose was rewritten for clarity, and the data section was expanded. No estimate, table of results or
figure changed.
- **Data description.** Section 3 now describes both datasets: the Hillstrom test design and variables, as given in
  the source post, and the Complete Journey tables, campaign types and money fields, as given in the package
  documentation. The new figures (sample composition, coverage, campaign counts) come from
  `code/a0_describe_data.py`, which writes `results/a0_data_description.json`. The script is descriptive, pools all
  customers and households, and was added after the plan.
- **Type A coupons.** The package documentation states that each household in a Type A campaign received 16 coupons
  from the campaign's pool, selected on its prior purchases, and that the data do not record which 16. Promoted
  products for the Type A stacks are therefore the whole pool. The README now says so in Sections 3.2, 6 and 10: an
  effect concentrated on a household's 16 coupons would be diluted in promoted-product spend.
- **E-mail content.** "The e-mails carried no stated discount" became "the source describes no discount in the
  e-mails", which is what the source supports. "A US retailer" became "a retailer", because the source does not
  name the retailer's country. The hashed plan's wording is left as it was.
