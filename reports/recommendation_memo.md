# Customer Retention Strategy — Recommendation Memo

**To:** Marketing & Customer Retention Leadership
**From:** Data Analytics
**Re:** RFM segmentation findings and prioritized retention actions
**Data:** 797,815 transactions, 5,878 customers, Dec 2009–Dec 2011, UK-based online retailer

## Summary

Revenue is highly concentrated: **25% of customers (Champions) generate 69% of total revenue** (£12.0M of £17.4M). Meanwhile, **26% of customers (Lost) generate under 4% of revenue** and are not worth active retention spend. The highest-ROI opportunity is a segment in between: **At-Risk customers, whose average lifetime value (£3,090) is higher than Loyal customers (£2,597)** — these are high-value buyers who have simply gone quiet.

## Segment Breakdown

| Segment | Customers | % of Base | Avg LTV | % of Revenue |
|---|---|---|---|---|
| Champions | 1,482 | 25.2% | £8,113.58 | 69.2% |
| At Risk | 353 | 6.0% | £3,089.79 | 6.3% |
| Loyal | 782 | 13.3% | £2,596.84 | 11.7% |
| New/Promising | 882 | 15.0% | £988.19 | 5.0% |
| Needs Attention | 856 | 14.6% | £821.31 | 4.0% |
| Lost | 1,523 | 25.9% | £429.70 | 3.8% |

## Recommendations, Prioritized

**1. Win back At-Risk customers first (highest ROI).** These 353 customers already proved high willingness to spend (£3,090 avg) — they haven't churned by preference, they've gone dormant. A targeted win-back email/discount campaign here has a materially better expected return than acquiring new customers, since the buying behavior is already proven. Estimated addressable revenue at stake: £1.09M.

**2. Protect Champions with a retention program, not a discount.** This group already buys frequently and recently — the risk is complacency, not price sensitivity. A loyalty/early-access program protects 69% of revenue at low cost.

**3. Don't spend retention budget on Lost customers.** At £430 average LTV and long recency, the cost of win-back campaigns will likely exceed expected returns. Redirect that budget to acquisition or the At-Risk segment instead.

**4. Geographic concentration risk.** 82.8% of revenue comes from the UK alone; Ireland and Netherlands are distant seconds (3.5%, 3.2%). Diversifying into 1-2 additional EU markets reduces single-market dependency.

**5. Investigate high-cancellation SKUs.** Several products (e.g., Cherry Lights variants) show 32-63% cancellation rates — well above the general average — suggesting a listing accuracy or quality issue worth a product-team follow-up, not just a sales metric.

## Method Note
Segmentation via RFM (Recency, Frequency, Monetary) analysis, quintile-scored, computed in SQL/Python and cross-validated against a second independent SQL query using fixed business-rule thresholds. Full methodology and code: see repository README.
