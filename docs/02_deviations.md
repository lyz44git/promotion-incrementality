# Deviations from the analysis plan and revision log

The framework (`00_framework.md`) and plan (`01_analysis_plan.md`) are unchanged since their hashes were recorded in
`logs/plan_hash.txt` (2026-12-13 18:53:21 CST). The hash record is the author's own; it shows the files are
unchanged, not when the analysis was run. This file lists each difference between the plan and what was done that has
been identified, and each revision.

- **Version 1**: 2026-12-13, first release.
- **Version 2**: 2026-12-14, after an external review of version 1.
- **Version 2.1**: 2026-12-14, a text revision (below).
- **Version 2.2**: 2026-12-14, after two further external reviews (below).
- **Version 2.3**: 2026-12-14, after a fourth round of two reviews (below).
- **Version 2.4**: 2026-12-14, after a fifth round of two reviews (below).
- **Version 2.5**: 2026-12-14, after a sixth review (below).
- **Version 2.6**: 2026-12-14, after a seventh review (below).
- **Version 2.7**: 2026-12-14, after an eighth review (below), with label and test fixes after a ninth review of
  commit b0a5530 (end of the Version 2.7 section).

"Before results" means the decision was taken before any treated–control comparison was seen. "After results"
means it was taken after.

## Execution and code

| # | Plan | Version 1 | Version 2 | When decided | Effect on reported numbers |
|---|---|---|---|---|---|
| 1 | Part A: bootstrap "stratified by arm". | The pooled "any e-mail" estimates resampled the men's and women's arms together, so their mix varied across draws. | Each of the three randomization arms is resampled at its own size. | After results (v2) | Pooled intervals change by at most 0.01 (for example θ_conv CI 0.44–0.65 becomes 0.43–0.65). Single-arm results are unchanged. |
| 2 | Part A: ATT for visit, conversion and spend by third, with top − bottom differences. | Visit by third, and the top − bottom differences for conversion and visit, were computed in part but not saved. | Saved and reported (Section 5). | After results (v2) | New numbers only. |
| 3 | Part A: per-covariate F-tests plus a joint multinomial-logit LR test. | One F-test per indicator; categorical variables were split into dummies. | Adds one chi-square test per whole categorical variable. | After results (v2) | Zip type p = 0.58 and channel p = 0.46. |
| 4 | Part B: each redemption is valued at the sum of `coupon_disc + coupon_match_disc` on the household's same-day lines of covered products. | Implemented with a de-duplication by product, without unique line ids. With the coupon-discount condition held fixed, it gives the same values as unique ids: no redemption matches two lines of the same product. In other data it would depend on row order. Both versions match only lines with `coupon_disc > 0`, a condition the plan's wording omits, although the plan's 46% unmatched share is the share under it (see Versions 2.4 and 2.5). | Unique line and redemption ids; the result does not depend on row order (tested). | After results (v2) | Unique ids: none; mean linked value $1.22 and total value unchanged. Discount condition: without it the total falls from $2,572 to $1,589 and the weekly ratio is 2.0 (CI −78 to 81) instead of 1.1 (post hoc, version 2.5). |
| 5 | Part B: plan's valuation rule. | A line covered by two coupons redeemed on the same day counts for both (47 lines). | Kept as the main rule. Post hoc sensitivity: the line's discount is split equally between the two coupons. | After results (v2) | Mean linked value $1.18 instead of $1.22. Both weekly ratios round to 1.1 (1.09 and 1.12). |
| 6 | Part B: "campaign coupon dollars", i.e. coupons of any campaign in the window. | As planned. | Adds coupons of the campaigns starting on the first targeting date only (post hoc). | After results (v2) | $0.25 of the $0.29 per household comes from those campaigns. |
| 7 | Part B: per-dollar ratio = ATT(total spend, during) / ATT(campaign coupon dollars, during), both per week. The framework says "ATT on spend in the promotion window ÷ mean promotion dollars redeemed … in that window". | Weekly ratio only. | The main implementation applies the planned weekly formula with the filter in row 4. The plan omits the filter. A post hoc comparison retains the filter and uses campaign totals. Campaigns last 5–9 weeks, so the two ratios weight stacks differently. | After results (v2) | 1.1 (CI −42 to 44) weekly; −1.4 (CI −45 to 41) on totals. |
| 8 | Ratio intervals: percentile. | After the first run, ratio draws with a zero denominator gave NaN. The interval was switched to order statistics, without interpolation, before version 1 was released. | Also reports the shares of draws with a non-positive denominator or a non-finite ratio, and flags unbounded interval ends. Infinite values are written as null; results files are strict JSON (tested). | v1: after the first run; v2: after results | Bottom-third and top − bottom ratios are reported as unbounded. Point estimates are unchanged. |
| 9 | Pre-trend Wald test "for total spend"; version 1 computed it for every outcome. | Campaign coupons are zero before the campaign, so the test is degenerate; the JSON reported p = 1.0. | Marked "not computable" when the pre-period covariance is rank-deficient. | After results (v2) | None (the README showed "–"). |
| 10 | Part B heterogeneity: "the estimands above by tercile", with top − bottom differences. | Saved: spend by third; θ, ratio and spend top − bottom. Not saved: follow-on campaign shares by third; top − bottom for promoted-product spend, other spend and coupon value. | Saved and reported (Section 6). The top − bottom difference in follow-on campaign shares, with its bootstrap interval, was still missing and was added in version 2.2. | After results (v2, v2.2) | New numbers only. |
| 11 | "A design-stage minimum detectable effect … from the bootstrap SE." | Reported as power. | Labeled approximate: 2.8 × the realized bootstrap SE. This is not a design-stage calculation. | After results (v2) | Wording only ($2.77). |
| 12 | Tables. | Typed by hand. One upper bound was mis-rounded (0.70 [0.26, 1.15]; under version 1's bootstrap the bound was 1.1447; under the version 2 three-arm bootstrap it is 1.1543). Tercile cut points were rounded to $91 and $255 with exact inequality signs. | The 11 results tables in the README are generated from `results/` by `code/d1_tables.py`; the data, prediction and summary tables are written by hand. Cut points are $91.14 and $254.61. | After results (v2) | Rounding only. |
| 13 | – | 6 tests. | 19 test cases (20 from version 2.3) (the strict-JSON check runs once per results file): valuation, three-arm bootstrap, households in two stacks, ratio flags, strict JSON, degenerate pre-trend test, complete event weeks. | v2 | – |

## Post hoc analyses (not in the plan)

| Analysis | Version | Why it was added |
|---|---|---|
| Within-third placebo, weeks −4..−1 against −8..−5 | 1 | The planned estimates were positive in every third while the overall estimate was near zero. |
| Same placebo on households with positive spend in weeks −8..−5, thirds re-formed on those weeks | 2 | The main sample requires a purchase anywhere in weeks −8..−1, which includes the placebo's outcome weeks. |
| Linear extrapolation of the pre-period trend; common percentage trends | 1 | The pre-period coefficients fall from +$3.48 at week −8 to $0 at week −1, the reference week, although the joint test passes. |
| Trend-adjusted estimate for non-promoted products | 2 | Needed to report the composition behind the trend-adjusted total. |
| θ by campaign type | 1 | The θ interval is narrow for a single campaign panel. |
| θ leaving out one stack at a time | 2 | Two Type A stacks hold 98% of the treated promoted-product spend. |
| Coupons from campaigns starting on the first targeting date, split valuation and campaign-total ratio | 2 | See rows 5–7 above. |
| Per-dollar ratio, by third and P2 under the plan's literal matching wording | 2.5 | A reviewer asked for the ratio under the wording the plan states; the discount condition is not in it. |
| Composition of the planned thirds ($68 vs $43 a week in the top third); sample needed for a ratio SE of one | 1 | Explaining the placebo and the per-dollar result. |

A first version of the percentage-trend check averaged each household's ratio to its own pre-window mean. It was
dropped before version 1 was released because households with near-zero pre-window spend dominate such an average.
The ratio-of-means version replaced it. This is recorded in `code/b5_posthoc_sensitivity.py`.

## Interpretation changes in version 2

- **θ in the randomized test.** θ_spend is stated as a ratio of mean spend without and with an e-mail. θ_conv is the
  share of e-mailed buyers who would have bought anyway only under monotonicity: no customer is deterred by the
  e-mail. Without it, θ_conv is an upper bound on that share. The sentence that carried θ over to discount dollars
  was removed: the source describes no discount in the e-mails.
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

## Version 2.1: text revision (2026-12-14)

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
  effect concentrated on a household's 16 coupons would be diluted in promoted-product spend. (Corrected in version
  2.3: the dollar difference is unchanged; only the ratio moves toward one.)
