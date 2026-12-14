# Promotions as Customer Investments: Incremental and Inframarginal Spend in a Randomized E-mail Test and a Grocery Coupon Panel

## Abstract

How much of the spending a promotion touches would have happened without it? This project reanalyzes two public
datasets that answer different parts of that question. In a randomized test run by a retailer, 64,000 customers who
had bought in the past year were split into thirds: one third received an e-mail featuring men's merchandise, one third an e-mail
featuring women's merchandise, and one third no e-mail. The source describes no discount in either e-mail. An
e-mail raised mean two-week spend by $0.60 per customer (95% CI 0.38 to 0.82), and mean spend without an e-mail was
52% of mean spend with one (CI 39% to 67%). The sample is too small to tell whether that ratio changes with prior
spend. In an observational panel of 2,469 grocery households, a stacked difference-in-differences around each
household's first direct-mail coupon campaign finds no detectable change in spend on the promoted products. The
effect on total spend depends on the assumed pre-campaign trend: +$0.05 a week if dollar trends are common, +$4.3 if
the pre-campaign slope continues. Comparisons within prior-spend groups fail a post hoc placebo (+$7.4 a week before
any campaign), and the coupons redeemed, $0.29 per targeted household, are too small to estimate a return per
coupon dollar.

| Quantity | What the data support |
|---|---|
| Effect of a marketing e-mail on two-week spend | Identified by randomization: +$0.60 per customer (CI 0.38 to 0.82) |
| Mean spend without an e-mail relative to with one | Identified by randomization: 52% (CI 39% to 67%) |
| Share of e-mailed buyers who would have bought anyway | 54% (CI 43% to 65%) if the e-mail deters no one from buying; an upper bound otherwise |
| Share of discount dollars spent on purchases made anyway | Not identified by either dataset |
| Effect of coupon campaigns on total spend | Depends on the assumed untreated trend: +$0.05 under common dollar trends, +$4.3 if the pre-campaign slope continues |
| Spend on the promoted products | No detectable change: counterfactual-to-actual ratio 1.01 (CI 0.95 to 1.07), driven mainly by one broad campaign |
| Return per coupon dollar | Not estimable: 1.1 (CI −42 to 44) |
| Persistence after the campaign | Imprecise; the later windows are partly covered by follow-on campaigns |
| Differences by prior spend | Imprecise in the randomized test; the panel comparison fails a placebo |

The analysis plan was fixed and hashed before any comparison between promoted and non-promoted customers, and every
planned analysis is reported. Analyses added afterwards are labelled post hoc. [`docs/02_deviations.md`](docs/02_deviations.md)
lists every difference between the plan and its execution, including this second version (2026-12-14), which
followed an external review.

<a id="question"></a>
## 1. Motivation and related work

Firms spend on promotions, credits and targeted offers to win adoption and grow spend. Whether such a customer
investment pays depends on two quantities that redemption data cannot reveal. The first is how much of the redeemed
value went to purchases that would have happened anyway. The second is whether the purchases the offer did cause
are borrowed from later weeks or add to them.

The field evidence on both is mixed. In catalog experiments, Anderson and Simester (2004) found that deeper
discounts raised later purchases by new customers but lowered them for established ones. Pauwels, Hanssens and
Siddarth (2002) found that price promotions rarely leave permanent effects on category incidence, brand choice or
purchase quantity. Sahni, Zou and Chintagunta (2017) found that targeted discount offers raise spending beyond the
offers redeemed, an effect closer to advertising than to a price cut.

Two measurement problems run through this literature. Effects are small relative to the variation in individual
spend, so even large randomized samples estimate them imprecisely (Lewis and Rao, 2015). And without randomization,
targeted customers differ from the rest, so observational estimates can be far from experimental ones (Gordon,
Zettelmeyer, Bhargava and Chapsky, 2019). Targeting adds a third problem: the customers with the highest baseline
value are not necessarily the ones an intervention moves most (Ascarza, 2018; Hitsch, Misra and Zhang, 2024). This
project pairs a randomized benchmark with an observational panel to show what each design can and cannot say about
these quantities.

The panel design draws on the staggered-adoption literature. With staggered timing, two-way fixed-effects
regressions compare later-treated with earlier-treated units and can be biased when effects differ across units or
over time (Goodman-Bacon, 2021; Callaway and Sant'Anna, 2021; Sun and Abraham, 2021; Roth, Sant'Anna, Bilinski and
Poe, 2023, review the literature). Stacked designs avoid those comparisons by building one clean comparison per
adoption date (Cengiz, Dube, Lindner and Zipperer, 2019), and Wing, Freedman and Hollingsworth (2024) give the
weights under which a stacked regression estimates a well-defined average effect.

<a id="framework"></a>
## 2. Framework and estimands

The firm chooses whom to target and how deep an offer to make, and it pays the offer on every redeemed purchase.
For a targeted customer, the offer is worth the margin on the spend it causes, during and after the promotion, minus
the promotion dollars redeemed. A customer buys when baseline utility plus the value of the offer clears a
threshold. Customers who would clear it without the offer are inframarginal: for them the offer is a transfer.
Customers just below it are marginal, and the offer changes what they buy. Heavy buyers redeem often but are more
likely to be inframarginal; light buyers redeem rarely, but more of what they buy with the offer is new. Extra spend
can persist through habit or learning, or it can be borrowed from later weeks through stockpiling.

