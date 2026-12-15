# Promotions as Customer Investments: Incremental and Inframarginal Spend in a Randomized E-mail Test and a Grocery Coupon Panel

## Abstract

Do promotions raise spending, and how much of the promoted spending would have occurred anyway? This project
reanalyzes two public datasets. In the first, a retailer randomly assigned 64,000 customers to receive an e-mail
featuring men's merchandise, one featuring women's merchandise or no e-mail. The second, an observational panel,
covers 2,469 grocery households. Stacked difference-in-differences (DiD) compares spending changes around a
household's first direct-mail coupon campaign with changes over the same weeks for households still untargeted at the
end of the comparison window. In the e-mail test, much of the e-mailed customers' two-week spending would have
occurred without the e-mails. Neither design identifies the share of discount or coupon dollars paid on purchases
that would have occurred anyway: the e-mail source describes no discount, and the panel's spend ratio equals that
share only under assumptions the data cannot check.

| Comparison | Estimates and selected 95% intervals |
|---|---|
| E-mail assignment, both arms pooled | Two-week spending gain per customer $0.60 (0.38 to 0.82). Control mean spend was 52% of the pooled e-mail mean (39% to 67%). |
| Mean spending ratio (no e-mail / e-mail) by prior-year spend | Top minus bottom third 0.12 (−0.24 to 0.44). |
| First campaign window | Planned weekly total-spend DiD +$0.05 (−1.75 to 2.01) under common dollar trends. Post hoc estimates were +$4.31 under a linear extrapolation of the pre-trend and −$1.04 under common percentage trends. A pre-period test rejected the latter assumption. |
| Promoted products | Estimated counterfactual-to-observed spend ratio 1.01 (0.95 to 1.07), dominated by one broad campaign. |
| Weekly placebos before targeting (post hoc) | Within prior-spend thirds, +$7.38 (4.31 to 10.30) and positive under both sample rules. Without grouping, −$2.49 and sensitive to sample choice. |
| Weekly sales DiD per estimated coupon dollar | The plan specified the formula but omitted the positive-discount filter for matching campaign redemptions. The ratio is 1.1 (−42 to 44) with the main filter and 2.0 (−78 to 81, post hoc) without it. Both are imprecise. Profit is not identified because margins and the retailer's coupon cost are unobserved. |

E-mail assignment raised spending in the randomized test. In the grocery panel, the sales difference per estimated
coupon dollar is imprecise because estimated campaign coupon values are small relative to the uncertainty in the
spending difference. Within prior-spend thirds, a post hoc placebo before targeting shows a positive gap whose point
estimate exceeds the estimate for the campaign window, weakening a causal reading of those comparisons.

The author reports writing and hashing the plan before comparing targeted and untargeted customers (Section 4). The
design-stage calculation of the minimum detectable effect is missing. Section 6 provides a post hoc approximation.
Analyses added later are labeled post hoc, and the [revision log](docs/02_deviations.md) records each deviation from
the plan and each revision.

<a id="question"></a>
## 1. Motivation and related work

Firms use promotions, credits and targeted offers to encourage adoption and increase spending. To assess the return,
firms need margins, costs and answers to two questions that redemption records alone cannot resolve. How much of the
redeemed value went toward purchases customers would have made anyway? Were the purchases the offer caused borrowed
from later weeks, or were they additional?

The field evidence on both is mixed. In catalog experiments, Anderson and Simester (2004) found that deeper
discounts raised later purchases by new customers but lowered them for established ones. Pauwels, Hanssens and
Siddarth (2002) found that price promotions rarely leave permanent effects on category incidence, brand choice or
purchase quantity. Sahni, Zou and Chintagunta (2017) found that targeted discount offers raise spending beyond the
offers redeemed, an effect closer to advertising than to a price cut.

Three measurement problems run through this literature. First, effects are small relative to the variation in
individual spend, so even large randomized samples estimate them imprecisely (Lewis and Rao, 2015). Second, without
randomization, targeted customers differ from the rest, so observational estimates can be far from experimental ones
(Gordon, Zettelmeyer, Bhargava and Chapsky, 2019). Third, the customers with the highest baseline value are not
necessarily the ones an intervention moves most (Ascarza, 2018; Hitsch, Misra and Zhang, 2024). This project pairs a
randomized benchmark with an observational panel to show what each design can and cannot say about incremental and
inframarginal spend.

The panel design draws on the staggered-adoption literature. With staggered timing, two-way fixed-effects
regressions compare later-treated with earlier-treated units and can be biased when effects differ across units or
over time (Goodman-Bacon, 2021; Callaway and Sant'Anna, 2021; Sun and Abraham, 2021; Roth, Sant'Anna, Bilinski and
Poe, 2023, review the literature). Stacked designs avoid those comparisons by building one clean comparison per
adoption date (Cengiz, Dube, Lindner and Zipperer, 2019), and Wing, Freedman and Hollingsworth (2024) give the
weights under which a stacked regression estimates a well-defined average effect.

<a id="framework"></a>
## 2. Framework and estimands

The framework assumes that the firm chooses whom to target and how deep an offer to make, and that it bears the full
cost of every redeemed offer. For each targeted customer, the firm's net gain equals the margin on incremental
spending during the promotion plus the discounted margin on subsequent incremental spending, less the cost of
redeemed offers. A customer buys when baseline utility plus the value of the offer clears a threshold. Customers who
would clear it without the offer are inframarginal on the purchase decision: for them the offer is a transfer, unless
it also changes how much or what they buy. Marginal customers buy only because the offer raises their utility to the
purchase threshold or above. The framework adds a hypothesis that the threshold rule alone does not imply: heavy
buyers redeem often but are more likely to be inframarginal, while light buyers redeem rarely but more of what they
buy with the offer is new. Extra spend can persist through habit or learning, or it can be borrowed from later weeks
through stockpiling.

At a 25% gross margin, a promotion breaks even at $4 in incremental sales (1/m) per dollar of cost borne by the firm.
A positive return requires incremental sales above that threshold. This example counts later sales at their
discounted value and assumes no other costs. The figures are illustrative and do not come from these data.

The two designs identify different quantities.

- **Randomized test.** Random assignment identifies the mean of each potential outcome, not their joint distribution.
  θ_spend = E[Y(0)] / E[Y(1)] is mean spend without the e-mail relative to mean spend with it. For a target
  population of fixed size, it is also the ratio of expected total spend without and with the e-mail. Because the
  arms differ in size, the ratio of their observed totals differs from the ratio of their means. What e-mailed
  customers would have spent without the e-mail is unobserved. θ_spend does not reveal which purchases would have
  occurred anyway or who would have made them. θ_conv = P(B(0)=1) / P(B(1)=1) equals the share of e-mailed buyers who
  would have bought anyway only under monotonicity, that is, if the e-mail deters no one from buying. Without
  monotonicity it is an upper bound on that share.
- **Panel.** The panel θ = 1 − ATT(promoted-product spend) / (treated mean of that spend), where ATT is the average
  effect on the treated households. Under the identifying assumptions in Section 4, it is the ratio of counterfactual
  to actual promoted-product spend among them, and it exceeds one when the estimated effect is negative. The
  framework reads it as the share of coupon dollars paid on purchases that would have happened anyway. That reading
  needs assumptions the data cannot check, such as equal redemption rates and coupon values per dollar of marginal
  and inframarginal spend, so it is not used here.