- **E-mail content.** "The e-mails carried no stated discount" became "the source describes no discount in the
  e-mails", which is what the source supports. "A US retailer" became "a retailer", because the source does not
  name the retailer's country. The hashed plan's wording is left as it was.

## Version 2.2: changes after two further reviews (2026-12-14)

Two external reviews of version 2.1 checked the text against the results files. Every point below was verified
against the code and data before it was changed. No planned estimate changed.

**Planned outputs that were missing or not shown.**
- Part B, estimand 4 by third: the top − bottom difference in the share of treated households starting another
  campaign, with its bootstrap interval, was not computed. `code/b2_estimate.py` now computes it on the same
  household cluster draws as the other estimates: +23 points during the campaign (CI 16 to 30), +38 in weeks 1–4
  after (CI 29 to 44) and +41 in weeks 5–8 after (CI 30 to 51). Shown in Section 6.
- Part B, R4: the winsorized total-spend estimates were computed in version 1 but only the R4 ratio was shown. The
  R4 row is now in the persistence table: −0.06 during (CI −1.73 to 1.64), pre-trend p = 0.48.
- Part A: the overall differences in conversion and visits, with HC2 intervals, are now in the main table. The
  θ_conv top − bottom difference for each e-mail is now in the by-arm table. The remaining results by third for each
  e-mail are in `results/a1_by_tercile.csv`, as the README now says.

**Implementation checks.**
- Same-day campaigns: the plan defines promoted products as the union over all campaigns starting on a stack's
  date. The code takes the campaigns starting on that date that the stack's households received. In the 12 usable
  stacks the two sets are identical (checked); the only shared start date is 12 July 2017 (campaigns 11 and 12).
- Spend thirds: the code breaks ties by row order, which puts treated households first. No pre-window spend value is
  tied across a cut point in any stack (checked), so the thirds do not depend on it.
- The linear-trend intervals hold the treated households' average distance from the pre period at its sample value.
  The README now says so.

**Data description corrected.**
- Type B and C campaigns in the sample cover 18 to 825 products each; 898 is the union of campaigns 11 and 12, which
  start on the same day.
- Three of the 27 campaigns started in 2016; the text no longer says all ran in 2017.
- The retailer match is 14% of the combined coupon discount (manufacturer plus match), not of the manufacturer
  discount alone.