The break-even rule follows directly. At a 25% gross margin, a promotion dollar pays for itself only if it brings
more than $4 of incremental spend (more than 1/m). This is an illustration, not an estimate from these data.

The two designs identify different quantities.

- **Randomized test.** Random assignment identifies the mean of each potential outcome. θ_spend = E[Y(0)] / E[Y(1)]
  is mean spend without the e-mail relative to mean spend with it. Summed over e-mailed customers, it is the share of
  their spend that would have occurred anyway; it does not say which purchases those were. θ_conv =
  P(B(0)=1) / P(B(1)=1) equals the share of e-mailed buyers who would have bought anyway only under monotonicity,
  that is, if the e-mail deters no one from buying. Without monotonicity it is an upper bound on that share.
- **Panel.** θ = 1 − ATT(promoted-product spend) / (treated mean of that spend) is the ratio of counterfactual to
  actual promoted-product spend among targeted households. It exceeds one when the estimated effect is negative. The
  framework reads θ as a share of coupon dollars, which assumes that redemption is equally likely on marginal and
  inframarginal purchases. This README does not use that reading, because the data do not show which redemptions
  were on purchases that would have happened anyway.

The predictions were written before any data were opened ([`docs/00_framework.md`](docs/00_framework.md)):
- **P1**: θ rises with prior spend.
- **P2**: incremental spend per promotion dollar falls with prior spend.
- **P3**: the effect after the promotion is smaller than the effect during it; non-negative for light buyers, zero
  or negative for heavy buyers.
- **P4**: spillovers to non-promoted products are small relative to the effect on promoted products.

<a id="data"></a>
## 3. Data

### 3.1 The randomized e-mail test (Hillstrom, 2008)

Kevin Hillstrom released this file in 2008 for an open analytics challenge; the test itself was run by a retailer
he does not name. According to his description, the file holds 64,000 customers who had last purchased within
twelve months. One third were randomly chosen to receive an e-mail campaign featuring men's merchandise, one third
an e-mail campaign featuring women's merchandise, and one third no e-mail. Visits, purchases and spend were then
tracked for two weeks. The challenge asked which e-mail worked better, by how much, and which customers should
receive it. Its arm-level averages are widely reported and were known in rough terms before the plan was written.

The source describes each e-mail only by the merchandise it featured and mentions no discount or offer. This
analysis therefore treats the e-mail as a marketing contact without a price offer, and nothing in it measures the
effect of a discount.

| Variable | Meaning (source description) | In the sample |
|---|---|---|
| `segment` | Assigned arm | Men's e-mail 21,307; women's e-mail 21,387; no e-mail 21,306 |
| `recency` | Months since last purchase | 1 to 12, median 6 |
| `history` | Dollars spent in the past year | Mean $242, median $158 |
| `mens`, `womens` | Bought men's or women's merchandise in the past year | 55% and 55% |
| `newbie` | New customer in the past twelve months | 50% |
| `zip_code` | Urban, suburban or rural zip code | 40%, 45% and 15% |
| `channel` | Channels purchased from in the past year | Web 44%, phone 44%, multichannel 12% |
| `visit`, `conversion`, `spend` | Website visit, purchase and dollars spent in the two weeks after the e-mail | 14.7% visited; 0.90% (578 customers) bought, spending $116 on average |

Purchases are rare: only 578 of the 64,000 customers bought anything in the two weeks. Mean spend per customer, the
main outcome, is therefore driven by a few hundred purchases averaging $116, which is why its differences are
estimated much less precisely, relative to their size, than the differences in visits.

### 3.2 The Complete Journey (84.51°)

The Complete Journey records every in-store purchase made in 2017 by 2,469 households that shop frequently at one
grocery retailer: 1,469,307 transaction lines in 155,848 baskets across 457 stores. Averaged over the year, a
household spends $35.7 a week (median $23.2). The data originate from 84.51° and are distributed through the R package
`completejourney`. They include the retailer's direct-mail campaigns: who received each campaign, which products
each campaign's coupons cover, and which coupons each household redeemed. Demographics are available for only 801
households and are not used.

Over the year the retailer ran 27 campaigns of three types, with 6,589 household-campaign receipts. 1,559
households received at least one campaign (4.2 on average, up to 15), and 910 received none. The package
documentation describes how coupons were assigned:

| Campaign type | Campaigns | Length (days) | Household receipts | Redemptions | Coupons each participant receives |
|---|---|---|---|---|---|
| Type A | 4 | 47 to 56 | 3,647 | 1,718 | 16 coupons from the campaign's pool, selected on the household's prior purchases; which 16 is not recorded |
| Type B | 17 | 33 to 62 | 2,368 | 323 | All of the campaign's coupons |
| Type C | 6 | 33 to 162 | 574 | 61 | All of the campaign's coupons |

The coupon table has 116,204 rows (111,332 after removing exact duplicates) and 981 coupon codes. A single code can
cover many products, such as any private-label frozen vegetable. This matters for how "promoted products" are
defined. Here they are the products covered by the first campaign's coupons. For a Type A campaign that is the whole
pool, because the data do not say which 16 coupons a household received: the two Type A campaigns in the estimation
sample cover 17,178 and 35,616 of the 92,331 products in the product table. Type B and C campaigns in the sample
cover 18 to 898 products each.

