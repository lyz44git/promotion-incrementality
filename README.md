# Promotions as Customer Investments: Incremental and Inframarginal Spend in a Randomized E-mail Test and a Grocery Coupon Panel

## Abstract

A promotion pays for every purchase it touches, including purchases the customer would have made anyway. This
study measures that inframarginal share, the incremental spend a promotion buys, and whether extra spend outlasts
the promotion, in two public datasets. The first is the Hillstrom (2008) test, in which 64,000 customers of a US
retailer were randomly assigned to a men's-merchandise e-mail, a women's-merchandise e-mail or no e-mail. The
second is The Complete Journey (84.51°), a year of grocery transactions for 2,469 households with records of
direct-mail coupon campaigns, analysed with a stacked difference-in-differences design around each household's
first campaign. Campaign targeting is not random. The economics, predictions and specifications were fixed in a
plan, and its hash was recorded before any outcome was estimated.

In the randomized test, an e-mail raises two-week spend by $0.60 per customer (95% CI 0.38 to 0.82), from $0.65 to
$1.25. About half of e-mailed customers' spend would have occurred anyway: 52% of spend (CI 39% to 67%) and 54% of
buyers (CI 44% to 65%). The share rises from 46% in the bottom third of prior-year spend to 57% in the top third,
but the difference is not distinguishable from zero. In the grocery panel, 10% of targeted households redeem a
campaign coupon, worth $0.29 per targeted household over the campaign. Spend on the promoted products does not
rise: the inframarginal share is 1.01 (CI 0.95 to 1.07). Total spend changes by +$0.05 per week (CI −1.75 to
+2.01), so incremental spend per coupon dollar (1.1, CI −42 to 44) is not informative. Spend is not higher after
the campaign ends. A post hoc placebo shows that comparisons within prior-spend groups produce a $7 weekly
"effect" before any campaign, so heterogeneity by prior spend is not identified in the panel.

<a id="question"></a>
## 1. Motivation and related work

Firms spend on promotions, credits and targeted offers to grow adoption and spend. The return on such a customer
investment depends on two quantities that redemption data do not reveal: how much of the redeemed value went to
purchases that would have happened anyway, and whether the purchases it did cause are borrowed from later weeks or
add to them. Field evidence on both is mixed. Anderson and Simester (2004) found in catalog experiments that deeper
discounts raised later purchases by new customers but lowered them for established customers. Pauwels, Hanssens and
Siddarth (2002) found that price promotions rarely leave permanent effects on category incidence, brand choice or
quantity. Sahni, Zou and Chintagunta (2017) found that targeted discount offers raise spending beyond the redeemed
offers, an effect closer to advertising than to a price cut.

Two measurement problems run through this literature. Effects are small relative to the variation in individual
spend, so even large randomized samples estimate them imprecisely (Lewis and Rao, 2015). Without randomization,
targeted customers differ from the rest, and observational estimates can be far from experimental ones (Gordon,
Zettelmeyer, Bhargava and Chapsky, 2019). Targeting adds a third: the customers with the highest baseline value are
not necessarily those most moved by an intervention (Ascarza, 2018; Hitsch, Misra and Zhang, 2024). This study pairs
a randomized benchmark with an observational panel to show what each design can and cannot answer about these
quantities.

For the panel, the design follows the staggered-adoption literature. Two-way fixed-effects regressions with
staggered timing compare later-treated with earlier-treated units and can be biased under heterogeneous effects
(Goodman-Bacon, 2021; Callaway and Sant'Anna, 2021; Sun and Abraham, 2021; see Roth, Sant'Anna, Bilinski and Poe,
2023, for a review). Stacked designs avoid those comparisons by building one clean comparison per adoption date
(Cengiz, Dube, Lindner and Zipperer, 2019); Wing, Freedman and Hollingsworth (2024) give the weights under which the
stacked regression estimates a well-defined average effect.

<a id="framework"></a>
## 2. Framework and predictions

The firm chooses whom to target and how deep the offer is. Its cost is paid on every redeemed purchase. For a
targeted customer, the value of the offer is the margin on incremental spend during and after the promotion minus
the promotion dollars redeemed. A customer buys if baseline utility plus the offer's value clears a threshold:
customers above it without the offer are inframarginal and receive a transfer; customers just below it are
marginal and change what they buy. Heavy buyers redeem often but are more likely to be inframarginal; light buyers
redeem rarely but a larger share of what they buy with the offer is new. Extra spend can persist (habit, learning)
or be borrowed from later weeks (stockpiling).