- Redemption value: version 2 called it "face value". It is the manufacturer discount plus the retailer match on the
  matched lines, with imputation for unmatched redemptions, and is now called the estimated redemption value.
  Unmatched redemptions fall back to the overall mean when their campaign has no match, as the plan says.
- Hillstrom buyers spent $116 each on average over the two weeks; version 2.1 called this an amount per purchase.
- Added: the overlap of the `mens` and `womens` indicators, the `history_segment` variable, the definitions of a
  transaction line and a basket, coupon codes per campaign, the two separate records of coupons, the sample flow
  from 1,559 targeted households to 949, and the sources of the Section 3 figures.

**Claims narrowed.**
- "Effect" on total spend in the abstract became "estimated change", and the abstract now gives all three trend
  assumptions (+$0.05, +$4.31, −$1.04).
- The no-split placebo (−$2.49), which version 2 put in the abstract and version 2.1 dropped, is back.
- θ_spend is described as a ratio of totals; randomization identifies marginal means, not which purchases would
  have happened anyway.
- The spend-per-coupon-dollar ratio is described as computed but uninformative, not "not estimable"; profit per
  coupon dollar is not identified.
- "Rules out increases larger than about 5%" became "the interval excludes increases larger than about 5% of
  promoted-product spend".
- The trend-adjusted total is no longer described as "almost all" in non-promoted products: +$4.89 there is partly
  offset by −$0.58 on promoted products.
- The placebo "weakens the case for a causal reading" of R1; it no longer "shows that the comparison is biased".
- "Common percentage trends fit the pre-period worse" became "the joint test rejects common percentage trends".
- R2 selects treated households on campaigns received after the event and is described as descriptive.
- The pre-trend test is planned for total spend only; p-values for other outcomes, including trips, are marked post
  hoc.
- "One campaign supplies most of the precision" became "dominates the estimate": stack 11 holds 80% of the
  denominator of θ.
- Break-even: a promotion dollar breaks even at $4 of incremental spend at a 25% margin and pays off only above it.
- The model's predictions about heavy and light buyers are stated as predictions.

**Labels.** Post hoc labels were added to the first-campaign coupon split, the chi-square balance tests, the θ
without stack 11, and the pre-trend p-values other than total spend. Spelling is American throughout the README.
Figure 2 now describes the shaded weeks as analysis windows, and Figure 3B's axis covers both the placebo and R1.

**Not changed, with reasons.**
- Section order: Framework stays before Data because the framework, written before any data were opened, defines the
  estimands first.
- Literature review: kept at its length; it motivates the three measurement problems the results illustrate.
- The panel θ keeps the plan's symbol θ and is called "the panel θ" where it could be confused with θ_spend.

## Version 2.3: changes after the fourth review (2026-12-14)

Two reviewers checked version 2.2. Every point below was verified against the code and data before it was changed.
No estimate changed: re-running `code/a1_hillstrom.py` reproduces `results/a1_hillstrom.json` byte for byte.

**Checks made verifiable.** Version 2.2 reported two implementation checks that could not be verified from the
repository. `code/b6_implementation_checks.py` (new; no new main estimates) writes
`results/b6_implementation_checks.json`:
- the full campaign calendar of 27 campaigns;
- same-day campaigns: in all 12 usable stacks, the campaigns the code uses equal all campaigns starting that day;
- ties in the spend thirds: none across a cut point in the main analysis or in the placebo's active sample; in the
  placebo's main sample (weeks −8..−5, where 13% to 22% of each stack has zero spend, all below the lower cut), two
  household-stacks in stack 7 share a value across a cut. Reversing the tie order changes the within-third placebo by
  less than $0.000001.

**Implementation details not disclosed before.**
- Window length counts both the start and end dates of a campaign. The structural checks in `s01` computed length
  without the end date. Among the 12 usable stacks, only stack 6 (campaign 3, 3 treated households) changes: 9 weeks
  instead of 8.
- Redemption matching counts only lines with a manufacturer coupon discount (`coupon_disc > 0`). The plan says
  "lines of covered products"; without the condition, every same-day purchase of a covered product would count,
  whether or not a coupon was used.
- The share of treated households starting another campaign during the campaign window is reported with the planned
  shares for the two later windows; the plan names only the later windows.
- The pre-trend test is planned for the main specification. Its p-values for R1–R4 apply the same test to each
  specification.

**Outputs.**
- `results/a1_by_tercile.csv` had five empty columns (`*_ci`); the interval ends were already in the `_lo` and `_hi`
  columns. The empty columns were dropped. The README now points to `results/a1_hillstrom.json` for the top − bottom
  differences by e-mail, which are not in the CSV.
- `results/a0_data_description.json` adds the share of Hillstrom customers who bought neither men's nor women's
  merchandise (none; the exact count, 0, is saved from version 2.4) and the distinct product and demographic
  household ids (92,331 and 801).
- `results/tables.md` now gives the plan status in each heading. R2 is labeled descriptive in the tables and Figure
  3. Figure 2's footnote separates weeks 0–4 (inside every window), 5–8 (mixed) and 9–12 (after every window).
- The Hillstrom test in `code/tests/test_stacked.py` now skips unless the data file itself exists.
- With the new results file, the strict-JSON check runs once more: 20 test cases.

**Text corrected or narrowed.**
- Abstract: shorter; the summary table has six rows; the total-spend row is labeled "during the first campaign
  window", with the planned and post hoc assumptions separated; the placebo row reports sensitivity to the sample
  rule without attributing a cause. The MDE exception to "every planned analysis is reported" is stated.