**Money fields.** The package documentation defines four:
- `sales_value`: the dollars the retailer receives from the sale ($4.60 million over the year);
- `retail_disc`: the loyalty-card discount ($791,651);
- `coupon_disc`: the manufacturer coupon discount ($26,360, or 0.6% of sales, from all coupons, not only campaign
  coupons);
- `coupon_match_disc`: the retailer's match of a manufacturer coupon ($4,543). On the redemptions matched to purchase
  lines, the match is 14% of the coupon discount.

The data do not show whether the retailer is reimbursed for manufacturer coupons. Coupon value in this project is
therefore the face value redeemed, not the retailer's cost.

**Valuing redemptions.** The 2,102 redemption records, made by 410 households, carry a date and a coupon code but
no dollar value. Of these, 1,130 (54%) match a same-day transaction line on a covered product with a coupon
discount. Their mean value is $1.22, and each unmatched redemption is valued at its campaign's mean. Among the 222
redemptions by targeted households during their first campaign, 53% are unmatched and 55% of the value is imputed.

**Targeting.** The retailer decided which households received each campaign, and the data do not say how. The
panel is therefore observational, not an experiment.

Download instructions, checksums and terms are in [`data/README.md`](data/README.md); neither dataset is
redistributed here. The descriptive figures in this section come from
[`code/a0_describe_data.py`](code/a0_describe_data.py) and [`results/a0_data_description.json`](results/a0_data_description.json).

<a id="design"></a>
## 4. Design

**Plan and timing.** The plan ([`docs/01_analysis_plan.md`](docs/01_analysis_plan.md)) was written after the
structural checks in [`code/s01_verify_structure.py`](code/s01_verify_structure.py). Those checks covered variable
meanings, coverage, coupon linkage, and pooled spend and coupon totals that do not split households by treatment.
The plan was written before any comparison between promoted and non-promoted customers. Its SHA-256 and that of the
framework were recorded in [`logs/plan_hash.txt`](logs/plan_hash.txt) before the first estimation run; the record is
the author's own, not an independent timestamp. Every planned analysis is reported, and Section 7 holds the post hoc
ones.

**Randomized test.** Differences in means use HC2 standard errors and normal intervals. The θ ratios and every
quantity by third of prior-year spend use percentile intervals from 2,000 bootstrap draws, each of which resamples
every randomization arm at its own size. Thirds of prior-year spend are cut at $91.14 and $254.61 over the pooled
sample. The balance checks give:
- joint multinomial-logit likelihood-ratio test: p = 0.89;
- chi-square tests for zip type and channel: p = 0.58 and p = 0.46;
- smallest p for a single indicator: 0.22.

These results are consistent with random assignment but do not prove it. The Lin (2013) adjustment, with centered
covariates fully interacted with treatment, changes the spend differences by less than $0.003.

**Panel: the idea.** Households are compared with themselves before and after their first campaign, relative to
households not yet (or never) targeted over the same weeks. The largest comparison illustrates the design. Campaign 8, a Type A
campaign, began on 8 May 2017 and was the first campaign for 504 households in the sample. Their change in weekly
spend from the eight weeks before to the campaign weeks is compared with the change over the same weeks for 801
households that had not yet been targeted, or never were. Each such comparison is a stack; the estimate averages the stacks,
weighting each by its number of treated households.

**Panel: details.**
- **Event.** A household's event is the start of its first campaign.
- **Stacks and controls.** Each stack holds the households first targeted on one date. Its controls are households
  with no campaign in the records, or whose first campaign starts after the stack's window ends. 139 households are
  treated in one stack and serve as controls in an earlier one.
- **Windows** (7-day bins). Eight weeks before the campaign; the campaign weeks (5 to 9 depending on the stack,
  counting the end date); then two 4-week windows after it.
- **Sample.** Stacks whose window does not fall within 2017 are dropped, which leaves 12 stacks with first campaigns from
  March to August 2017. They hold 949 treated households and 714 to 933 controls per stack (1,157 distinct control
  households). Treated and control households must have purchased in the pre window.
- **Estimator.** ATT = Σ_s N_s^T (mean Δ_treated − mean Δ_control) / Σ_s N_s^T, where Δ is the change in a
  household's mean weekly outcome over a window from its pre-window mean. Event-study coefficients use week −1 as
  the reference. On these collapsed household-stack data, the estimator equals the Wing, Freedman and Hollingsworth
  (2024) weighted regression with household-by-stack and stack-by-period fixed effects (checked to 1e-8 in the
  tests). A regression on raw household-weeks would instead weight campaigns of different lengths differently. Cells
  without treated or control households are dropped and the weights renormalized.
- **Inference.** A household cluster bootstrap with 999 draws, in which all of a household's stack copies are drawn
  together. The intervals take the imputed coupon values, the spend thirds and the winsorizing cap as given.
- **Assumptions for a causal reading.** No anticipation, parallel trends in untreated spend, and no spillover
  between targeted and control households.
- **Planned validity check.** A joint Wald test of the seven pre-period event-study coefficients; if p < 0.05, the
  outcome gets no causal reading. Not rejecting does not establish parallel trends.

<a id="randomized"></a>
## 5. Results: randomized e-mail test