Estimands: incremental spend per promotion dollar (break-even on gross margin m requires more than 1/m, for
example 4 at m = 25%); the inframarginal share θ, the share of promoted spend that would have occurred without the
offer; persistence, the effect after the offer ends; and each of these by prior spend.

Predictions, written before any data were opened ([`docs/00_framework.md`](docs/00_framework.md)):
**P1** θ rises with prior spend. **P2** incremental spend per promotion dollar falls with prior spend. **P3** the
post-promotion effect is smaller than the in-window effect, non-negative for light buyers and zero or negative for
heavy buyers. **P4** spillovers to non-promoted products are small relative to the effect on promoted products.

<a id="data"></a>
## 3. Data

**A. Hillstrom (2008) e-mail test.** 64,000 customers who purchased in the previous twelve months, randomly split
into thirds: men's-merchandise e-mail (21,307), women's-merchandise e-mail (21,387), no e-mail (21,306). Outcomes
cover the two weeks after the e-mail: website visit, conversion and dollars spent. Pre-treatment covariates include
prior-year spend, recency, merchandise and channel history. The test was run by the retailer and released by
Kevin Hillstrom for an open analytics challenge; the arm-level averages are widely reported and were known in
rough terms before the plan was written. No e-mail carried a stated discount, so this part identifies θ but not a
per-dollar return.

**B. The Complete Journey (84.51°).** All in-store purchases of 2,469 frequent-shopper households from 1 January
to 31 December 2017 (1,469,307 transaction lines), with 27 direct-mail campaigns (6,589 household-campaign
receipts; 1,559 households targeted at least once, 910 never), the products each campaign's coupons cover, and
2,102 coupon redemptions. Campaigns are of three types: Type A coupons cover 17,000 to 36,000 products, most of the
store; Type B and C coupons cover a few hundred. Targeting was decided by the retailer and is not random. The
redemption records carry no dollar value; 54% of redemptions match a same-day transaction line on a covered product
with a coupon discount (mean $1.22), and the rest are valued at their campaign's mean.

Download instructions, checksums and terms are in [`data/README.md`](data/README.md). Neither dataset is
redistributed here.

<a id="design"></a>
## 4. Design

The plan ([`docs/01_analysis_plan.md`](docs/01_analysis_plan.md)) was written after structural checks of variable
meanings, coverage and linkage ([`code/s01_verify_structure.py`](code/s01_verify_structure.py)) and before any
outcome was compared across promoted and non-promoted customers. Its SHA-256 was recorded in
[`logs/plan_hash.txt`](logs/plan_hash.txt) before the first estimation run. All planned analyses are reported. Three
analyses added after seeing the results are labelled post hoc (Section 7).

**Randomized part.** Differences in means with HC2 standard errors; θ_spend = mean spend(control) / mean spend(e-mail)
and θ_conv = conversion(control) / conversion(e-mail), with 95% percentile intervals from 2,000 arm-stratified
bootstrap draws. Heterogeneity uses thirds of prior-year spend (cut points $91 and $255). A joint balance test of all
covariates gives p = 0.89 (multinomial logit), and no single covariate differs across arms at p < 0.2.
Covariate-adjusted estimates (Lin, 2013) differ from the unadjusted ones by less than $0.003.

**Panel part.** A household's event is the start of its first campaign. Each stack contains the households first
targeted on one date and, as controls, households never targeted in 2017 or not targeted until after the stack's
window ends. Windows in 7-day bins: 8 weeks before, the campaign weeks (5 to 9, by campaign length), and two 4-week
windows after it ends. Stacks whose window falls outside 2017 are dropped, which keeps 12 stacks with first
campaigns from March to August 2017: 949 treated households and 714 to 933 controls per stack (1,157 distinct
control households). Both groups must have purchased in the pre window. Estimates are stacked
difference-in-differences with household-by-stack and stack-by-period fixed effects and the Wing, Freedman and
Hollingsworth (2024) weights, computed in closed form (equal to the weighted regression to 1e-8 in the tests).
Inference uses a household cluster bootstrap with 999 draws. The planned validity check is a joint Wald test of the
seven pre-period event-study coefficients; with p < 0.05, no causal reading would be given.

<a id="randomized"></a>
## 5. Results: randomized e-mail test

