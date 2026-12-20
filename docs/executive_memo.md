# Executive Memo: Swiggy Restaurant Catalog Investment

**Prepared by:** Project Analyst  
**Date:** 20 December 2026

## 1. Objective

Identify cuisines and price tiers generating stronger monthly orders and recommend three cuisines for catalog investment. The analysis uses a synthetic Swiggy restaurant dataset covering eight Tier-1 cities.

## 2. Key Findings

- **Biryani** has the highest average monthly orders per restaurant, at approximately 590.
- **North Indian** has the highest total monthly orders: 97,609 across 192 restaurants.
- **Fast Food** generates 72,194 total monthly orders across 155 restaurants.
- The **Mid price tier** leads with 252,088 total monthly orders and approximately 433 average orders per restaurant.
- Premium restaurants average approximately 325 monthly orders per restaurant.

## 3. Statistical Findings

Welch's t-tests were used to compare average monthly orders.

- **Premium vs Mid:** p ≈ 5.11 × 10⁻¹¹. Reject the null hypothesis. There is statistically significant evidence that the averages differ, with Mid performing better.
- **Pizza vs Mughlai:** p ≈ 0.498. Fail to reject the null hypothesis. There is insufficient evidence that Pizza's average is lower than Mughlai's average in the tested direction.

## 4. Investment Recommendation

The baseline scoring model recommends:

1. Biryani
2. South Indian
3. Mughlai

The model considers average orders, average rating and restaurant count. Higher demand and ratings increase the score, while a higher restaurant count reduces it as a competition proxy.

## 5. Sensitivity Analysis

- **Baseline:** Biryani, South Indian, Mughlai
- **Demand:** Biryani, North Indian, South Indian
- **Quality:** Desserts, Bakery, Biryani
- **Headroom:** Biryani, Mughlai, Bakery

Biryani appears in the top three under all four scenarios, making it the most consistent candidate.

## 6. Risks and Next Steps

The dataset is synthetic; orders do not measure profitability or acquisition cost, and restaurant count is only a proxy for competition. Results are not evidence of causation and depend on the scoring weights.

Prioritise Biryani for further evaluation, consider the other scenario-specific opportunities, validate the findings using actual business data, and run a controlled pilot before making large-scale catalog changes.

## Conclusion

Biryani is the strongest and most consistent candidate in this analysis. The Mid tier also shows stronger order performance than Premium. Validate both findings against real business data before implementation.