<!-- table:randomized_main -->

|  | Any e-mail | Men's e-mail | Women's e-mail |
|---|---|---|---|
| Mean spend, e-mail / no e-mail ($, 2 weeks) | 1.25 / 0.65 | 1.42 / 0.65 | 1.08 / 0.65 |
| Difference in mean spend ($), HC2 interval | 0.60 [0.38, 0.82] | 0.77 [0.49, 1.05] | 0.42 [0.17, 0.68] |
| Conversion, e-mail / no e-mail | 1.07% / 0.57% | 1.25% / 0.57% | 0.88% / 0.57% |
| Visit, e-mail / no e-mail | 16.7% / 10.6% | 18.3% / 10.6% | 15.1% / 10.6% |
| θ_spend: mean spend, no e-mail / e-mail | 0.52 [0.39, 0.67] | 0.46 [0.34, 0.61] | 0.61 [0.45, 0.82] |
| θ_conv: conversion, no e-mail / e-mail | 0.54 [0.43, 0.65] | 0.46 [0.37, 0.56] | 0.65 [0.52, 0.82] |

<!-- /table:randomized_main -->

An e-mail raised mean two-week spend by $0.60 per customer, from $0.65 to $1.25: by $0.77 for the men's e-mail and
$0.42 for the women's. Summed over e-mailed customers, 52% of their two-week spend would have occurred without the
e-mail. The corresponding 54% for buyers holds only if no customer is deterred from buying by the e-mail; otherwise
it is an upper bound. Because the source describes no discount in the e-mails, neither number is a share of
discount dollars.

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
The two e-mails also point in different directions:

<!-- table:randomized_by_arm -->

|  | θ_spend by third (bottom / middle / top) | θ_spend, top − bottom | Spend difference by third ($) | Spend difference, top − bottom ($) | Visit difference, top − bottom (pp) |
|---|---|---|---|---|---|
| Men's e-mail | 0.48 / 0.42 / 0.47 | −0.004 [−0.41, 0.34] | 0.56 / 0.71 / 1.05 | 0.49 [−0.25, 1.24] | 2.0 [0.4, 3.7] |
| Women's e-mail | 0.44 / 0.66 / 0.73 | 0.29 [−0.15, 0.74] | 0.65 / 0.27 / 0.36 | −0.29 [−0.99, 0.40] | 0.1 [−1.5, 1.8] |

<!-- /table:randomized_by_arm -->

For the women's e-mail, θ_spend rises across the thirds. For the men's e-mail it is flat, while the spend and visit
differences are larger among heavy buyers. The men's visit difference is the only top − bottom difference in this
test whose interval excludes zero, and it is one of many comparisons. The sample cannot estimate these gradients
precisely, and whether the two e-mails' gradients differ was not tested.

<a id="panel"></a>
## 6. Results: grocery coupon campaigns

**Scale of the investment.** Over its first campaign, a targeted household spends $329 on average. It redeems $0.29
of campaign coupons (CI 0.22 to 0.38), about 0.09% of its spend. Of that, $0.25 comes from the first campaign's own
coupons and the rest from other campaigns that start during the window. 10% of targeted households redeem any
campaign coupon, and 9% redeem one from their first campaign. Follow-on campaigns are common: a quarter of targeted
households start another campaign while the first is running, 36% in the four weeks after it, and 58% in the four
weeks after that. The later windows are therefore partly promoted too.

![Event study](figures/fig2_event_study.png)

<!-- table:panel_main -->

| Outcome per household-week | During campaign | Weeks 1–4 after | Weeks 5–8 after | Pre-trend p |
|---|---|---|---|---|
| Total spend ($) | 0.05 [−1.75, 2.01] | −1.25 [−3.60, 1.06] | −2.19 [−4.65, 0.43] | 0.61 |
| Spend on promoted products ($) | −0.09 [−0.70, 0.56] | −0.74 [−1.55, 0.01] | −0.55 [−1.28, 0.29] | 0.18 |
| Spend on other products ($) | 0.13 [−1.32, 1.72] | −0.50 [−2.33, 1.39] | −1.64 [−3.77, 0.43] | 0.15 |
| Trips (baskets, count) | −0.024 [−0.081, 0.038] | −0.031 [−0.107, 0.056] | −0.080 [−0.166, 0.014] | 0.02 |
| Campaign coupon value redeemed, any campaign ($) | 0.045 [0.034, 0.060] | 0.024 [0.015, 0.034] | 0.045 [0.033, 0.059] | n/a |
| of which coupons of the first campaign ($) | 0.038 [0.027, 0.051] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | n/a |
| Coupon value redeemed, any source ($) | 0.062 [0.010, 0.120] | 0.058 [−0.001, 0.117] | 0.034 [−0.028, 0.098] | 0.33 |

<!-- /table:panel_main -->

Treated households spent $52.9 a week before the campaign. The approximate minimum detectable effect on weekly spend
at 80% power is $2.77, or 5% of that spend; it is 2.8 times the realized bootstrap standard error, not a design-stage
calculation. Trips fail the planned pre-trend check (p = 0.02) and get no causal reading.