| | Any e-mail | Men's e-mail | Women's e-mail |
|---|---|---|---|
| Spend per customer, e-mail / control ($, 2 weeks) | 1.25 / 0.65 | 1.42 / 0.65 | 1.08 / 0.65 |
| Incremental spend ($) | 0.60 [0.38, 0.82] | 0.77 [0.49, 1.05] | 0.42 [0.17, 0.68] |
| Conversion, e-mail / control | 1.07% / 0.57% | 1.25% / 0.57% | 0.88% / 0.57% |
| Inframarginal share of spend, θ_spend | 0.52 [0.39, 0.67] | 0.46 [0.34, 0.61] | 0.61 [0.45, 0.82] |
| Inframarginal share of buyers, θ_conv | 0.54 [0.44, 0.65] | 0.46 [0.37, 0.56] | 0.65 [0.52, 0.82] |

Roughly half of what e-mailed customers spent in the two weeks would have been spent without the e-mail. Had the
e-mail carried a discount on any purchase, about half of the discount dollars would have gone to those purchases,
under the framework's assumption that marginal and inframarginal purchases are equally likely to use it.

<a id="randomized-heterogeneity"></a>
![Randomized test by prior spend](figures/fig1_randomized_by_prior_spend.png)

| Prior-year spend | Incremental spend, any e-mail ($) | θ_spend | θ_conv |
|---|---|---|---|
| Bottom third (≤ $91) | 0.60 [0.23, 0.97] | 0.46 [0.25, 0.76] | 0.49 [0.32, 0.71] |
| Middle third | 0.49 [0.16, 0.81] | 0.51 [0.30, 0.82] | 0.53 [0.35, 0.78] |
| Top third (> $255) | 0.70 [0.26, 1.15] | 0.57 [0.37, 0.82] | 0.57 [0.41, 0.74] |
| Top − bottom | 0.10 [−0.48, 0.68] | 0.12 [−0.24, 0.45] | 0.07 [−0.19, 0.32] |

The point estimates of θ rise with prior spend, as P1 predicts, but the difference between the top and bottom
thirds is not distinguishable from zero. The pattern differs by e-mail: for the women's e-mail θ_spend rises from
0.44 to 0.73 (difference 0.29, CI −0.15 to 0.74); for the men's e-mail it is flat (0.48, 0.42, 0.47), while the
dollar effect rises from $0.56 to $1.05 (difference 0.49, CI −0.25 to 1.24) because heavy buyers spend more in
both arms. In point estimates, heavy buyers return more incremental dollars per contact without being less
inframarginal, but neither difference is statistically distinguishable.

<a id="panel"></a>
## 6. Results: grocery coupon campaigns

**Scale of the investment.** Over its first campaign, a targeted household spends $329 on average and redeems
$0.29 of campaign coupons (CI 0.22 to 0.38), about 0.09% of its spend; 10% of targeted households redeem any
campaign coupon. A quarter start another campaign while the first is running, 36% in the four weeks after it and
58% in the four weeks after that.

![Event study](figures/fig2_event_study.png)

| Outcome (per week, $) | During campaign | Weeks 1–4 after | Weeks 5–8 after | Pre-trend p |
|---|---|---|---|---|
| Total spend | 0.05 [−1.75, 2.01] | −1.25 [−3.60, 1.06] | −2.19 [−4.65, 0.43] | 0.61 |
| Spend on promoted products | −0.09 [−0.70, 0.56] | −0.74 [−1.55, 0.01] | −0.55 [−1.28, 0.29] | 0.18 |
| Spend on other products | 0.13 [−1.32, 1.72] | −0.50 [−2.33, 1.39] | −1.64 [−3.77, 0.43] | 0.15 |
| Trips (baskets) | −0.02 [−0.08, 0.04] | −0.03 [−0.11, 0.06] | −0.08 [−0.17, 0.01] | 0.02 |
| Campaign coupon value redeemed | 0.045 [0.034, 0.060] | 0.024 [0.015, 0.034] | 0.045 [0.033, 0.059] | – |
| Coupon value redeemed, any source | 0.06 [0.01, 0.12] | 0.06 [−0.00, 0.12] | 0.03 [−0.03, 0.10] | 0.33 |

Treated households spent $52.9 a week before the campaign; the minimum detectable effect on weekly spend at 80%
power is $2.8 (5%). Trips fail the planned pre-trend check (p = 0.02) and are not given a causal reading.

