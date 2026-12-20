# Executive Memo: Swiggy Restaurant Catalog Investment

## 1. Objective

The objective of this analysis is to identify which cuisines and price tiers generate stronger monthly orders and recommend three cuisines that deserve more catalog investment.

The analysis uses a synthetic Swiggy restaurant dataset covering eight Tier-1 cities.

## 2. Key Findings

- **Biryani** has the highest average monthly orders per restaurant among the cuisines analysed, at approximately 590.
- North Indian has the highest total monthly orders, with 97,609 orders across 192 restaurants.
- Fast Food generated 72,194 total monthly orders across 155 restaurants.
- The Mid price tier generated the highest total monthly orders (252,088) and the highest average monthly orders per restaurant (433).
- The Premium tier had significantly lower average monthly orders than the Mid tier.

## 3. Statistical Findings

A Welch's t-test was conducted to compare average monthly orders:

**Premium vs Mid price tier**
- Premium average: approximately 325 orders.
- Mid average: approximately 433 orders.
- p-value: approximately 5.11e-11.
- Decision: Reject the null hypothesis. There is statistically significant evidence that average monthly orders differ, with the Mid tier performing better.

**Pizza vs Mughlai**
- Pizza average: approximately 332 orders.
- Mughlai average: approximately 332 orders.
- p-value: approximately 0.498.
- Decision: Fail to reject the null hypothesis. There is insufficient evidence of a difference in average monthly orders.

## 4. Investment Recommendation

The baseline scoring model recommends:

1. Biryani
2. South Indian
3. Mughlai

The scoring model considers average monthly orders, average rating and the number of restaurants. Higher demand and ratings increase the score, while higher restaurant count reduces it to account for competition.

## 5. Sensitivity Analysis

The top-three rankings were tested under four scenarios:

- **Baseline:** Biryani, South Indian, Mughlai.
- **Demand:** Biryani, North Indian, South Indian.
- **Quality:** Desserts, Bakery, Biryani.
- **Headroom:** Biryani, Mughlai, Bakery.

Biryani appears in the top three under all four scenarios. This makes it the most consistent investment candidate.

## 6. Risks and Limitations

- The dataset is synthetic and may not represent actual Swiggy business performance.
- Monthly orders do not directly measure profitability or customer acquisition cost.
- Restaurant count is used as a proxy for competition; it does not measure competitor strength.
- Statistical results show differences in the analysed sample, not necessarily causal relationships.
- The scoring model depends on the selected weights and available metrics.

## 7. Recommended Next Steps

1. Prioritise Biryani for further catalog investment.
2. Consider South Indian and Mughlai under the baseline scenario.
3. Test North Indian, Desserts and Bakery as alternative opportunities depending on business priorities.
4. Validate the recommendations using actual order, revenue, margin and customer-retention data.
5. Run a controlled pilot before making large-scale catalog changes.

## 8. Final Conclusion

Biryani is the strongest and most consistent cuisine investment candidate in this analysis. The Mid price tier currently shows stronger order performance than the Premium tier. These findings provide a useful starting point for catalog decisions, but the recommendations should be validated using real business data before implementation.