- The estimated redemption value "approximates" customer savings (shared lines count twice, unmatched values are
  imputed); it is no longer called what customers saved. "Coupon outlay" became "estimated campaign redemptions".
- The ratio paragraph no longer compares campaigns that "lose money" with ones that "return 40 dollars"; the interval
  includes lower sales and $40 of extra sales per estimated coupon dollar.
- Placebo: "does not come from the sample rule ... partly does" became "the no-split placebo is sensitive to the
  sample rule, while the within-third placebo is positive under both; neither comparison identifies why".
- The trend-adjusted estimate extrapolates the pooled slope; +$4.89 is on products outside the initial pool, which
  later campaigns may cover; the bootstrap holds the mean distance in weeks fixed.
- Section 4 adds what is estimated (first targeting, including follow-on campaigns), how the panel thirds are formed,
  and the framework's timing. The sample flow names the excluded months.
- Section 3: receipts are defined as campaign-table records; transaction lines, baskets and product ids are defined;
  all redemptions fall within their campaign's dates and come from included households; the unverified
  frozen-vegetable example was removed; the Hillstrom challenge questions were removed.
- θ_spend: equal to the ratio of the e-mailed customers' counterfactual and actual totals, not of the two arms'
  observed totals (narrowed in version 2.4: a ratio of expected totals for a population of fixed size). ATT is
  defined. The panel θ is described as a ratio of counterfactual to actual spend under the Section 4 assumptions.
- The Type A caveat no longer says an effect would be "diluted": the dollar difference is unchanged, θ moves toward
  one, and substitution within the pool could offset gains. The caveat is stated once in full.
- Break-even: the firm bears the cost, later sales are discounted, and no other costs are assumed. The heavy-buyer
  prediction is stated as a hypothesis added to the threshold model.
- Discussion: the e-mail result is no longer a "baseline any promotion has to beat".
- Smaller fixes: post-minus-during is "weeks 1–4 after minus the campaign window"; dollar signs on R1 and the
  persistence difference; two decimals in Section 7; the percentage-trend placebo has its interval (−15.6% to −4.3%);
  R5 is the change in coupon discounts; the men's θ_spend gradient is −0.004 (CI −0.41 to 0.34), not "flat"; the
  P-table says "the source describes no offer value"; "panel θ" and "treated households" are used throughout the
  panel results; three measurement problems in Section 1; the 1e-8 check is on synthetic data.

**Not changed, with reasons.**
- θ_panel: one reviewer proposed renaming the panel θ. It keeps the plan's symbol, now written "panel θ" throughout
  the panel results.
- Figure 3A does not show R4; the robustness table reports it, and its during estimate (−0.06) is close to the main
  one (+0.05).
- `BULLETS_FOR_REVIEW.md` exists only in the review bundle, never in the repository; it is now also listed in
  `.gitignore`.
- Why 46% of redemptions do not match a purchase line: the data do not show it, so no reason is given.

## Version 2.4: changes after the fifth review (2026-12-14)

Two reviewers checked version 2.3. Every point below was checked against the code and data before it was changed. No
estimate changed. Only `code/a0_describe_data.py` (new fields; every existing field is identical) and
`code/b6_implementation_checks.py` were re-run, then the figures and tables.

**Formatting.** The version 2.3 rewrap merged two Markdown lists into paragraphs: Section 4's panel details and
Section 11's tests. Both are lists again. An empty line inside the reproduction code block was removed.

**New checks** (in `results/b6_implementation_checks.json` and `results/a0_data_description.json`):
- Window length: for every first-campaign date, the weeks the code used (`D_weeks` in `results/b1_stacks.csv`) are
  compared with whole weeks from the inclusive and the exclusive campaign length. The code uses the inclusive length
  everywhere. It adds a week in stack 6 (usable, 3 treated households) and in stacks 0 and 21 (not usable).
- Redemption matching: the code matches only lines with a manufacturer coupon discount (`coupon_disc > 0`), as the
  structural checks made before the plan did. The plan's wording omits the condition. Without it, 709 of the 972
  unmatched redemptions would match same-day lines of covered products that carry no coupon discount and no retailer
  match, and would be valued at $0 instead of imputed: 1,839 matched, a mean matched value of $0.75, and a total of
  $1,589 against $2,572. The ratio was not re-estimated under that rule.
- Shared lines: of the 1,173 matched lines, 1,126 match one redemption and 47 match exactly two (1,220 links).
- Hillstrom: the exact number of customers who bought neither men's nor women's merchandise (0); version 2.3 saved
  only a rounded share.
- Complete Journey: transactions run from 1 January to 31 December 2017, and 17 of the 68,509 products bought are
  missing from the product table. The README no longer says the 68,509 are among the 92,331.
- Campaign ids are sorted as integers.

**Plan status.**
- Every heading in `results/tables.md` states its plan status. The trend and concentration tables mark their first
  row as the planned estimate.
- The pre-trend p-values for R1–R4 are marked post hoc. Version 2.3 said only that they apply the planned test.
- The share of households starting another campaign during the window is marked post hoc in the tables and text.
  Version 2.3 reported it with the planned shares for the later windows.
- The shares redeeming any campaign coupon (10%) and a first-campaign coupon (9%) are both marked post hoc.

**Text corrected or narrowed.**
- θ_spend: for a target population of fixed size it is the ratio of expected totals; the e-mailed customers' own
  spend without the e-mail is not observed. Section 5 now says "mean spend without an e-mail was 52% of mean spend
  with one".