The predictions were written before any data were opened ([`docs/00_framework.md`](docs/00_framework.md)):
- **P1**: θ rises with prior spend (θ_spend and θ_conv in the randomized test, the panel θ in the panel).
- **P2**: incremental spend per promotion dollar falls with prior spend.
- **P3**: the effect after the promotion is smaller than the effect during it; non-negative for light buyers, zero
  or negative for heavy buyers.
- **P4**: spillovers to non-promoted products are small relative to the effect on promoted products.

<a id="data"></a>
## 3. Data

### 3.1 The randomized e-mail test (Hillstrom, 2008)

Kevin Hillstrom released the data in 2008 for an open analytics challenge. He does not name the retailer that ran the
test. According to his description, the file holds 64,000 customers who had last purchased within twelve months. They
were randomly assigned, in roughly equal thirds, to an e-mail campaign featuring men's merchandise, an e-mail
campaign featuring women's merchandise, or no e-mail. Visits, purchases and spend were then tracked for two weeks.
Each row is one customer, and the file has no dates. The author of this reanalysis knew the approximate arm averages
before the plan was written.

The source describes each e-mail only by the merchandise it featured and mentions no discount or offer.
Randomization identifies the effect of assignment to the entire e-mail campaign, whatever the message
contained. It cannot isolate a discount effect.

| Variable | Definition used here | In the sample |
|---|---|---|
| `segment` | Assigned arm | Men's e-mail 21,307; women's e-mail 21,387; no e-mail 21,306 |
| `recency` | Months since last purchase | 1 to 12, median 6 |
| `history` | Dollars spent in the past year | Mean $242, median $158 |
| `history_segment` | Seven bands of `history`, from $0–100 to $1,000+ | 36% in the lowest band |
| `mens`, `womens` | Bought men's or women's merchandise in the past year (not exclusive) | 55% bought men's merchandise and 55% bought women's merchandise. 10% bought both and 0 customers bought neither. |
| `newbie` | New customer in the past twelve months | 50% |
| `zip_code` | Urban, suburban or rural zip code | 40%, 45% and 15% |
| `channel` | Channels purchased from in the past year | Web 44%, phone 44%, multichannel 12% |
| `visit`, `conversion`, `spend` | Website visit (0/1), purchase (0/1) and dollars spent in the two weeks after assignment | 14.7% visited; 0.90% (578 customers) bought, spending $116 each on average |

Mean spend includes all customers, including those with zero spend. "Any e-mail" pools the two e-mail arms. For
this pooled comparison, the standard error as a fraction of the absolute estimated difference is larger for
spending than for visits.

### 3.2 The Complete Journey (84.51°)

The Complete Journey covers in-store purchases from 1 January to 31 December 2017 by 2,469 households that shop
frequently at one grocery retailer. The records contain 1,469,307 transaction lines in 155,848 baskets across 457
stores. Each line records one product in one basket, and each basket (one checkout) is counted as one shopping trip.
Products are individual items, not categories: the product table lists 92,331 distinct product ids. Every 2017
transaction line has a product id. Of the 68,509 distinct ids in those transactions, 17 are absent from the product
table. Dividing each household's annual spend by 365/7 weeks (about 52.1) gives a mean across households of $35.7 a
week (median $23.2). The data originate from 84.51° and are distributed through the R package `completejourney`. They
include the retailer's direct-mail campaigns: which households each campaign included, which products each campaign's
coupons cover, and which coupons each household redeemed. Demographics are available for only 801 households and are
not used.

**Campaigns.** The campaign records cover 27 campaigns of three types, with 6,589 household-campaign receipts. Three
campaigns started in November and December 2016, and five run into 2018 (the full calendar is in
[`results/b6_implementation_checks.json`](results/b6_implementation_checks.json)). In all, 1,559 households appear in
at least one campaign (4.2 campaigns on average among them, up to 15), and 910 in none. A campaign receipt here is a
campaign-table record of a household's inclusion in a campaign; it is not a checkout receipt and does not confirm
delivery or readership. A separate table records which coupons each household redeemed. The last column below
summarizes the author's reading of the package documentation; the analysis applies the same rule to Type B and Type C
campaigns:

| Campaign type | Campaigns | Length (days, inclusive) | Coupon codes per campaign | Household receipts | Redemptions | Coupons per participant (author's reading of the documentation) |
|---|---|---|---|---|---|---|
| Type A | 4 | 47 to 56 | 181 to 209 | 3,647 | 1,718 | 16 from the campaign's pool, selected on the household's prior purchases; which 16 is not recorded |
| Type B | 17 | 33 to 62 | 8 to 33 | 2,368 | 323 | All of the campaign's coupons |
| Type C | 6 | 33 to 162 | 1 to 34 | 574 | 61 | All of the campaign's coupons |

**Promoted products.** The coupon table has 116,204 rows (111,332 after removing exact duplicates), and a single
coupon code can cover many products. The panel design (Section 4) compares the households first targeted on one date
with households not targeted through the end of that comparison's window. For each such date, the promoted products
are the products covered by the coupons of all campaigns starting that day. The same list defines promoted-product
spend for the treated households and their controls in every week of that comparison, and buying these products does
not require redeeming a coupon. A household in two comparisons, treated in one and a control in an earlier one, can
face a different list in each. The data do not identify each household's 16 Type A coupons, so the list for a Type A
campaign is its entire pool; the two Type A pools in the estimation sample cover 17,178 and 35,616 product ids.
Individual Type B and C campaigns in the sample cover 18 to 825 products. On 12 July 2017 two campaigns (11 and 12)
start together, and their union covers 898 products. The pooled list can include products outside a household's own
offer. The window spans the longest campaign starting that day, rounded up to whole weeks. Purchases after the
household's own campaign ends can therefore count.

**Money fields.** Four recorded amounts are used:

- `sales_value`: the dollars the retailer receives from the sale ($4.60 million over the year);
- `retail_disc`: the loyalty-card discount ($791,651);
- `coupon_disc`: the manufacturer coupon discount ($26,360, or 0.6% of sales);
- `coupon_match_disc`: the retailer's match of a manufacturer coupon ($4,543).

The two coupon fields record coupon discounts from any source, campaign or not. The data do not show whether the
retailer is reimbursed for manufacturer coupons, so the retailer's net cost of a coupon is unknown.

**Valuing campaign redemptions.** The 2,102 redemption records cover 410 households. The redemption table records the
household, coupon code, campaign and date, but no dollar amount, so values are estimated from purchases. All
redemptions fall within their campaign's dates and come from households the campaign included. Under the main rule,
1,130 (54%) match on average 1.08 transaction lines each. A match requires the same household and date, a product the
coupon covers, and a positive manufacturer coupon discount on the line. Of 972 unmatched redemptions, 709 have a
covered purchase that day with no manufacturer coupon discount. The other 263 have no covered line that day. The
underlying reasons are unknown.

The structural checks before the plan matched only lines with a nonzero manufacturer coupon discount. No transaction
line has a negative manufacturer coupon discount, so the main rule's positive-discount filter keeps the same lines.
The written plan does not state this filter. Its reported 46% unmatched share equals the share with the filter,
against 13% without it. In the post hoc check without this filter, the 709 redemptions match at $0 and enter the
revised campaign means used for imputation (Section 7).

Under the main rule, each matched redemption is valued at the sum of manufacturer coupon discounts and retailer
matches on the linked lines. The mean estimated value per matched redemption is $1.22. Counting each linked purchase
line once, retailer matches account for 14% of the combined discount. Each unmatched redemption gets its campaign's
mean matched value, or the overall mean if its campaign has no match. The estimated redemption value includes these
imputations. Each of the 47 lines linked to two redemptions counts for both. Across all redemptions, estimated
campaign coupon value totals $2,572. This proxy for customer savings is neither a recorded amount nor a measure of
the retailer's cost. Purchase lines record $30,903 in coupon discounts from all sources. This total requires no
matching, so the positive-discount filter does not apply.

The 949 treated households in Section 4 redeemed 222 campaign coupons during their first campaign windows, including
coupons from other campaigns. Under the main rule, 53% of these records are unmatched and 55% of estimated value is
imputed.

**Targeting.** The data do not say how households were chosen for each campaign. The panel is therefore
observational, not an experiment.

Download instructions, checksums and terms are in [`data/README.md`](data/README.md); neither dataset is
redistributed here. The figures in this section come from
[`results/a0_data_description.json`](results/a0_data_description.json) (written by
[`code/a0_describe_data.py`](code/a0_describe_data.py), added after the plan),
[`results/s01_structure.json`](results/s01_structure.json),
[`results/b1_panel_info.json`](results/b1_panel_info.json), [`results/b1_stacks.csv`](results/b1_stacks.csv) and
[`results/b6_implementation_checks.json`](results/b6_implementation_checks.json). Figures under the alternative
matching rule are in [`results/b7_posthoc_literal_matching.json`](results/b7_posthoc_literal_matching.json).

<a id="design"></a>
## 4. Design

**Plan and timing.** The framework ([`docs/00_framework.md`](docs/00_framework.md)) was written before any data were
opened. The plan ([`docs/01_analysis_plan.md`](docs/01_analysis_plan.md)) was written after the structural checks in
[`code/s01_verify_structure.py`](code/s01_verify_structure.py). Those checks covered variable meanings, coverage,
coupon linkage, and pooled spend and coupon totals that do not split households by treatment. According to the
author, the plan was written before any comparison between promoted and non-promoted customers. Its SHA-256 and that
of the framework were recorded in [`logs/plan_hash.txt`](logs/plan_hash.txt) before the first estimation run; the
record is the author's own, not an independent timestamp.

**Randomized test.** "Any e-mail" pools the two e-mail arms for comparison with the no-e-mail arm. Differences in
means use HC2 standard errors and normal intervals. The θ ratios and every quantity by third of prior-year spend use
percentile intervals from 2,000 bootstrap draws, each of which resamples every randomization arm at its own size.
Thirds of prior-year spend are cut at $91.14 and $254.61 over the pooled sample. The balance checks give:
- joint multinomial-logit likelihood-ratio test (planned): p = 0.89;
- smallest p for a single indicator (planned per-covariate tests): 0.22;
- chi-square tests for zip type and channel (post hoc): p = 0.58 and p = 0.46.

These results are consistent with random assignment but do not prove it. The Lin (2013) adjustment, with centered
covariates fully interacted with treatment, changes the spend differences by less than $0.003.

**Panel: the idea.** The design tracks spending changes from the weeks before a household's first campaign to the
campaign and follow-up windows. It compares these changes with those over the same weeks for households that remain
untargeted throughout the comparison window. The largest comparison illustrates the design. Campaign 8, a Type A
campaign, began on 8 May 2017 and was the first campaign for 504 households in the sample. Their change in weekly
spend from the eight weeks before to the campaign weeks is compared with the change over the same weeks for 801
households that had not yet been targeted, or never were. Each such comparison is a stack; the estimate averages the
stacks, weighting each by its number of treated households.

**Panel: details.**

- **Event.** A household's event is the start of its first campaign.
- **Stacks and controls.** Each stack holds the households first targeted on one date. Its controls are
  never-targeted households and households whose first campaign starts after the stack's window ends. In total, 139
  households are treated in one stack and serve as controls in an earlier one.
- **Windows** (7-day bins). Eight weeks before the campaign; the campaign window, which is the length of the longest
  campaign starting that day, counting its start and end dates, rounded up to whole weeks (5 to 9 weeks); then two
  4-week windows after it.
- **Sample.** Stacks whose window does not fall within 2017 are dropped, which leaves 12 stacks with first campaigns
  from March to August 2017. Of the 1,559 targeted households, 140 had their first campaign in 2016, 461 had it in
  February 2017 or from September 2017 on, and 958 had it in one of the 12 stacks. Treated and control households
  must have purchased in the pre window; 9 treated households did not, leaving 949. Each stack has 714 to 933
  controls (1,157 distinct control households).
- **Estimator.** ATT = Σ_s N_s^T (mean Δ_treated − mean Δ_control) / Σ_s N_s^T, where N_s^T is the number of treated
  households in stack s and Δ is a household's mean weekly outcome in the target window minus its mean in the pre
  window. Event-study coefficients use week −1 as the reference. On these collapsed household-stack data, the
  estimator equals the Wing, Freedman and Hollingsworth (2024) weighted regression with household-by-stack and
  stack-by-period fixed effects (checked to 1e-8 on synthetic data in the tests). A regression on raw household-weeks
  would instead weight campaigns of different lengths differently. Cells without treated or control households are
  dropped and the weights renormalized.
- **Thirds of pre-window spend** (R1 and the results by third). Within each stack, treated and control households
  together are ranked by mean weekly spend over the eight pre weeks and cut into thirds. R1 compares treated and
  control households in the same stack and third, weighting by treated households. These thirds differ from the
  e-mail test's thirds of prior-year spend.
- **What is estimated.** Under the assumptions below, the effect of being first targeted on a given date, together
  with any campaigns that follow, relative to not being targeted through the end of the stack's window. The design
  cannot separate the first mailer from later ones, or the mailer from its coupons.
- **Inference.** A household cluster bootstrap with 999 draws, in which all of a household's stack copies are drawn
  together. The intervals take the imputed coupon values, the spend thirds and the winsorizing cap as given.
- **Assumptions for a causal reading.** No anticipation, parallel trends in untreated spend, and no spillover between
  targeted and control households.
- **Planned validity check.** A joint Wald test of the seven pre-period event-study coefficients for total spend; if
  p < 0.05, the estimates get no causal reading. The same test applied to other outcomes is post hoc. Not rejecting
  does not establish parallel trends.

<a id="randomized"></a>
## 5. Results: randomized e-mail test

<!-- table:randomized_main -->

|  | Any e-mail | Men's e-mail | Women's e-mail |
|---|---|---|---|
| Mean spend, e-mail / no e-mail ($, 2 weeks) | 1.25 / 0.65 | 1.42 / 0.65 | 1.08 / 0.65 |
| Difference in mean spend ($), HC2 interval | 0.60 [0.38, 0.82] | 0.77 [0.49, 1.05] | 0.42 [0.17, 0.68] |
| Conversion, e-mail / no e-mail | 1.07% / 0.57% | 1.25% / 0.57% | 0.88% / 0.57% |
| Difference in conversion (pp), HC2 interval | 0.50 [0.35, 0.64] | 0.68 [0.50, 0.86] | 0.31 [0.15, 0.47] |
| Visit, e-mail / no e-mail | 16.7% / 10.6% | 18.3% / 10.6% | 15.1% / 10.6% |
| Difference in visits (pp), HC2 interval | 6.1 [5.5, 6.6] | 7.7 [7.0, 8.3] | 4.5 [3.9, 5.2] |
| θ_spend: mean spend, no e-mail / e-mail | 0.52 [0.39, 0.67] | 0.46 [0.34, 0.61] | 0.61 [0.45, 0.82] |
| θ_conv: conversion, no e-mail / e-mail | 0.54 [0.43, 0.65] | 0.46 [0.37, 0.56] | 0.65 [0.52, 0.82] |

<!-- /table:randomized_main -->

In the pooled comparison, e-mail assignment raised mean two-week spend from $0.65 to $1.25 per customer, a $0.60
gain. Relative to no e-mail, the gains were $0.77 for the men's campaign and $0.42 for the women's. Pooled assignment
also raised conversion by 0.50 percentage points and visits by 6.1 points. Mean spend without an e-mail was 52% of
mean spend with one. The conversion rate without an e-mail was 54% of the rate with one. Only if the e-mail deters no
one from buying does this ratio equal the share of e-mailed buyers who would have bought anyway. Otherwise, the ratio
is an upper bound on that share. Neither number is a share of discount dollars.

<a id="randomized-heterogeneity"></a>
![Randomized test by prior spend](figures/fig1_randomized_by_prior_spend.png)

<!-- table:randomized_by_third -->

| Prior-year spend | Difference in mean spend ($) | θ_spend | θ_conv | Difference in conversion (pp) | Difference in visits (pp) |
|---|---|---|---|---|---|
| Bottom third (≤ $91.14) | 0.60 [0.24, 0.97] | 0.46 [0.24, 0.75] | 0.49 [0.31, 0.70] | 0.44 [0.23, 0.66] | 5.9 [5.0, 6.7] |
| Middle third | 0.49 [0.16, 0.80] | 0.51 [0.30, 0.80] | 0.53 [0.34, 0.75] | 0.41 [0.19, 0.63] | 5.5 [4.6, 6.5] |
| Top third (> $254.61) | 0.70 [0.27, 1.15] | 0.57 [0.37, 0.82] | 0.57 [0.41, 0.74] | 0.64 [0.36, 0.93] | 6.9 [5.8, 7.9] |
| Top − bottom | 0.10 [−0.48, 0.69] | 0.12 [−0.24, 0.44] | 0.07 [−0.18, 0.31] | 0.20 [−0.15, 0.56] | 1.0 [−0.3, 2.4] |

<!-- /table:randomized_by_third -->

The point estimates of θ_spend rise from 0.46 in the bottom third of prior-year spend to 0.57 in the top third, the
direction P1 predicts, but the top − bottom difference of 0.12 (CI −0.24 to 0.44) is not distinguishable from zero.
The table below gives the estimates for each e-mail; no test compares the two:

<!-- table:randomized_by_arm -->

|  | θ_spend by third (bottom / middle / top) | θ_spend, top − bottom | θ_conv, top − bottom | Spend difference by third ($) | Spend difference, top − bottom ($) | Visit difference, top − bottom (pp) |
|---|---|---|---|---|---|---|
| Men's e-mail | 0.48 / 0.42 / 0.47 | −0.004 [−0.41, 0.34] | 0.01 [−0.24, 0.25] | 0.56 / 0.71 / 1.05 | 0.49 [−0.25, 1.24] | 2.0 [0.4, 3.7] |
| Women's e-mail | 0.44 / 0.66 / 0.73 | 0.29 [−0.15, 0.74] | 0.19 [−0.16, 0.52] | 0.65 / 0.27 / 0.36 | −0.29 [−0.99, 0.40] | 0.1 [−1.5, 1.8] |

<!-- /table:randomized_by_arm -->

For the women's e-mail, θ_spend rises across the thirds. For the men's e-mail, its top − bottom difference is near
zero (−0.004, CI −0.41 to 0.34), while the spend and visit differences are larger among heavy buyers. The men's visit
difference is the only top − bottom difference in this test whose interval excludes zero, and it is one of many
comparisons. The sample cannot estimate these gradients precisely, and whether the two e-mails' gradients differ was
not tested. The planned results for each e-mail that are not shown here are in
[`results/a1_by_tercile.csv`](results/a1_by_tercile.csv) (each third) and
[`results/a1_hillstrom.json`](results/a1_hillstrom.json) (every top − bottom difference, such as conversion).

<a id="panel"></a>
## 6. Results: grocery coupon campaigns

**Scale of the coupons.** In a post hoc summary of first-window totals, spending averages $329 per treated
household. Under the main rule, estimated campaign coupon value averages $0.29 per treated household (CI 0.22 to
0.38), about 0.09% of average spending. In a post hoc split, $0.25 of that comes from campaigns starting on the
household's first targeting date and the rest from campaigns starting later in the window. Overall, 10% of
treated households redeem any campaign coupon, and 9% redeem one from a campaign starting on that date (both
post hoc). Follow-on campaigns are common: another campaign starts for a quarter of treated households within
the first campaign window (post hoc), for 36% in the four weeks after it, and for 58% in the four weeks after
that (new starts only). The outcomes below therefore follow households through any later campaigns, and the
design cannot separate their effects from those of the first campaign.

![Event study](figures/fig2_event_study.png)

<!-- table:panel_main -->

| Difference-in-differences per household-week | During campaign | Weeks 1–4 after | Weeks 5–8 after | Pre-trend p |
|---|---|---|---|---|
| Total spend ($) | 0.05 [−1.75, 2.01] | −1.25 [−3.60, 1.06] | −2.19 [−4.65, 0.43] | 0.61 |
| Spend on promoted products ($) | −0.09 [−0.70, 0.56] | −0.74 [−1.55, 0.01] | −0.55 [−1.28, 0.29] | 0.18 (post hoc) |
| Spend on other products ($) | 0.13 [−1.32, 1.72] | −0.50 [−2.33, 1.39] | −1.64 [−3.77, 0.43] | 0.15 (post hoc) |
| Trips (baskets, count) | −0.024 [−0.081, 0.038] | −0.031 [−0.107, 0.056] | −0.080 [−0.166, 0.014] | 0.02 (post hoc) |
| Estimated campaign coupon value redeemed, any campaign ($) | 0.045 [0.034, 0.060] | 0.024 [0.015, 0.034] | 0.045 [0.033, 0.059] | n/a |
| of which coupons of campaigns starting on the first targeting date ($, post hoc) | 0.038 [0.027, 0.051] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | n/a |
| Coupon discounts recorded on purchases, any source ($) | 0.062 [0.010, 0.120] | 0.058 [−0.001, 0.117] | 0.034 [−0.028, 0.098] | 0.33 (post hoc) |

<!-- /table:panel_main -->

Treated households spent $52.9 a week before the campaign. The post hoc approximation to the minimum detectable
effect on weekly spend at 80% power is $2.77, or 5% of that spend; it is 2.8 times the realized bootstrap standard
error, not a design-stage calculation. The plan applies the pre-trend test to total spend only. Applied to trips, it
gives p = 0.02, so the trip estimates get no causal reading.

<a id="inframarginal"></a>
**Spend on promoted products.** During the campaign, treated households spend $10.8 a week on promoted products, and
the difference-in-differences estimate is −$0.09 (CI −0.70 to 0.56). As a ratio, counterfactual to actual
promoted-product spend is panel θ = 1.01 (CI 0.95 to 1.07). Under parallel trends and the other Section 4
assumptions, the interval excludes increases larger than about 5% of the treated households' observed
promoted-product spend. Three qualifications apply:
- Panel θ is a ratio of spend, not a share of coupon dollars.
- One campaign dominates the estimate. Stack 11 (campaign 8, Type A, 504 households) holds 80% of the treated
  households' promoted-product spend, the denominator of panel θ; without it, panel θ is 0.95 (CI 0.83 to 1.10; post
  hoc, Section 7).
