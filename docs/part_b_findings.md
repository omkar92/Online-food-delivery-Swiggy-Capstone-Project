# Part B – Business Diagnosis Findings

## 1. Objective

The objective of Part B is to understand how restaurant cuisines and price tiers perform based on monthly orders, and to test two business hypotheses using Welch's two-sample t-test.

## 2. Cuisine Performance

The cuisine analysis compares restaurant count, total monthly orders, average monthly orders per restaurant, average rating and average price for two.

Key findings:

- North Indian generated the highest total monthly orders, with 97,609 orders across 192 restaurants.
- Biryani recorded the highest average monthly orders per restaurant, at approximately 590.
- Fast Food generated 72,194 total monthly orders across 155 restaurants.

## 3. Price-Tier Performance

The price-tier analysis compares Budget, Mid, Premium and Luxe restaurants.

| Price Tier | Restaurants | Total Monthly Orders | Average Monthly Orders |
|---|---:|---:|---:|
| Budget | 427 | 154,358 | 361.49 |
| Mid | 582 | 252,088 | 433.14 |
| Premium | 203 | 66,050 | 325.37 |
| Luxe | 45 | 7,759 | 172.42 |

The Mid tier generated the highest total and average monthly orders.

## 4. Hypothesis Testing

### Test 1: Premium vs Mid

**Null hypothesis (H0):** Premium restaurants have average monthly orders greater than or equal to Mid restaurants.

**Alternative hypothesis (H1):** Premium restaurants have lower average monthly orders than Mid restaurants.

Results:

- Premium average: 325.3695
- Mid average: 433.1409
- t-statistic: -6.6342
- p-value: approximately 5.11e-11

**Decision:** Reject the null hypothesis at the 5% significance level.

**Interpretation:** There is statistically significant evidence that Premium restaurants have lower average monthly orders than Mid restaurants.

### Test 2: Pizza vs Mughlai

**Null hypothesis (H0):** Pizza restaurants have average monthly orders greater than or equal to Mughlai restaurants.

**Alternative hypothesis (H1):** Pizza restaurants have lower average monthly orders than Mughlai restaurants.

Results:

- Pizza average: 332.1134
- Mughlai average: 332.2267
- t-statistic: -0.0053
- p-value: 0.4979

**Decision:** Fail to reject the null hypothesis at the 5% significance level.

**Interpretation:** There is insufficient statistical evidence to conclude that Pizza restaurants have lower average monthly orders than Mughlai restaurants.

## 5. Business Recommendations

1. Investigate opportunities in the Mid price tier because it currently shows stronger order performance.
2. Consider Biryani for further catalog investment because of its strong average orders per restaurant.
3. Avoid making decisions based only on total orders; also consider restaurant count and average orders per restaurant.
4. Use additional business measures such as revenue, profitability and customer retention before implementing catalog changes.

## 6. Conclusion

The analysis shows that North Indian leads in total monthly orders, while Biryani leads in average monthly orders per restaurant. The Mid price tier performs better than the Premium tier in average monthly orders.

The Pizza and Mughlai comparison does not provide sufficient statistical evidence of a difference in the tested direction.

These findings provide the business diagnosis needed for the investment scoring and sensitivity analysis in Part C.