<a id="inframarginal"></a>
**Spend on promoted products.** During the campaign, targeted households spend $10.8 a week on promoted products,
and their estimated difference from controls is −$0.09 (CI −0.70 to 0.56). As a ratio, counterfactual to actual
promoted-product spend is θ = 1.01 (CI 0.95 to 1.07). Under parallel trends, this rules out increases larger than
about 5% of that spend. Three qualifications apply:
- θ is a ratio of spend, not a share of coupon dollars.
- One campaign supplies most of the precision. Stack 11 (campaign 8, Type A, 504 households) holds 80% of the
  treated households' promoted-product spend; without it, θ is 0.95 (CI 0.83 to 1.10) (Section 7).
- For the Type A stacks, promoted products are the campaign's whole pool, while each household received 16 coupons
  from it (Section 3.2). An effect concentrated on those 16 coupons would be diluted in this measure.

<a id="per-dollar"></a>
**Incremental spend per coupon dollar.**

<!-- table:panel_ratio -->

| Ratio of spend difference to coupon value | Estimate | 95% interval | Draws with denominator ≤ 0 |
|---|---|---|---|
| Planned: weekly averages, campaign coupons | 1.1 | [−42, 44] | 0.0% |
| R4: spend winsorized at the 99th percentile | −1.3 | [−40, 36] | 0.0% |
| R5: coupons from any source as denominator | 0.8 | [−68, 48] | 1.1% |
| Post hoc: totals over the campaign instead of weekly averages | −1.4 | [−45, 41] | 0.0% |
| Post hoc: first-campaign coupons only, weekly | 1.3 | [−51, 53] | 0.0% |
| Post hoc: first-campaign coupons only, totals | −1.7 | [−53, 49] | 0.0% |
| Post hoc: shared lines split between redemptions | 1.1 | [−42, 45] | 0.0% |

<!-- /table:panel_ratio -->

The planned ratio, on weekly averages, is 1.1 (CI −42 to 44). On campaign totals (post hoc) it is −1.4 (CI −45 to
41); totals give long campaigns more weight, which is why the sign differs. Neither is informative. The spend
difference has a standard error of $0.99 a week, against $0.045 a week of coupons, so the data cannot tell a
campaign that loses money from one that returns 40 dollars per coupon dollar. The numerator is the retailer's sales
value; the denominator is the face value redeemed, not the retailer's cost.

<a id="persistence"></a>
**Persistence.**

<!-- table:panel_robustness -->

| Total spend ($ per week) | During campaign | Weeks 1–4 after | Weeks 5–8 after | Pre-trend p |
|---|---|---|---|---|
| Planned (main) | 0.05 [−1.75, 2.01] | −1.25 [−3.60, 1.06] | −2.19 [−4.65, 0.43] | 0.61 |
| R1: within prior-spend third | 4.83 [2.27, 7.41] | 3.90 [0.57, 7.10] | 2.91 [−0.68, 6.63] | 0.09 |
| R2: no follow-on campaign | −0.70 [−3.45, 1.91] | −0.20 [−3.94, 3.63] | −2.14 [−6.49, 2.23] | 0.47 |
| R3: never-targeted controls only | 1.24 [−0.68, 3.18] | 0.34 [−2.00, 2.60] | −0.87 [−3.45, 1.70] | 0.80 |

<!-- /table:panel_robustness -->

Under the main specification, total spend in the two later windows differs by −$1.25 and −$2.19 a week, and the
post-minus-during difference is −1.30 (CI −3.64 to 0.78). All three intervals include zero. Those windows are not
clean post-campaign periods, because follow-on campaigns reach many treated households in them. Restricting to the
180 treated households with no follow-on campaign (R2), or using only never-targeted controls (R3), gives estimates
whose intervals also include zero. R1 shows +3.90 (CI 0.57 to 7.10) in weeks 1–4 after, but R1 fails the placebo in
Section 7. The data do not rule out positive persistence.

<a id="panel-heterogeneity"></a>
**By prior spend (planned).**

<!-- table:panel_by_third -->

| Pre-window spend | Treated households | Pre spend ($/week) | Spend, during | Spend, weeks 1–4 after | Spend, weeks 5–8 after | θ | Ratio to coupon value | Starting another campaign (during / 1–4 / 5–8) |
|---|---|---|---|---|---|---|---|---|
| Bottom third | 70 | 5.2 | 0.86 [−1.46, 3.43] | 4.09 [0.56, 7.69] | 1.50 [−2.26, 5.97] | 0.81 [0.61, 1.14] | 120 [−∞, +∞] | 7% / 7% / 23% |
| Middle third | 193 | 16.6 | 8.10 [5.12, 11.05] | 4.73 [1.29, 8.17] | 9.48 [5.59, 13.65] | 0.72 [0.61, 0.85] | 552 [302, 1536] | 13% / 13% / 49% |
| Top third | 686 | 68.0 | 4.32 [0.92, 7.67] | 3.65 [−0.77, 7.97] | 1.21 [−3.56, 6.12] | 0.92 [0.83, 1.02] | 75 [14, 146] | 30% / 45% / 64% |
| Top − bottom |  |  | 3.46 [−0.87, 7.86] | −0.44 [−5.85, 5.19] | −0.29 [−6.48, 5.86] | 0.11 [−0.22, 0.35] | −45 [−∞, +∞] |  |

<!-- /table:panel_by_third -->

<!-- table:panel_by_third_other -->