- For the Type A stacks, promoted products are the whole coupon pool, not each household's 16 coupons (Section 3.2).
  If the effect falls only on the products of those 16 coupons, the dollar difference is the same, but the rest of
  the pool adds spend to the denominator, so a nonzero effect gives a panel θ closer to one; substitution within the
  pool could also offset gains.

<a id="per-dollar"></a>
**Sales difference per estimated coupon dollar.**

<!-- table:panel_ratio -->

| Sales DiD / coupon-value DiD (weekly campaign estimates unless otherwise specified) | Estimate | 95% interval | Draws with denominator ≤ 0 |
|---|---|---|---|
| Planned weekly formula with the main positive-discount filter (Section 3.2) | 1.1 | [−42, 44] | 0.0% |
| R4: spend winsorized at the 99th percentile | −1.3 | [−40, 36] | 0.0% |
| R5: weekly DiD in recorded coupon discounts from all sources as denominator | 0.8 | [−68, 48] | 1.1% |
| Post hoc: campaign totals with the main positive-discount filter | −1.4 | [−45, 41] | 0.0% |
| Post hoc: coupons of campaigns starting on the first targeting date only, weekly | 1.3 | [−51, 53] | 0.0% |
| Post hoc: coupons of campaigns starting on the first targeting date only, totals | −1.7 | [−53, 49] | 0.0% |
| Post hoc: shared lines split between redemptions | 1.1 | [−42, 45] | 0.0% |

