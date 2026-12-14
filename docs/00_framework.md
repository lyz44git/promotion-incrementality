# Framework (written 2026-12-13, before any dataset was opened)

This file fixes the economics before data are chosen. The data-specific design (sample, windows,
specifications) is fixed in `01_analysis_plan.md` after the dataset's contents are verified and before any
outcome is estimated.

## Who decides, options, trade-offs

**Firm.** Chooses (a) whom to target, a set T of customers, and (b) the depth d of the offer (dollars off per
redemption, or a credit). Its cost is paid on every redeemed purchase, including purchases the customer would have
made anyway. For customer i over the promotion window and a post window of K periods:

  value_i = m · [Y_i(1) − Y_i(0)]  +  m · Σ_k δ^k [Y_{i,k}(1) − Y_{i,k}(0)]  −  C_i(d)

with m the gross margin, Y spend, C_i the promotion dollars redeemed by i, and k indexing post-promotion periods.

Trade-offs:
1. *Whom to target.* Heavy buyers redeem often, so C_i is large, but much of what they buy would have been bought
   anyway. Light or lapsed buyers redeem rarely, but a larger share of what they buy with the offer is new.
2. *Depth.* A deeper offer converts more marginal customers but raises the transfer on every inframarginal
   purchase.
3. *Persistence vs. pull-forward.* Extra spend may persist after the offer ends (habit, learning a store or
   product, switching costs), or it may be borrowed from later weeks (stockpiling, timing), which shows up as a
   post-promotion dip.

**Customer.** Buys a promoted item (or makes a trip) if u_i + α·d ≥ c. Customers with u_i ≥ c buy anyway and are
*inframarginal*: the offer is a pure transfer to them. Customers with c − α·d ≤ u_i < c are *marginal*: the offer
changes what they do. Customers below c − α·d do not respond.

## Estimands

- **Incremental spend per promotion dollar:** ATT on spend in the promotion window ÷ mean promotion dollars
  redeemed per targeted customer in that window. Break-even on gross margin needs this ratio to exceed 1/m.
- **Inframarginal share:** the share of targeted customers' spend on the promoted items in the window that would
  have happened without the offer, 1 − ATT(promoted-item spend) / E[promoted-item spend | targeted, window].
  Read as the share of promotion dollars paid on purchases that would have occurred anyway under the assumption
  that redemption is equally likely on marginal and inframarginal purchases (stated, not tested).
- **Persistence:** ATT on spend in fixed windows after the promotion ends.
- **Heterogeneity:** all of the above by prior-spend group, measured before the promotion.

## Predictions (written before data)

- **P1.** The inframarginal share rises with prior spend.
- **P2.** Incremental spend per promotion dollar falls with prior spend.
- **P3.** The post-promotion effect is smaller than the in-window effect. Following Anderson and Simester (2004),
  it is non-negative for light buyers and zero or negative (pull-forward) for heavy buyers.
- **P4.** Spillovers to non-promoted items are small relative to the effect on promoted items.

Results that contradict a prediction are reported as such.

## Identification (choice depends on the data found)

- *Preferred:* random assignment of the offer. Then ATT = difference in means, and the inframarginal share is
  identified from the control group's spend on the same items.
- *Fallback:* a retail panel with campaign receipt and coupon redemption records. Targeting is not random. Design:
  stacked event study around a household's first campaign, with controls that have not yet received a campaign
  through the end of the event window, household and calendar-week fixed effects within each stack, and pre-period
  coefficients reported as the main check. The key threat is targeting on spend trends (for example win-back
  offers after a dip, which mean reversion would make look effective).