- Abstract: the placebo sentence no longer says the placebos "fail". The within-third placebo is positive under both
  sample rules, and the no-split placebo depends on the sample rule. The ratio row reads "sales difference per
  estimated coupon dollar". The plan sentence no longer says "every planned analysis is reported".
- Promoted products are defined per first-campaign date, not per household; a household in two stacks can face two
  lists.
- What is estimated: first targeting together with any later campaigns, relative to no targeting through the end of
  the stack's window, under the Section 4 assumptions. Sections 6 and 10 say the design cannot separate the first
  campaign's effect from later ones. Section 10 no longer says campaigns after August are "dropped".
- R1: the change from +$0.05 to +$4.83 comes from weighting control changes by the treated households in each third.
  The $68 against $43 level difference is descriptive.
- Ratio: the numerator and the denominator are both difference-in-differences.
- "Panel θ" replaces the bare θ in Sections 6 and 7. The Type A caveat states its condition: a nonzero effect.
- Figure 3: the x-axis says "treated household" and the R2 label gives the follow-up limit. The footnote points to R4
  in the robustness table and compares point estimates in panel B.
- This log: row 4 states the discount condition, row 13 notes 20 tests from version 2.3, and the version 2 Type A
  note is marked corrected.

**Smaller fixes.**
- Numbers and units: "+$3.48 at week −8 to $0 at week −1"; "−$1.30" in the P table; "both weekly ratios round to
  1.1"; the variance is "inversely proportional" to the number of households.
- Placebo: positive spend, not "activity", defines the placebo's second sample. The tie check covers the point
  estimate only. R1 and the placebo are compared as point estimates.
- Hillstrom: "the two e-mails point in different directions" was removed. Outcomes are measured after assignment, not
  after the e-mail. The author knew the arm means.
- Complete Journey: the matching rule names the household, date, covered product and positive discount. The coupon
  fields "record coupon discounts from any source". Weeks are 365/7.

**Not changed, with reasons.**
- "Two or more redemptions" (one reviewer): every shared line matches exactly two, as above.
- One reviewer's revised copy added scripts that re-check the saved results without the raw data, and four more
  tests. They were not adopted. The checks here run on the raw data, and `code/b6_implementation_checks.py` writes
  what they verify.
- The ratio under the plan's literal matching rule was not estimated. The counts above give the difference in
  redemption value.
- Figure 3A still does not plot R4; its footnote now points to the table.
- The abstract keeps its six-row table; one reviewer proposed a shorter rewrite.
- The Type A caveat is stated in full once, in Section 6. Sections 3.2 and 10 refer to it briefly.

## Version 2.5: changes after the sixth review (2026-12-14)

One reviewer checked version 2.4. Every point below was checked against the code and data. No planned estimate
changed: `code/b2_estimate.py` was re-run after a fix to its console output and reproduces
`results/b2_estimates.json`, `results/b2_event_study.csv` and `results/b2_by_tercile.csv` byte for byte (the author's
own check; version 2.6 re-ran the whole pipeline, below).

**The per-dollar ratio under the plan's literal matching wording (post hoc).** The reviewer judged the version 2.4
disclosure incomplete: it gave the total valuation without the discount condition, not the ratio on the estimation
sample. `code/b7_posthoc_literal_matching.py` (new) rebuilds the campaign coupon value without the `coupon_disc > 0`
condition, with the same de-duplication, shared-line rule and imputation. It maps the value onto the same
household-stack-weeks and re-estimates the weekly ratio, the ratio by third and P2 on the same bootstrap draws. The
current rule, rebuilt in the script, reproduces b1's coupon column (largest gap below 1e-9) and b2's planned ratio.
Results are in `results/b7_posthoc_literal_matching.json` and a new table in Section 7:
- In the treated households' first windows, 190 of the 222 redemptions match (86 of them at $0) instead of 104. The
  coupon value per treated household falls from $0.29 to $0.16, and the weekly coupon difference from $0.045 to
  $0.025.
- The weekly ratio is 2.0 (CI −78 to 81) instead of 1.1 (CI −42 to 44). By third it is 176, 1,137 and 135 instead of
  120, 552 and 75. P2 is −41 instead of −45. Both intervals remain unbounded.
- The conclusion does not change: the ratio is uninformative under either rule.

The plan reports 46% unmatched, consistent with the discount filter. Without the filter, 13% are unmatched. The plan
does not explicitly specify that filter. The abstract and Sections 7 and 10 report the literal-wording ratio. Section
3.2 describes matching, Section 6 presents the main ratio, and Section 8 compares P2 under both rules.

**Code.**
- `code/b1_build_panel.py`: `value_redemptions` takes `positive_discount_only`, which defaults to `True`, the rule
  used. b1 was not re-run.
- `code/b2_estimate.py`: the console summary no longer fails when a pre-trend p-value is not computable. A comment
  marks the during-window follow-on share as post hoc.
- A new test checks that a redemption whose covered line has no coupon discount is unmatched under the rule used and
  matched at $0 under the literal wording. With the new results file also checked as strict JSON, 22 tests pass.
- Figures: Figure 3B's axis says "treated household", and its placebo labels say "positive spend in weeks −8..−5".
  The R4 value in the footnote is read from the results file. Figure 2's footnote no longer says targeting "is not
  random".
- Tables: the ratio heading names both difference-in-differences, and the planned row states the discount condition.
  Rows on first-campaign coupons now say campaigns starting on the first targeting date. The placebo's second sample
  is "positive spend in weeks −8..−5 (thirds re-formed)". The concentration table's first row says "planned
  estimate". The new table is the twelfth.