<!-- /table:panel_ratio -->

With the main positive-discount filter (Section 3.2), the planned weekly formula gives 1.1 (CI −42 to 44). Keeping
this filter and using campaign totals gives −1.4 (CI −45 to 41, post hoc). Both main-rule numerators are close to
zero (+$0.05 a week and −$0.41 over the campaign), so giving longer campaigns more weight flips the sign. The ratio
of the per-week estimates is too imprecise to be informative. The standard error of the spending difference is $0.99
a week, compared with a difference of $0.045 a week in estimated campaign coupon value. The interval includes both
lower sales and $40 in additional sales per estimated coupon dollar. For the weekly ratio, the numerator is the
weekly sales DiD and the denominator is the weekly DiD in estimated campaign coupon value. Margins and the retailer's
coupon cost are not observed, so profit per coupon dollar is not identified. Section 7 separately removes the filter
from the weekly calculation (post hoc).

<a id="persistence"></a>
**Spending in the two follow-up windows.**

<!-- table:panel_robustness -->

| Total-spend DiD ($ per treated household per week) | During campaign | Weeks 1–4 after | Weeks 5–8 after | Pre-trend p |
|---|---|---|---|---|
| Planned (main) | 0.05 [−1.75, 2.01] | −1.25 [−3.60, 1.06] | −2.19 [−4.65, 0.43] | 0.61 |
| R1: within prior-spend third | 4.83 [2.27, 7.41] | 3.90 [0.57, 7.10] | 2.91 [−0.68, 6.63] | 0.09 (post hoc) |
| R2: no follow-on campaign through week 8 after (descriptive) | −0.70 [−3.45, 1.91] | −0.20 [−3.94, 3.63] | −2.14 [−6.49, 2.23] | 0.47 (post hoc) |
| R3: never-targeted controls only | 1.24 [−0.68, 3.18] | 0.34 [−2.00, 2.60] | −0.87 [−3.45, 1.70] | 0.80 (post hoc) |
| R4: spend winsorized at the 99th percentile ($210.84 a week) | −0.06 [−1.73, 1.64] | −1.01 [−3.05, 1.02] | −1.99 [−4.19, 0.33] | 0.48 (post hoc) |

<!-- /table:panel_robustness -->

Under the main specification, the weekly total-spend difference is −$1.25 in weeks 1–4 after the campaign window and
−$2.19 in weeks 5–8 after; weeks 1–4 after minus the campaign window is −$1.30 a week (CI −3.64 to 0.78). All three
intervals include zero. Those windows are not clean post-campaign periods, because follow-on campaigns reach many
treated households in them. R2 keeps the 180 treated households that start no other campaign through week 8 after the
window; because it selects on campaigns received after the event, it is descriptive. R2, R3 (only never-targeted
controls) and R4 (spend winsorized at the 99th percentile) all give intervals that include zero. R1 shows +$3.90 a
week (CI 0.57 to 7.10) in weeks 1–4 after, but R1 fails the post hoc placebo in Section 7. The data do not rule out
positive persistence. The pre-trend test is planned for the main specification only; its p-values for R1–R4 are post
hoc.

<a id="panel-heterogeneity"></a>
**By pre-window spend (planned).**

<!-- table:panel_by_third -->

| Pre-window spend | Treated households | Pre spend ($/week) | Weekly spend DiD, during | Weekly spend DiD, weeks 1–4 after | Weekly spend DiD, weeks 5–8 after | Panel θ | Weekly sales DiD / weekly estimated coupon-value DiD (main rule) | Starting another campaign (during, post hoc / 1–4 / 5–8) |
|---|---|---|---|---|---|---|---|---|
| Bottom third | 70 | 5.2 | 0.86 [−1.46, 3.43] | 4.09 [0.56, 7.69] | 1.50 [−2.26, 5.97] | 0.81 [0.61, 1.14] | 120 [−∞, +∞] | 7% / 7% / 23% |
| Middle third | 193 | 16.6 | 8.10 [5.12, 11.05] | 4.73 [1.29, 8.17] | 9.48 [5.59, 13.65] | 0.72 [0.61, 0.85] | 552 [302, 1536] | 13% / 13% / 49% |
| Top third | 686 | 68.0 | 4.32 [0.92, 7.67] | 3.65 [−0.77, 7.97] | 1.21 [−3.56, 6.12] | 0.92 [0.83, 1.02] | 75 [14, 146] | 30% / 45% / 64% |
| Top − bottom |  |  | 3.46 [−0.87, 7.86] | −0.44 [−5.85, 5.19] | −0.29 [−6.48, 5.86] | 0.11 [−0.22, 0.35] | −45 [−∞, +∞] | next table |

<!-- /table:panel_by_third -->

<!-- table:panel_by_third_other -->