<a id="inframarginal"></a>
**Inframarginal share.** Targeted households spend $10.8 a week on the promoted products during the campaign, and
the estimated effect on that spend is −$0.09. The inframarginal share is θ = 1.01 (CI 0.95 to 1.07): at least 95%
of promoted-product spend, and on the framework's assumption at least 95% of coupon dollars, went to purchases
households would have made anyway.

<a id="per-dollar"></a>
**Incremental spend per coupon dollar.** The ratio of the total-spend effect to campaign coupon value is 1.1 (CI
−42 to 44). The coupon outlay per household is so small relative to the noise in weekly spend that the data cannot
distinguish a campaign that loses money from one that returns 40 dollars per coupon dollar. Winsorizing spend
(R4: −1.3, CI −40 to 36) or using coupon value from any source as the denominator (R5: 0.8, CI −68 to 48) does not
change this.

<a id="persistence"></a>
**Persistence.** Spend after the campaign is not higher: −$1.25 and −$2.19 a week in the two later windows, with
intervals that include zero. The post-minus-during difference is −1.30 (CI −3.64 to 0.78). Restricting the treated
group to the 180 households with no follow-on campaign (R2) gives −0.70, −0.20 and −2.14; using only never-targeted
controls (R3) gives +1.24, +0.34 and −0.87, all with intervals that include zero.

<a id="panel-heterogeneity"></a>
**By prior spend (planned).** Within thirds of pre-window spend, the estimates are positive in every third
(during-campaign effects of $0.86, $8.10 and $4.32 a week), and the within-third overall estimate (R1) is $4.83
(CI 2.27 to 7.41), against $0.05 without the split. Treated households are concentrated in the top third (686 of
949) and spend more than controls in the same third ($68 against $43 a week in the top third). The post hoc
placebo below shows that this comparison produces a positive "effect" without any campaign, so these estimates are
not causal and P1 to P3 cannot be tested by prior spend in this panel.

<a id="posthoc"></a>
## 7. Post hoc diagnostics (not in the plan)

![Sensitivity and placebo](figures/fig3_sensitivity_and_placebo.png)

**Placebo for the within-third comparison.** Using only weeks before any campaign, thirds are formed on weeks −8
to −5 and the "effect" is measured in weeks −4 to −1. Within thirds, the placebo is +$7.4 a week (CI 4.3 to 10.3),
larger than R1 itself. Treated and control households in the same third revert to different long-run means, so
the within-third design builds in a positive bias. The same placebo without the split is −$2.5 (CI −4.8 to −0.1).

**Pre-trend sensitivity.** The planned joint test does not reject (p = 0.61), but the total-spend coefficients fall
from +3.5 at week −8 to 0 at week −1 (slope −0.59 a week, CI −1.15 to −0.07). Extrapolating that line gives
during-campaign and later effects of +$4.3 (CI 0.4 to 8.6), +$6.1 (CI −0.6 to 13.6) and +$7.5 (CI −1.2 to 16.9).
For promoted products the pre-period slope is flat (0.07) and the extrapolated effect stays near zero (−0.58, CI
−2.07 to 0.81). Common percentage trends instead of common dollar trends fit the pre-period worse (joint test p =
0.006; placebo −9.9%). The total-spend effect therefore lies between about zero, if the pre-campaign dip was
transitory, and about +$4 a week, if it would have continued; the data do not separate the two. Any positive
effect would come from products the coupons did not cover.

**By campaign type.** θ is 1.01 (CI 0.95 to 1.07) for the two Type A stacks (607 households; promoted products are
37% of their spend) and 1.04 (CI 0.75 to 1.50) for the ten Type B and C stacks (342 households; promoted products
are under 1% of their spend). The tight interval comes from the broad Type A coupons.

<a id="scorecard"></a>
## 8. Predictions

| Prediction | Randomized test | Grocery panel |
|---|---|---|
| P1: θ rises with prior spend | Not distinguishable: +0.12 [−0.24, 0.45] (spend), +0.07 [−0.19, 0.32] (buyers) | Not identified (within-third design fails the placebo) |
| P2: return per promotion dollar falls with prior spend | No promotion dollars | Not identified; ratio intervals unbounded |
| P3: smaller effect after the promotion | Not observed (two-week outcome) | Not distinguishable: post − during −1.30 [−3.64, 0.78]; no evidence of persistence |
| P4: small spillover to other products | – | Not supported as stated: neither effect differs from zero; under the extrapolated trend, any gain is outside the promoted products |