**Text.**
- Abstract: the paragraph no longer repeats the table. The e-mail effect is "both e-mail arms pooled against no
  e-mail". The ratio row names both difference-in-differences and gives the literal-wording ratio. The plan sentence
  lists two departures: the MDE and the matching condition.
- Abstract, hash sentence: the plan was written and hashed before any comparison "by the author's own record".
- Section 3, both datasets: the source sentence on the e-mail test and the long description of the panel are split;
  the weekly mean is computed per household before averaging across households. The estimated redemption value is
  described as an approximation that includes imputed values, not a recorded amount.
- Section 5: "Assignment to either e-mail" raised spend, not "being sent an e-mail".
- Section 2: the firm's cost and choice of recipients are assumptions of the framework. Customers are inframarginal
  on the purchase decision, and the offer is a transfer to them only if it does not change how much or what they buy.
- Section 3, the e-mail test: "0 customers neither"; standard errors are compared relative to the estimates.
- Section 3, the panel: households "appear in" campaigns. The comparison is with households not targeted through the
  end of the window. The Type A pools are given as product-id counts, without the catalog-subset claim. Unmatched
  redemptions split into 709 with a covered line without a discount and 263 with none. The $30,903 is stated
  separately from the estimated value.
- Section 5: θ_conv is a ratio of conversion rates; monotonicity is needed only to read it as a share of buyers.
- Section 6: coupons are "of campaigns starting on the first targeting date". The 5% bound states its base and
  assumptions, and the denominator is campaign coupons. The panel "cannot test P1 to P3 causally by prior spend".
- Section 7: the slope and the main-sample placebo share coefficients.
- Section 9: the Ascarza distinction is left unresolved, not "no evidence".
- Section 10: the targeting rule is not documented.
- This log:
  - row 4 separates the de-duplication (no effect) from the discount condition (the effect above);
  - row 5 says both ratios round to 1.1;
  - the placebo's second sample is described by positive spend;
  - the version 2.3 θ_spend line notes the version 2.4 narrowing.

**Not changed, with reasons.**
- "Receipts" for household-campaign records is kept and defined in Section 3.2. "Assignment" would clash with random
  assignment in the e-mail test.
- The six-row abstract table is kept; the paragraph above it was shortened instead.
- The reviewer's ratio audit script was not run or adopted. `code/b7_posthoc_literal_matching.py` uses the project's
  interim records and derived panel to estimate the sensitivity.
- The valuation details stay in Section 3.2, next to the data they describe; the reviewer suggested moving them to
  Section 4.

## Version 2.6: changes after the seventh review (2026-12-14)

One reviewer checked version 2.5 and supplied an edit patch and a check script. The patch applied cleanly and was
adopted, then corrected where noted below. The check script was read before it was run. It reads the saved files and,
with `--synthetic`, runs b1, b2 and b7 on generated data in a temporary folder. It passed on version 2.5 before any
change and on version 2.6 after the full re-run.

**Re-run and output check.** The Python pipeline, from `code/s01_verify_structure.py` to `code/d1_tables.py`, was
re-run from the interim data; the interim files were not changed. Of the 33 files compared (results, figures, logs,
and the interim and derived parquet files), 31 are byte-identical, including every results JSON and CSV, the three
figures and the derived panel. The other two differ in labels only: `results/tables.md` (table headings and row
labels; every value cell is unchanged) and the console log of b2 (one label renamed). SHA-256 digests of every
results file and log before and after are in `logs/output_hashes_v2.6.txt`. [Corrected in version 2.7.] As before,
this is the author's own check: the review bundle cannot show it.

**Adopted.**
- Matching condition: the README and this log now separate the planned weekly formula, the positive-discount filter
  used in the main implementation, and the post hoc estimate without the filter. The version 2.5 sentence "The
  condition was therefore part of the rule the plan describes" is withdrawn: the plan's 46% unmatched share is
  consistent with the filter, but the plan does not state it. The version 2.5 list of where the README reports the
  literal-wording ratio is corrected.
- Weekly and cumulative estimates: the headings of the panel, robustness and by-third tables say
  difference-in-differences; the ratio table's heading covers its weekly and campaign-total rows; R5 names its
  denominator, recorded coupon discounts from all sources.
- Post hoc labels: the minimum detectable effect in Section 6 is a post hoc approximation; the literal-wording ratio
  in Section 10 is labeled post hoc; P2 in Section 8 is the weekly sales difference per estimated coupon dollar, not
  a "return".
- Abstract: the comparison group is households not targeted through the end of each window; the panel rows say DiD;
  the ratio row says which matching rule gives which estimate; the closing paragraph names two main departures from
  the plan.
- Section 2: the firm's net gain, and marginal customers as those the offer brings to the threshold.
- Section 3: the field table says "bought"; relative precision; baskets; campaign receipts; Type A pools; why a
  comparison window can run past a campaign's end; money fields; unmatched redemptions in three short paragraphs; the
  first-window figures are under the main rule.
- Sections 5 and 9: effects are of pooled assignment, not of being sent an e-mail; the Section 9 figures ($0.09 per
  $100 and 480 times) are under the main matching rule; the closing advice names the costs and outcomes a net return
  needs.
- Section 7: the bottom-third denominator is non-positive in 148 of 999 draws under both rules, with a link to the
  intervals by third.