| Top − bottom third | During campaign | Weeks 1–4 after | Weeks 5–8 after |
|---|---|---|---|
| Spend on promoted products ($) | 0.27 [−1.30, 1.92] | 0.13 [−1.81, 1.96] | 0.76 [−1.28, 2.90] |
| Spend on other products ($) | 3.18 [0.24, 6.39] | −0.57 [−4.82, 3.86] | −1.04 [−5.90, 3.58] |
| Campaign coupon value ($) | 0.051 [0.031, 0.073] | 0.033 [0.021, 0.047] | 0.059 [0.043, 0.077] |
| Coupon value, any source ($) | 0.124 [0.011, 0.248] | 0.072 [−0.089, 0.233] | 0.030 [−0.144, 0.187] |

<!-- /table:panel_by_third_other -->

Within thirds of pre-window spend, the estimates are positive in every third, and the within-third overall estimate
(R1) is $4.83 (CI 2.27 to 7.41), against $0.05 without the split. The split changes the comparison because treated
households are concentrated in the top third (686 of 949), and within a third they still spend more than controls
($68 against $43 a week in the top third; post hoc). The post hoc placebo in Section 7 finds a larger difference
with no campaign at all. These estimates are therefore reported as planned but given no causal reading, and P1 to
P3 cannot be tested by prior spend in this panel. The bottom-third ratio and the top − bottom ratio difference have
unbounded intervals: 15% of draws have a non-positive coupon difference.

<a id="posthoc"></a>
## 7. Post hoc diagnostics (not in the plan)

![Sensitivity and placebo](figures/fig3_sensitivity_and_placebo.png)

**Placebo for the within-third comparison.** The placebo uses only weeks before any campaign: thirds are formed on
weeks −8 to −5, and the "effect" is measured in weeks −4 to −1.

<!-- table:placebo -->

| Placebo: weeks −4..−1 against weeks −8..−5, no campaign yet | Main sample | Sample active in weeks −8..−5 |
|---|---|---|
| Household-stacks | 11,387 | 9,308 |
| No split | −2.49 [−4.83, −0.10] | −0.16 [−2.48, 2.54] |
| Within prior-spend third | 7.38 [4.31, 10.30] | 7.86 [4.72, 10.94] |
| Bottom / middle / top third | 8.96 / 8.94 / 6.71 | 5.71 / 10.98 / 7.09 |

<!-- /table:placebo -->

Within thirds, the placebo is +$7.4 a week (CI 4.3 to 10.3), larger than R1 itself. The main sample requires a
purchase anywhere in weeks −8 to −1, which includes the placebo's outcome weeks. Requiring activity in weeks −8 to −5
instead gives +$7.9 within thirds and −$0.2 (CI −2.5 to 2.5) without the split. The within-third result therefore
does not come from the sample rule, whereas the −$2.5 (CI −4.8 to −0.1) no-split placebo in the main sample partly
does. One explanation is that treated and control households in the same third revert toward different long-run
means. The placebo shows that the comparison is biased; it does not measure the bias in R1.

**Pre-trend sensitivity.**

<!-- table:trend_sensitivity -->

| Assumption about the untreated trend | During campaign | Weeks 1–4 after | Weeks 5–8 after |
|---|---|---|---|
| Planned: common dollar trends, total spend | 0.05 [−1.75, 2.01] | −1.25 [−3.60, 1.06] | −2.19 [−4.65, 0.43] |
| Post hoc: linear pre-trend continues, total spend | 4.31 [0.36, 8.61] | 6.08 [−0.58, 13.57] | 7.51 [−1.22, 16.91] |
| … promoted products | −0.58 [−2.07, 0.81] | −1.60 [−3.96, 0.66] | −1.69 [−4.81, 1.41] |
| … other products | 4.89 [1.69, 8.43] | 7.69 [1.96, 13.38] | 9.20 [1.92, 16.43] |
| Post hoc: common percentage trends, total spend | −1.04 [−4.07, 1.70] | −4.63 [−8.58, −1.35] | −5.53 [−9.55, −1.84] |

<!-- /table:trend_sensitivity -->

The planned joint test does not reject (p = 0.61), yet the total-spend coefficients fall from +3.5 at week −8 to 0
at week −1 (slope −0.59 a week, CI −1.15 to −0.07). The slope and the no-split placebo are linear combinations of the
same pre-period coefficients, so they are not independent checks. If the pre-period slope continued, the
during-campaign difference would be +$4.3 (CI 0.4 to 8.6), almost all of it in products the coupons did not cover
(+$4.9, CI 1.7 to 8.4). Common percentage trends fit the pre-period worse (joint test p = 0.006; placebo −9.9%).
These rows are estimates under different assumptions, not bounds: nothing in the data guarantees that the untreated
trend lies between them.

**Where the precision of θ comes from.**

<!-- table:theta_concentration -->

| Sample | Treated households | θ |
|---|---|---|
| All 12 stacks | 949 | 1.01 [0.95, 1.07] |
| Type A stacks only (11, 15) | 607 | 1.01 [0.95, 1.07] |
| Type B and C stacks only | 342 | 1.04 [0.75, 1.50] |
| Without stack 11 (80% of treated promoted-product spend) | 445 | 0.95 [0.83, 1.10] |
| Without stack 15 (18% of treated promoted-product spend) | 846 | 1.02 [0.96, 1.10] |