| Top − bottom third (weekly DiD differences in dollars, window shares in pp) | During campaign | Weeks 1–4 after | Weeks 5–8 after |
|---|---|---|---|
| Spend on promoted products ($) | 0.27 [−1.30, 1.92] | 0.13 [−1.81, 1.96] | 0.76 [−1.28, 2.90] |
| Spend on other products ($) | 3.18 [0.24, 6.39] | −0.57 [−4.82, 3.86] | −1.04 [−5.90, 3.58] |
| Estimated campaign coupon value ($) | 0.051 [0.031, 0.073] | 0.033 [0.021, 0.047] | 0.059 [0.043, 0.077] |
| Coupon discounts, any source ($) | 0.124 [0.011, 0.248] | 0.072 [−0.089, 0.233] | 0.030 [−0.144, 0.187] |
| Share of treated households starting another campaign (pp; during: post hoc) | 23 [16, 30] | 38 [29, 44] | 41 [30, 51] |

<!-- /table:panel_by_third_other -->

Within thirds of pre-window spend, the estimates are positive in every third, and the within-third overall estimate
(R1) is $4.83 (CI 2.27 to 7.41), against $0.05 without the split. The split changes the comparison because R1 weights
each third's control change by the treated households in it, and treated households are concentrated in the top third
(686 of 949). Within a third, treated households still spend more before the campaign than controls ($68 against $43
a week in the top third, means over household-stacks pooled across stacks; post hoc); this level difference is
descriptive and does not by itself explain the change in the estimate. Heavy buyers are also more often targeted
again: the top third is 38 percentage points (CI 29 to 44) more likely than the bottom third to start another
campaign in the four weeks after the first. The post hoc placebo in Section 7 finds a within-third difference with a
larger point estimate before any campaign. Given the placebo, the estimates by third have no causal interpretation,
so the panel cannot test P1 to P3 causally by prior spend. The bottom-third ratio and the top − bottom difference in
ratios have unbounded intervals. In 15% of draws, the bottom third's estimated coupon value difference is
nonpositive, so neither the bottom-third ratio nor the difference in ratios is finite. The share of households
starting another campaign during the campaign window is post hoc; the plan names only the later windows.

<a id="posthoc"></a>
## 7. Post hoc diagnostics (not in the plan)

![Sensitivity and placebo](figures/fig3_sensitivity_and_placebo.png)

**Placebo for the within-third comparison.** The placebo uses only weeks before any campaign: thirds are formed on
weeks −8 to −5, and the "effect" is measured in weeks −4 to −1.

<!-- table:placebo -->

| Post hoc placebo, weeks −4 to −1 vs. −8 to −5 (spending gaps in $ per household-week) | Main sample | Positive spend in weeks −8..−5 (thirds re-formed) |
|---|---|---|
| Household-stacks | 11,387 | 9,308 |
| No split | −2.49 [−4.83, −0.10] | −0.16 [−2.48, 2.54] |
| Within prior-spend third | 7.38 [4.31, 10.30] | 7.86 [4.72, 10.94] |
| Bottom / middle / top third | 8.96 / 8.94 / 6.71 | 5.71 / 10.98 / 7.09 |

<!-- /table:placebo -->

Within thirds, the placebo is +$7.38 a week (CI 4.31 to 10.30), a point estimate above R1's +$4.83; the difference
between the two was not tested. The main sample requires a purchase anywhere in weeks −8 to −1, which includes the
placebo's outcome weeks. Requiring positive spend in weeks −8 to −5 instead, with the thirds formed on those weeks,
gives +$7.86 (CI 4.72 to 10.94) within thirds and −$0.16 (CI −2.48 to 2.54) without the split. The no-split placebo
is therefore sensitive to the sample rule (−$2.49, CI −4.83 to −0.10, in the main sample), while the within-third
placebo is positive under both; neither comparison identifies why. One possible explanation is that treated and
control households in the same third revert toward different long-run means. The placebo weakens the case for a
causal reading of R1 and the by-third estimates. It cannot give the direction or size of any bias during the
campaign, where the base period is eight weeks and the thirds are formed on all of it. In the main placebo sample,
two households in one stack share a spend value across a cut point; reversing the tie order changes the point
estimate by less than $0.000001 (the interval was not recomputed;
[`results/b6_implementation_checks.json`](results/b6_implementation_checks.json)).

**Pre-trend sensitivity.**

<!-- table:trend_sensitivity -->

| Untreated trend (spending gaps in $ per household-week) | During campaign | Weeks 1–4 after | Weeks 5–8 after |
|---|---|---|---|
| Planned: common dollar trends, total spend | 0.05 [−1.75, 2.01] | −1.25 [−3.60, 1.06] | −2.19 [−4.65, 0.43] |
| Post hoc: linear pre-trend continues, total spend | 4.31 [0.36, 8.61] | 6.08 [−0.58, 13.57] | 7.51 [−1.22, 16.91] |
| … promoted products | −0.58 [−2.07, 0.81] | −1.60 [−3.96, 0.66] | −1.69 [−4.81, 1.41] |
| … other products | 4.89 [1.69, 8.43] | 7.69 [1.96, 13.38] | 9.20 [1.92, 16.43] |
| Post hoc: common percentage trends, total spend | −1.04 [−4.07, 1.70] | −4.63 [−8.58, −1.35] | −5.53 [−9.55, −1.84] |

<!-- /table:trend_sensitivity -->

The planned joint test does not reject (p = 0.61), yet the total-spend coefficients fall overall from +$3.48 at week
−8 to $0 at week −1, the reference week (post hoc pooled linear slope −$0.59 a week, CI −1.15 to −0.07). The slope
and the main-sample no-split placebo are linear combinations of the same pre-period coefficients, so they are not
independent checks. If the pooled pre-period slope continued, the during-campaign difference in total spend would be
+$4.31 (CI 0.36 to 8.61): +$4.89 (CI 1.69 to 8.43) on products outside the initial product pool, some of which later
campaigns may cover, partly offset by −$0.58 (CI −2.07 to 0.81) on promoted products. Its bootstrap refits the slope
in each draw and holds the treated households' mean distance in weeks from the pre window at its sample value;
extending each stack's own trend would be a different assumption. The joint test rejects common percentage trends in
the pre period (p = 0.006). The placebo estimate under that assumption is −9.9% (CI −15.6% to −4.3%). These rows are
estimates under different assumptions, not bounds: nothing in the data guarantees that the untreated trend lies
between them.

**How concentrated the panel θ estimate is.**

<!-- table:theta_concentration -->

| Sample | Treated households | Panel θ |
|---|---|---|
| All 12 stacks (planned estimate) | 949 | 1.01 [0.95, 1.07] |
| Type A stacks only (11, 15) | 607 | 1.01 [0.95, 1.07] |
| Type B and C stacks only | 342 | 1.04 [0.75, 1.50] |
| Without stack 11 (80% of treated promoted-product spend) | 445 | 0.95 [0.83, 1.10] |
| Without stack 15 (18% of treated promoted-product spend) | 846 | 1.02 [0.96, 1.10] |

<!-- /table:theta_concentration -->

The two Type A stacks hold 98% of the treated households' promoted-product spend, the denominator of panel θ. The
panel θ result describes these broad campaigns, not coupon programs in general.

**Coupon valuation.** Splitting the 47 lines shared by two redemptions, instead of counting them for both, lowers the
mean matched value from $1.22 to $1.18; both weekly ratios round to 1.1.