- Code:
  - `code/b7_posthoc_literal_matching.py`: the docstring gives the review round and the interim and derived inputs;
    the script now checks each third and P2 against b2, not only the overall ratio.
  - `code/d1_tables.py`: reads the first-window count from the results instead of typing 222, and checks that both
    rules count the same records. [Corrected in version 2.7.]
  - `code/b2_estimate.py`: console label; when every draw of a ratio is undefined (0/0), `qci` returns NaN and
    `ratio_summary` adds `ci_status: "not computable"` instead of an interval that looks unbounded. No ratio in these
    data has that case, so no output changed. [Corrected in version 2.7.]
- Tests: the zero-discount test also checks u3, whose imputed value falls from 2.75 to 0 because the new $0 match
  enters its campaign's mean; the ratio test checks the all-0/0 case. There are still 22 tests. With the data present
  all pass; without the derived panel and the raw Hillstrom file, 3 are skipped, as in the reviewer's environment.
- Card bullets: B02 puts both trend alternatives under one post hoc label and names the rejected one; B04 gives the
  ratio under both matching rules; B05 says pooled and top minus bottom. [Corrected in version 2.7.]

**Changed from the patch.**
- The patch's abstract dropped the research question, who ran the e-mail test, and the plan sentence. The abstract
  keeps them, shortened, and takes the patch's corrections to the table. [Corrected in version 2.7.]
- First-person sentences ("We use", "We match") are impersonal, as in the rest of the README, and curly apostrophes
  are straightened.
- The closing advice in Section 9 is a statement, not an instruction, and adds offer depth: comparing depths needs
  depth randomized within the same population. [Corrected in version 2.7.]
- "Original estimates" in Section 7 and the table title is "main estimates".
- The patch's section "Editorial follow-up to version 2.5" is replaced by this section.

**Not adopted, with reasons.**
- The six-row abstract table keeps its row labels and plan-status words; each row carries the interval and label its
  claim rests on. [Corrected in version 2.7.] The paragraph above it was shortened in version 2.5.
- The variable table's column "Meaning (source description)" is kept. The definitions follow the source's description
  recorded in `data/README.md`. [Corrected in version 2.7.]
- No new count of missing product ids in a0. The anti-join drops missing ids first, and the transactions have none
  (checked for this version). [Corrected in version 2.7.]
- The redemption table's columns (household, coupon code, campaign, date; no amount) were checked for this version
  but are not added to the results files; no estimate depends on them beyond what `code/b1_build_panel.py` reads.
- Section 7 keeps the placebo first. It is the diagnostic that changes the reading of Section 6; the valuation checks
  follow.
- The reviewer's check script is not added to the repository. Its checks overlap with b7's assertions and the tests.

## Version 2.7: changes after the eighth review (2026-12-14)

One reviewer checked version 2.6 at commit 83ef5d2. The reviewer re-ran the saved-file and synthetic checks of the
previous round, ran the tests without the data (19 passed, 3 skipped), built a synthetic case in which every
bootstrap draw of a ratio is 0/0, and supplied an edit patch. The patch applied cleanly to 83ef5d2 and was adopted,
then corrected where noted below. Statements in the version 2.6 section that this review showed to be inaccurate are
marked there and corrected here; the rest of that section is left as written. No estimation code, sample definition,
seed or bootstrap setting changed.

**Adopted.**
- Four ratio quantities are kept apart throughout: the planned weekly formula (weekly sales DiD over weekly DiD in
  estimated campaign coupon value); the positive-discount filter of the main implementation, which the plan does not
  state (weekly ratio 1.1); the post hoc weekly estimate without the filter (2.0); and the post hoc ratio of campaign
  totals with the filter (−1.4). Section 3.2 returns to the main rule before the $1.22 mean; Section 6 reports the
  weekly and campaign-total main-rule ratios together before pointing to the filter sensitivity; Section 10 names the
  filter; row 7 of the table above limits the plan's role to the formula.
- Units and labels: the placebo and trend tables give dollars per household-week; the by-third ratio column is weekly
  and under the main rule; the top − bottom table separates dollars from percentage points; the literal-matching
  table labels its ratio rows weekly and its no-filter column post hoc; the campaign-total row of the ratio table
  names the main filter; the first-window totals in Section 6 are a post hoc description under the main rule; the
  Section 6 heading is "Sales difference per estimated coupon dollar".
- Section 3: the variable column is "Definition used here", since the source note does not define every variable; the
  comparison-window sentence separates the pooled product list from the window length; the 709 unmatched redemptions
  have no manufacturer coupon discount on their covered lines (a loyalty-card discount may still apply); a link to
  the b7 results.
- Section 9: randomizing depth within each segment is one design for comparing offer depths, not a requirement.
- Abstract: spending changes are compared with spending changes; the table gives selected intervals.
- Code comments: b1 and b7 distinguish the pre-plan check (`coupon_disc != 0`) from the main filter (`coupon_disc >
  0`); b7 lists all five interim tables that b1's `load()` reads.
- Tests: a new test compares the saved main-rule ratios of b2 and b7 (overall, by third and P2): point estimates,
  interval ends, unbounded flags, status and shares of non-finite draws. The all-0/0 test also checks serialization
  (null ends, both unbounded flags false).
- File index: b2 writes post hoc checks as well as planned estimates.

