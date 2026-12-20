# Swiggy Catalog Investment Advisor – Grounding Pack

## 1. Dataset Overview

- The project uses a synthetic Swiggy restaurant dataset.
- Raw dataset contained 1,665 rows.
- After removing exact duplicates, 1,620 rows remained.
- The final Tier-1 analysis contains 1,257 restaurants.
- Eight Tier-1 cities are included in the analysis.
- Total monthly orders across the final dataset: 480,255.

## 2. Verified Business Facts

1. North Indian has the highest total monthly orders: 97,609.
2. Fast Food has the second-highest total monthly orders: 72,194.
3. Biryani has 68,481 total monthly orders.
4. Biryani has the highest average monthly orders per restaurant: approximately 590.35.
5. Mid-price restaurants generate the highest total monthly orders: 252,088.
6. Mid-price restaurants have the highest average monthly orders: approximately 433.14.
7. Premium restaurants average approximately 325.37 monthly orders, compared with 433.14 for Mid restaurants.
8. Desserts has the highest average rating among the visible cuisine results: approximately 4.52.
9. Biryani has the highest baseline investment score: approximately 0.8050.
10. Biryani appears in the top three under all four investment scoring scenarios.

## 3. Statistical Findings

### Premium vs Mid

- Premium average monthly orders: 325.3695.
- Mid average monthly orders: 433.1409.
- P-value: approximately 5.11 × 10⁻¹¹.
- Decision: Reject the null hypothesis.
- Interpretation: There is statistically significant evidence that Premium restaurants have lower average monthly orders than Mid restaurants.

### Pizza vs Mughlai

- Pizza average monthly orders: 332.1134.
- Mughlai average monthly orders: 332.2267.
- P-value: approximately 0.4979.
- Decision: Fail to reject the null hypothesis.
- Interpretation: There is insufficient statistical evidence that Pizza restaurants have lower average monthly orders than Mughlai restaurants.

## 4. Investment Scoring Rules

The baseline investment formula is:

Score = 0.50 × Z-orders + 0.30 × Z-rating − 0.20 × Z-restaurants

Alternative scenarios:

| Scenario | Orders | Rating | Restaurants |
|---|---:|---:|---:|
| Baseline | 0.50 | 0.30 | -0.20 |
| Demand | 0.70 | 0.20 | -0.10 |
| Quality | 0.30 | 0.50 | -0.20 |
| Headroom | 0.40 | 0.20 | -0.40 |

### Top-three recommendations

- Baseline: Biryani, South Indian, Mughlai.
- Demand: Biryani, North Indian, South Indian.
- Quality: Desserts, Bakery, Biryani.
- Headroom: Biryani, Mughlai, Bakery.

Biryani is the only cuisine appearing in the top three across all four models.

## 5. Decision Guidelines

1. Consider average monthly orders, customer ratings and restaurant count together.
2. Do not select cuisines based only on total monthly orders.
3. Use the baseline model as the primary ranking and alternative scenarios to test recommendation stability.
4. Prioritise recommendations that remain strong across multiple scoring scenarios.
5. Treat investment scores as decision-support measures, not guaranteed business outcomes.

## 6. Privacy and Safety Guardrails

1. Never expose personally identifiable information such as customer names, phone numbers or addresses.
2. Use aggregated restaurant and cuisine-level data for analysis.
3. Do not invent missing statistics, rankings or business findings.
4. Clearly identify the dataset as synthetic.
5. Do not claim that statistical association proves causation.
6. A human category manager must make the final investment decision.

## 7. Limitations

- The dataset is synthetic and may not represent actual Swiggy market behaviour.
- The analysis is based on the available dataset and selected metrics.
- Investment scores depend on the chosen weights.
- Statistical significance does not establish causation.
- Recommendations should be validated with real business data before implementation.