**Matching rule (post hoc sensitivity).** The main implementation requires a positive manufacturer coupon
discount on each matched line. The written plan omits this condition (Section 3.2). Under the literal wording,
1,839 of the 2,102 redemptions match, 709 of them at $0, and the total estimated value falls from $2,572 to
$1,589. The table compares the two estimates of the per-dollar ratio using the same sample and bootstrap draws
([`code/b7_posthoc_literal_matching.py`](code/b7_posthoc_literal_matching.py); the main column reproduces the
main estimates, which use the positive-discount filter).

<!-- table:literal_matching -->

| Matching rule for campaign redemptions | Positive coupon discount required (main) | No positive-discount filter (literal wording, post hoc) |
|---|---|---|
| Redemptions by treated households in their first windows (of 222) | 104 matched, 0 of them at $0 | 190 matched, 86 of them at $0 |
| Estimated coupon value per treated household over the window ($) | 0.29 | 0.16 |
| Weekly coupon value difference-in-differences ($) | 0.045 [0.034, 0.060] | 0.025 [0.018, 0.034] |
| Weekly ratio, all treated households | 1.1 [−42, 44] | 2.0 [−78, 81] |
| Weekly ratio by pre-window third (bottom / middle / top) | 120 / 552 / 75 | 176 / 1137 / 135 |
| P2, weekly ratio difference (top − bottom third) | −45 [−∞, +∞] | −41 [−∞, +∞] |

<!-- /table:literal_matching -->

Removing the filter leaves the sales difference unchanged but reduces the weekly difference in estimated campaign
coupon value, raising the ratio from 1.1 to 2.0. The wider interval still leaves the ratio uninformative. The
interval for P2 remains unbounded. Under both rules the bottom-third denominator is nonpositive in 148 of 999 draws.
The [full matching results](results/b7_posthoc_literal_matching.json) give the intervals and draw diagnostics by
third. The estimates by prior-spend third have no causal interpretation (Section 6). Like the main ratio, these
estimates take the imputed values as given.

<a id="scorecard"></a>
## 8. Predictions

The plan's decision rule: a prediction is supported if the 95% CI excludes zero in the predicted direction,
contradicted if it excludes zero in the other direction, and not distinguishable otherwise.

| Prediction | Randomized test | Grocery panel: estimate | Panel: verdict and validity |
|---|---|---|---|
| P1: θ rises with prior spend | θ_spend +0.12 [−0.24, 0.44], θ_conv +0.07 [−0.18, 0.31]: not distinguishable | Panel θ top − bottom +0.11 [−0.22, 0.35] | Not distinguishable; the within-third design fails the placebo |
| P2: weekly sales difference per estimated coupon dollar falls with prior spend | The source describes no offer value | −45, interval unbounded (−41 under the literal matching wording, post hoc) | Not distinguishable; the design fails the placebo |
| P3: smaller effect after the promotion | Two-week outcome only | Weeks 1–4 after − during −$1.30 [−3.64, 0.78]; by third, weeks 1–4 after: bottom +4.09 [0.56, 7.69], top +3.65 [−0.77, 7.97] | Not distinguishable from zero overall; the top-third estimate is positive, against the prediction, but its interval includes zero; the by-third design fails the placebo |
| P4: small spillover to other products | – | Other products +0.13 [−1.32, 1.72], promoted −0.09 [−0.70, 0.56] | Not testable as stated: the plan set no threshold for "small" |

<a id="discussion"></a>
## 9. Discussion

In the randomized test, assignment to this retailer's e-mails raised two-week spending, but much of the e-mailed
customers' two-week spending would have occurred without the e-mails. A discount or coupon could have a different
effect, which the test does not measure. The prior-spend gradient in the spending ratio is imprecisely estimated. The
analysis did not test whether this gradient differed between the two e-mails. These results therefore leave
unresolved the distinction Ascarza (2018) draws between baseline value and responsiveness.

The grocery panel illustrates the measurement problem Lewis and Rao (2015) describe for advertising. Under the
positive-discount rule, estimated campaign coupon value is just $0.09 per $100 of first-window spending. A standard
error of one for the sales difference per estimated coupon dollar would require about 480 times as many independent
households. This post hoc approximation holds the weekly difference in estimated campaign coupon value fixed and
assumes variance falls in inverse proportion to the number of households. In the observational panel, comparisons
within spending groups can mislead targeting decisions. When households are grouped into thirds by recent spending,
the placebo point estimate before the campaign exceeds the point estimate during it.

To identify incremental sales by spending segment, a firm can randomly assign customers within each segment to an
offer group or a holdout group. Estimating net returns also requires the retailer-funded cost of each redemption,
contact costs, margins and later sales. To compare offer depths in the same population, the firm could randomize
depth within each segment.

<a id="limitations"></a>
## 10. Limitations

- **Source of the data.** The author reanalyzed two public datasets and neither designed nor ran the retailer's
  e-mail experiment.
- **The e-mail test.** The source describes no discount in the e-mails, and outcomes cover only two weeks.
- **One year of panel data.** Each stack has only eight pre-campaign weeks. Households first targeted in 2016, in
  February 2017 or after August 2017 cannot anchor a complete stack. Later campaigns still affect control eligibility
  and overlap the retained windows.
- **Identification in the panel.** The analysis treats the panel as observational because the targeting rule is
  undocumented. The pre-period coefficients show a trend. Identifying the total-spend effect requires an assumption
  about how that trend would have evolved without targeting. Follow-on campaigns overlap both the campaign and
  follow-up windows, so the design cannot isolate the first mailer's effect.
- **Promoted products.** For Type A campaigns, promoted-product spending covers all products in the campaign's coupon
  pool. The data do not identify each household's 16 coupons (Section 3.2).
- **Coupon costs.** Under the main matching rule, imputation accounts for 55% of estimated campaign coupon value in
  the first campaign window. The main rule requires a positive manufacturer coupon discount on each matched line. The
  plan omits this filter. The post hoc weekly ratio without this filter is 2.0 (CI −78 to 81) and remains
  uninformative (Section 7). The retailer's net coupon cost, margins, and mailing and printing costs are not
  observed.
- **Inference.** The bootstrap takes imputed values and spend thirds as given and does not reflect shocks common to a
  campaign.
- **Scope.** The panel θ result rests mostly on two broad campaigns. The Complete Journey covers frequent shoppers at
  one retailer. Hillstrom does not name the retailer that ran the e-mail test. Neither set of results generalizes
  directly to other markets or to business customers.

<a id="reproduction"></a>
## 11. Reproduction

```bash
pip install -r requirements.txt
# download the data as described in data/README.md (raw files go in data/raw/)
Rscript --vanilla code/s00_convert.R        # Complete Journey .rda/.rds -> parquet
python3 -I code/s01_verify_structure.py     # structural checks run before the plan
python3 -I code/a0_describe_data.py         # Section 3 descriptive figures
python3 -I code/a1_hillstrom.py             # Section 5
python3 -I code/b1_build_panel.py           # stacked panel and coupon valuation
python3 -I code/b2_estimate.py              # Section 6
python3 -I code/b4_posthoc_placebo.py       # Section 7, post hoc
python3 -I code/b5_posthoc_sensitivity.py   # Section 7, post hoc
python3 -I code/b6_implementation_checks.py # implementation checks
python3 -I code/b7_posthoc_literal_matching.py # Section 7, post hoc

python3 -I code/c1_figures.py               # figures
python3 -I code/d1_tables.py                # the 12 results tables in this README, from results/
python3 -m pytest -q code/tests             # 24 checks
```