<!-- /table:theta_concentration -->

The two Type A stacks hold 98% of the treated households' promoted-product spend. The θ result describes these
broad campaigns, not coupon programs in general.

**Coupon valuation.** Splitting the 47 lines shared by two redemptions, instead of counting them for both, lowers
the mean matched value from $1.22 to $1.18 and leaves the ratio at 1.1.

<a id="scorecard"></a>
## 8. Predictions

The plan's decision rule: a prediction is supported if the 95% CI excludes zero in the predicted direction,
contradicted if it excludes zero in the other direction, and not distinguishable otherwise.

| Prediction | Randomized test | Grocery panel: estimate | Panel: verdict and validity |
|---|---|---|---|
| P1: θ rises with prior spend | θ_spend +0.12 [−0.24, 0.44], θ_conv +0.07 [−0.18, 0.31]: not distinguishable | θ top − bottom +0.11 [−0.22, 0.35] | Not distinguishable; the within-third design fails the placebo |
| P2: return per promotion dollar falls with prior spend | No promotion dollars | −45, interval unbounded | Not distinguishable; the design fails the placebo |
| P3: smaller effect after the promotion | Two-week outcome only | Post − during −1.30 [−3.64, 0.78]; by third, weeks 1–4 after: bottom +4.09 [0.56, 7.69], top +3.65 [−0.77, 7.97] | Not distinguishable overall; the top-third point estimate runs against the prediction but is not distinguishable; the by-third design fails the placebo |
| P4: small spillover to other products | – | Other products +0.13 [−1.32, 1.72], promoted −0.09 [−0.70, 0.56] | Not testable as stated: the plan set no threshold for "small" |

<a id="discussion"></a>
## 9. Discussion

The randomized test answers a narrow question cleanly. For a contact with no described discount, mean spend without
the contact is about half of mean spend with it, and that is the baseline any promotion to these customers has to
beat. At this sample size the test cannot say whether prior spend predicts the ratio, and the two e-mails point in
different directions. That pattern fits the distinction Ascarza (2018) draws between baseline value and
responsiveness, but it is not evidence for it.

The grocery panel shows the limits of observational campaign data in four ways. Promoted-product spend shows no
detectable change under either trend assumption, but that result rests mainly on one broad campaign. Whether total
spend rose depends on an assumption about the untreated trend that the data cannot check. The per-dollar return is
the clearest case of the measurement problem in Lewis and Rao (2015): the coupon outlay is $0.09 per $100 of spend.
To estimate the ratio with a standard error of one, the sample would have to be about 480 times larger. That figure
is a post hoc approximation that holds the coupon difference fixed and treats draws as independent. Finally,
comparisons that condition on recent spend produce a placebo difference larger than the estimate itself.

For a firm deciding whom to give an offer, the design that answers the targeting question is a randomized holdout
within each spend segment, with the cost of each redemption recorded.

<a id="limitations"></a>
## 10. Limitations

- **Source of the data.** Neither dataset comes from an experiment designed or run by the author; both are
  reanalyses of public data.
- **The e-mail test.** The source describes no discount in the e-mails, and outcomes cover only two weeks.
- **One year of panel data.** Pre periods are limited to eight weeks, and campaigns starting after August are
  dropped.
- **Identification in the panel.** Campaign targeting is not random, and the pre-period coefficients trend. The
  total-spend effect is identified only up to an assumption about that trend. Follow-on campaigns overlap the post
  windows.
- **Promoted products.** For Type A campaigns the data list the coupon pool, not the 16 coupons each household
  received, so promoted-product spend is measured over a much broader set of products than any household's coupons
  covered.
- **Coupon costs.** Redemption values are imputed for 55% of the value in the main estimation window. The data do
  not show who bears the manufacturer coupon cost, and mailing and printing costs are not observed.
- **Inference.** The bootstrap takes imputed values and spend thirds as given and does not reflect shocks common to
  a campaign.