<a id="discussion"></a>
## 9. Discussion

The two designs answer different parts of the question. The randomized test measures the inframarginal share
cleanly: about half of the spend of contacted customers would have happened anyway, a level close to the share of
buyers. It does not show the rise in inframarginality with prior spend that the framework predicts at a detectable
size. The point estimates rise for the women's e-mail and are flat for the men's, where heavy buyers instead show
the largest dollar effect per contact. Prior spend, the usual targeting variable, is thus a weak guide to the share
of an offer that is wasted, in line with the distinction between baseline value and responsiveness drawn by
Ascarza (2018).

The grocery panel adds what the test lacks, coupon dollars and a post period, but its answers are bounded by the
design. Coupons in these campaigns are a small transfer, and nearly all of it was paid on purchases made anyway.
Whether the mailing raised total spend depends on an untestable assumption about the pre-campaign trend; under
either reading, promoted-product spend did not move, so any effect worked through the mailer rather than through
the coupon price, consistent with the advertising-like channel in Sahni, Zou and Chintagunta (2017). No
specification shows higher spend after the campaign, in line with Pauwels, Hanssens and Siddarth (2002). The
per-dollar return is the clearest case of the measurement problem in Lewis and Rao (2015): with a coupon outlay of
$0.09 per $100 of spend, the sample would have to be several hundred times larger to estimate the return per
coupon dollar with a standard error of one.

For a firm deciding whom to give an offer, two points follow. First, an inframarginal share near one half under
randomization, and near one for coupons on products households already buy, is the first-order cost of an
untargeted offer. Second, comparisons that condition on recent spend, the natural way to segment customers, can
manufacture an effect: here the placebo is larger than the estimate. A randomized holdout within each spend segment
is the design that answers the targeting question.

<a id="limitations"></a>
## 10. Limitations

Neither dataset comes from an experiment designed or run by the author; both are reanalyses of public data. The
e-mails carried no stated discount and outcomes cover only two weeks. The panel covers one year, which limits pre
periods to eight weeks and drops campaigns starting after August. Campaign targeting is not random, the pre-trend
is not flat, and the total-spend effect is identified only up to an assumption about that trend. Redemption values
are imputed for 46% of redemptions; mailing and printing costs are not observed, so the per-dollar ratio counts
coupon value only. The Complete Journey households are frequent shoppers of one retailer, and the Hillstrom
retailer is unnamed, so neither generalizes directly to other markets or to business customers.

<a id="reproduction"></a>
## 11. Reproduction

```bash
pip install -r requirements.txt
# download the data as described in data/README.md (raw files go in data/raw/)
Rscript --vanilla code/s00_convert.R        # Complete Journey .rda/.rds -> parquet
python3 -I code/s01_verify_structure.py     # structural checks run before the plan
python3 -I code/a1_hillstrom.py             # Section 5
python3 -I code/b1_build_panel.py           # stacked panel
python3 -I code/b2_estimate.py              # Section 6
python3 -I code/b4_posthoc_placebo.py       # Section 7, post hoc
python3 -I code/b5_posthoc_sensitivity.py   # Section 7, post hoc
python3 -I code/c1_figures.py               # figures
python3 -m pytest -q code/tests             # 6 checks
```

Seeds, windows and bootstrap draws are in [`code/config.json`](code/config.json). The tests check that the closed-form
estimator equals the weighted fixed-effects regression, that it recovers a known effect in synthetic data, that the
bootstrap is seeded, that grouped and separate runs agree, that controls carry no campaign coupons, and the
Hillstrom file. The analysis ran with Python 3.13, pandas 2.2, statsmodels 0.15, R 4.5.2 and nanoparquet 0.5.1.

| Path | Contents |
|---|---|
| `docs/00_framework.md`, `docs/01_analysis_plan.md` | framework and plan, hashes in `logs/plan_hash.txt` |
| `code/a1_hillstrom.py` | randomized benchmark |
| `code/b1_build_panel.py`, `code/stacked.py`, `code/b2_estimate.py` | panel, estimator, planned estimates |
| `code/b4_posthoc_placebo.py`, `code/b5_posthoc_sensitivity.py` | post hoc diagnostics |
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