**Changed from the patch.**
- Abstract: the patch's version is kept, with the research question as one sentence, the retailer named as the source
  of the test, the comparison group defined by the end of each comparison window, an interval for the within-third
  placebo, a short summary of the findings, and the plan sentence specific about timing ("before comparing
  targeted and untargeted customers"). It says the revision log records each deviation, not "every".
- Product ids: the patch wrote "distinct nonmissing product ids" and "the lookup reports 17 entries". The
  transactions were checked for this version: no product id is missing, so the 17 products outside the product table
  are real ids, and the README says so.
- Redemption fields: the patch wrote "according to the author". The converted redemption table was checked for this
  version and has four fields (household, coupon code, campaign, date) and no amount; the README states this.
- Pre-plan check: the patch's "None were negative" now says that no transaction line has a negative manufacturer
  coupon discount, so the pre-plan check's nonzero condition and the main rule's positive condition keep the same
  lines.
- These three facts are asserted by a new test that runs when the interim files are present. The patch had put the
  product-id check inside the event-week test, which is skipped without the derived panel; the facts now have their
  own test. There are 24 tests, of which 4 need data files (raw Hillstrom file, interim tables or derived panel).
- Table notes in `results/tables.md` are reworded ("coupon values use the main matching filter, which the plan does
  not state").
- The patch's sentence "The planned comparisons use the main filter for coupon values", inserted in the Section 6
  paragraph on the placebo, is dropped; the by-third table heading says "(main rule)".
- "The tests cover the following items." is reverted to "The tests check:", which fits the list that follows.
- The patch rewrote the version 2.6 section in place. This log keeps that section as written, marks the inaccurate
  statements and corrects them below, so the record shows what each version claimed.
- The patch's section "Editorial follow-up to version 2.6" is replaced by this section.

**Corrections to the version 2.6 record.**
- Output check: `logs/output_hashes_v2.6.txt` covers 15 results files, three figures, six console logs and nine
  parquet files, not every log; `logs/s00_convert.log` and `logs/plan_hash.txt` were not compared. Readers with both
  commits can check the 24 tracked files; the parquet files are not in the repository. The version 2.6 commit message
  ("every results file, figure and parquet file unchanged") is too broad, since `results/tables.md` changed in its
  labels. The commit history is not rewritten.
- d1 checks that both matching rules report the same number of first-window records, not that they are the same
  records.
- A ratio interval whose every draw is 0/0: `qci` and `ratio_summary` flag it, but the flag does not travel further.
  b2's P2 entry has no `ci_status`, d1 prints a null end as unbounded, and b7's comparison with b2 fails on a null
  point estimate. No saved result is affected: in the bottom third and for P2, 851 of 999 draws are finite and the
  others include infinite draws at both ends, so those intervals are correctly reported as unbounded, not undefined.
  An optional patch, kept outside the repository for review, carries the status through all three and adds a
  regression test; applied to a copy of this version and re-run, it leaves every results file, `results/tables.md`
  and the README byte-identical. It is not applied here because it changes running code rather than text.
- Card bullet B02 referred to the rejected trend model only as "the latter"; B04 put one post hoc label after both
  ratios.
- The patch of the seventh review did not drop the plan sentence: it kept a pointer to Section 4 and the revision log
  and mentioned the minimum detectable effect, dropping only the specific timing claim.
- The placebo row of the abstract table had no interval; it now has one.
- The variable definitions are not all in the source note, so the column was renamed.
- a0's count of products outside the product table does not drop missing ids first. The count is unaffected because
  no product id is missing (now tested).
- Section 9 had stated that comparing offer depths requires randomizing depth.

**Not adopted, with reasons.**
- The reviewer's two-paragraph summary without a table is not used in the README: the table keeps estimates,
  intervals and plan status side by side, and the new summary sentence gives the short reading. The reviewer offered
  that version for a spoken summary.
- The optional fix for all-undefined intervals is not applied in this version (see above).

**Re-run and output verification.** The Python pipeline, from `code/s01_verify_structure.py` to `code/d1_tables.py`,
was re-run from the interim data, which were not changed. `logs/output_hashes_v2.7.txt` compares 42 items with
version 2.6: every file under `results/`, `figures/` and `logs/` at 83ef5d2 (15, 3 and 9), the console output of the
six scripts whose logs are tracked, and the nine parquet files. 41 are byte-identical. `results/tables.md` differs in
headings and row labels only; its 217 value cells are unchanged. All 24 tests pass with the data present. The
previous reviewer's check script passes in saved-file and synthetic mode. The framework and plan still match
`logs/plan_hash.txt`. Equal digests show equal bytes at two points; they are not a timestamp and do not show which
code produced a file.

**Remaining limitations.** Unchanged from Section 10 of the README. The design-stage minimum detectable effect is
still missing; the timing of the plan rests on the author's own record; the all-undefined interval case is handled
only by the optional patch.

### Release review of b0a5530 (ninth review, 2026-12-14)

The comparison in `logs/output_hashes_v2.7.txt` ends at b0a5530. Subsequent label edits clarify that matching
applies to estimated campaign coupon values. Recorded coupon discounts from all sources do not use this filter.
The interim test also checks table sizes and compares the two discount masks directly. The cross-file test now
accepts a matched pair of explicitly noncomputable intervals only with two null endpoints, no unbounded flags
and no finite draws. This test change does not apply the optional runtime patch or change the estimates.

Further changes in this review: Section 6 defines the numerator and denominator for the weekly ratio only; Section 10
calls 2.0 the post hoc weekly ratio without the filter; Section 3.2 says the $30,903 of recorded coupon discounts
involves no matching; the README's list of tests names what the interim test checks; row 7 of the table above says
the main implementation, not the planned formula, adds the filter. The 217 cells counted as unchanged in version 2.7
are the result-column cells of the 12 tables, which include blanks, "n/a" and "next table"; they are not 217
numbers. The optional patch stays unapplied: the reviewer found that, applied alone, it still fails the cross-file
test on an all-undefined case, and that its status text names 0/0 as the cause even when two infinite ratios of the
same sign are subtracted.