Seeds, windows and bootstrap draws are in [`code/config.json`](code/config.json).

The tests check:

- the closed-form estimator: on synthetic data it equals the weighted fixed-effects regression (to 1e-8), recovers a
  known effect, and resamples a household in two stacks as one unit;
- the Hillstrom bootstrap: seeded, with each randomization arm kept at its size;
- the coupon valuation rule, its independence from row order, and the positive-discount filter in matching;
- the ratio flags, including a ratio whose every draw is undefined, and the agreement of the saved main-rule ratios
  and diagnostics in b2 and b7;
- strict JSON in every results file and complete event weeks;
- facts Section 3.2 states about the converted tables: their row counts, no missing transaction product ids or
  manufacturer coupon discounts, identical nonzero and positive discount filters, and the redemption table's four
  fields with no amount;
- the Hillstrom input file.

Tests that need the raw, interim or derived data (4 of the 24) are skipped when those files are absent. The analysis
ran with Python 3.13, pandas 2.2, statsmodels 0.15, R 4.5.2 and nanoparquet 0.5.1.

| Path | Contents |
|---|---|
| `docs/00_framework.md`, `docs/01_analysis_plan.md` | framework and plan, hashes in `logs/plan_hash.txt` |
| `docs/02_deviations.md` | differences between plan and execution, and each revision |
| `code/a0_describe_data.py` | descriptive figures for Section 3 |
| `code/a1_hillstrom.py` | randomized benchmark |
| `code/b1_build_panel.py`, `code/stacked.py`, `code/b2_estimate.py` | panel, estimator, planned estimates and post hoc checks |
| `code/b4_posthoc_placebo.py`, `code/b5_posthoc_sensitivity.py` | post hoc diagnostics |
| `code/b6_implementation_checks.py` | campaign calendar, same-day campaigns, window lengths, ties in the thirds and redemption matching |
| `code/b7_posthoc_literal_matching.py` | per-dollar ratio under the plan's literal matching wording (post hoc) |
| `code/d1_tables.py`, `results/tables.md` | the 12 results tables, generated from the results files |
| `results/`, `logs/` | JSON/CSV outputs and run logs |

## References

- Anderson, E. T., and Simester, D. I. (2004). Long-run effects of promotion depth on new versus established
  customers: Three field studies. *Marketing Science*, 23(1), 4–20.
  [doi:10.1287/mksc.1030.0040](https://doi.org/10.1287/mksc.1030.0040)
- Ascarza, E. (2018). Retention futility: Targeting high-risk customers might be ineffective. *Journal of Marketing
  Research*, 55(1), 80–98. [doi:10.1509/jmr.16.0163](https://doi.org/10.1509/jmr.16.0163)
- Callaway, B., and Sant'Anna, P. H. C. (2021). Difference-in-differences with multiple time periods. *Journal of
  Econometrics*, 225(2), 200–230. [doi:10.1016/j.jeconom.2020.12.001](https://doi.org/10.1016/j.jeconom.2020.12.001)
- Cengiz, D., Dube, A., Lindner, A., and Zipperer, B. (2019). The effect of minimum wages on low-wage jobs.
  *Quarterly Journal of Economics*, 134(3), 1405–1454. [doi:10.1093/qje/qjz014](https://doi.org/10.1093/qje/qjz014)
- Goodman-Bacon, A. (2021). Difference-in-differences with variation in treatment timing. *Journal of Econometrics*,
  225(2), 254–277. [doi:10.1016/j.jeconom.2021.03.014](https://doi.org/10.1016/j.jeconom.2021.03.014)
- Gordon, B. R., Zettelmeyer, F., Bhargava, N., and Chapsky, D. (2019). A comparison of approaches to advertising
  measurement: Evidence from big field experiments at Facebook. *Marketing Science*, 38(2), 193–225.
  [doi:10.1287/mksc.2018.1135](https://doi.org/10.1287/mksc.2018.1135)
- Hillstrom, K. (2008). The MineThatData e-mail analytics and data mining challenge. MineThatData blog, 20 March
  2008. [Link](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html)
- Hitsch, G. J., Misra, S., and Zhang, W. W. (2024). Heterogeneous treatment effects and optimal targeting policy
  evaluation. *Quantitative Marketing and Economics*, 22(2), 115–168.
  [doi:10.1007/s11129-023-09278-5](https://doi.org/10.1007/s11129-023-09278-5)
- Lewis, R. A., and Rao, J. M. (2015). The unfavorable economics of measuring the returns to advertising. *Quarterly
  Journal of Economics*, 130(4), 1941–1973. [doi:10.1093/qje/qjv023](https://doi.org/10.1093/qje/qjv023)
- Lin, W. (2013). Agnostic notes on regression adjustments to experimental data: Reexamining Freedman's critique.
  *Annals of Applied Statistics*, 7(1), 295–318. [doi:10.1214/12-AOAS583](https://doi.org/10.1214/12-AOAS583)
- Pauwels, K., Hanssens, D. M., and Siddarth, S. (2002). The long-term effects of price promotions on category
  incidence, brand choice, and purchase quantity. *Journal of Marketing Research*, 39(4), 421–439.
  [doi:10.1509/jmkr.39.4.421.19114](https://doi.org/10.1509/jmkr.39.4.421.19114)
- Roth, J., Sant'Anna, P. H. C., Bilinski, A., and Poe, J. (2023). What's trending in difference-in-differences? A
  synthesis of the recent econometrics literature. *Journal of Econometrics*, 235(2), 2218–2244.
  [doi:10.1016/j.jeconom.2023.03.008](https://doi.org/10.1016/j.jeconom.2023.03.008)
- Sahni, N. S., Zou, D., and Chintagunta, P. K. (2017). Do targeted discount offers serve as advertising? Evidence
  from 70 field experiments. *Management Science*, 63(8), 2688–2705.
  [doi:10.1287/mnsc.2016.2450](https://doi.org/10.1287/mnsc.2016.2450)
- Sun, L., and Abraham, S. (2021). Estimating dynamic treatment effects in event studies with heterogeneous treatment
  effects. *Journal of Econometrics*, 225(2), 175–199.
  [doi:10.1016/j.jeconom.2020.09.006](https://doi.org/10.1016/j.jeconom.2020.09.006)
- Wing, C., Freedman, S. M., and Hollingsworth, A. (2024). Stacked difference-in-differences. NBER Working Paper
  32054. [doi:10.3386/w32054](https://doi.org/10.3386/w32054)

## Data terms

The Hillstrom file was posted publicly for an open analytics challenge without a stated license. The Complete Journey
data originate from 84.51° and are distributed through the CRAN package
[`completejourney`](https://cran.r-project.org/package=completejourney) (package license CC0). Neither is
redistributed here.

## License

The code, documentation and figures in this repository are released under the MIT License (see `LICENSE`). The
data are not covered: they belong to their original providers and are not redistributed here (see Data terms above).