- **Scope.** The θ result rests mostly on two broad campaigns. The Complete Journey households are frequent
  shoppers of one retailer, and the Hillstrom retailer is unnamed; neither generalizes directly to other markets or
  to business customers.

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
python3 -I code/c1_figures.py               # figures
python3 -I code/d1_tables.py                # README tables, from results/
python3 -m pytest -q code/tests             # 19 checks
```

Seeds, windows and bootstrap draws are in [`code/config.json`](code/config.json).

The tests check:
- that the closed-form estimator equals the weighted fixed-effects regression, recovers a known effect in synthetic
  data, and resamples a household in two stacks as one unit;
- that the bootstrap is seeded and keeps each randomization arm at its size;
- the coupon valuation rule and its independence from row order;
- the ratio flags, strict JSON in every results file, and complete event weeks;
- the Hillstrom file.

Without the raw data, the tests that need it are skipped. The analysis ran with Python 3.13, pandas 2.2,
statsmodels 0.15, R 4.5.2 and nanoparquet 0.5.1.

| Path | Contents |
|---|---|
| `docs/00_framework.md`, `docs/01_analysis_plan.md` | framework and plan, hashes in `logs/plan_hash.txt` |
| `docs/02_deviations.md` | every difference between plan and execution, and the version 2 revision |
| `code/a0_describe_data.py` | descriptive figures for Section 3 |
| `code/a1_hillstrom.py` | randomized benchmark |
| `code/b1_build_panel.py`, `code/stacked.py`, `code/b2_estimate.py` | panel, estimator, planned estimates |
| `code/b4_posthoc_placebo.py`, `code/b5_posthoc_sensitivity.py` | post hoc diagnostics |
| `code/d1_tables.py`, `results/tables.md` | README tables generated from the results files |
| `results/`, `logs/` | JSON/CSV outputs and run logs |

## References

- Anderson, E. T., and Simester, D. I. (2004). Long-run effects of promotion depth on new versus established
  customers: Three field studies. *Marketing Science*, 23(1), 4–20. [doi:10.1287/mksc.1030.0040](https://doi.org/10.1287/mksc.1030.0040)
- Ascarza, E. (2018). Retention futility: Targeting high-risk customers might be ineffective. *Journal of Marketing
  Research*, 55(1), 80–98. [doi:10.1509/jmr.16.0163](https://doi.org/10.1509/jmr.16.0163)
- Callaway, B., and Sant'Anna, P. H. C. (2021). Difference-in-differences with multiple time periods. *Journal of
  Econometrics*, 225(2), 200–230. [doi:10.1016/j.jeconom.2020.12.001](https://doi.org/10.1016/j.jeconom.2020.12.001)
- Cengiz, D., Dube, A., Lindner, A., and Zipperer, B. (2019). The effect of minimum wages on low-wage jobs.
  *Quarterly Journal of Economics*, 134(3), 1405–1454. [doi:10.1093/qje/qjz014](https://doi.org/10.1093/qje/qjz014)
- Goodman-Bacon, A. (2021). Difference-in-differences with variation in treatment timing. *Journal of
  Econometrics*, 225(2), 254–277. [doi:10.1016/j.jeconom.2021.03.014](https://doi.org/10.1016/j.jeconom.2021.03.014)
- Gordon, B. R., Zettelmeyer, F., Bhargava, N., and Chapsky, D. (2019). A comparison of approaches to advertising
  measurement: Evidence from big field experiments at Facebook. *Marketing Science*, 38(2), 193–225. [doi:10.1287/mksc.2018.1135](https://doi.org/10.1287/mksc.2018.1135)
- Hillstrom, K. (2008). The MineThatData e-mail analytics and data mining challenge. MineThatData blog, 20 March
  2008. [Link](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html)
- Hitsch, G. J., Misra, S., and Zhang, W. W. (2024). Heterogeneous treatment effects and optimal targeting policy
  evaluation. *Quantitative Marketing and Economics*, 22(2), 115–168. [doi:10.1007/s11129-023-09278-5](https://doi.org/10.1007/s11129-023-09278-5)
- Lewis, R. A., and Rao, J. M. (2015). The unfavorable economics of measuring the returns to advertising.
  *Quarterly Journal of Economics*, 130(4), 1941–1973. [doi:10.1093/qje/qjv023](https://doi.org/10.1093/qje/qjv023)
- Lin, W. (2013). Agnostic notes on regression adjustments to experimental data: Reexamining Freedman's critique.
  *Annals of Applied Statistics*, 7(1), 295–318. [doi:10.1214/12-AOAS583](https://doi.org/10.1214/12-AOAS583)
- Pauwels, K., Hanssens, D. M., and Siddarth, S. (2002). The long-term effects of price promotions on category
  incidence, brand choice, and purchase quantity. *Journal of Marketing Research*, 39(4), 421–439. [doi:10.1509/jmkr.39.4.421.19114](https://doi.org/10.1509/jmkr.39.4.421.19114)
- Roth, J., Sant'Anna, P. H. C., Bilinski, A., and Poe, J. (2023). What's trending in difference-in-differences? A
  synthesis of the recent econometrics literature. *Journal of Econometrics*, 235(2), 2218–2244. [doi:10.1016/j.jeconom.2023.03.008](https://doi.org/10.1016/j.jeconom.2023.03.008)
- Sahni, N. S., Zou, D., and Chintagunta, P. K. (2017). Do targeted discount offers serve as advertising? Evidence
  from 70 field experiments. *Management Science*, 63(8), 2688–2705. [doi:10.1287/mnsc.2016.2450](https://doi.org/10.1287/mnsc.2016.2450)
- Sun, L., and Abraham, S. (2021). Estimating dynamic treatment effects in event studies with heterogeneous
  treatment effects. *Journal of Econometrics*, 225(2), 175–199. [doi:10.1016/j.jeconom.2020.09.006](https://doi.org/10.1016/j.jeconom.2020.09.006)
- Wing, C., Freedman, S. M., and Hollingsworth, A. (2024). Stacked difference-in-differences. NBER Working Paper
  32054. [doi:10.3386/w32054](https://doi.org/10.3386/w32054)

## Data terms

The Hillstrom file was posted publicly for an open analytics challenge without a stated licence. The Complete
Journey data originate from 84.51° and are distributed through the CRAN package [`completejourney`](https://cran.r-project.org/package=completejourney) (package licence
CC0). Neither is redistributed here.

## Licence

The code, documentation and figures in this repository are released under the MIT License (see `LICENSE`). The
data are not covered: they belong to their original providers and are not redistributed here (see Data terms above).
