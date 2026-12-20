# AI Assistant Claim Verification Log

## 1. Purpose

The purpose of this verification log is to check whether the AI assistant's statements match the actual results generated during Parts A, B and C.

## 2. Claim Verification

| No. | AI Assistant Claim | Verified Project Evidence | Status |
|---|---|---|---|
| 1 | North Indian has the highest total monthly orders. | 97,609 orders in `part_b_cuisine_table.csv`. | Pass |
| 2 | Biryani has 68,481 total monthly orders. | 68,481 orders in `part_b_cuisine_table.csv`. | Pass |
| 3 | Biryani averages approximately 590.35 monthly orders per restaurant. | 590.3534 in `part_b_cuisine_table.csv`. | Pass |
| 4 | Mid price tier generates the highest total monthly orders. | 252,088 orders in `part_b_tier_table.csv`. | Pass |
| 5 | Premium restaurants have significantly lower average orders than Mid restaurants. | Welch's test p-value approximately 5.11 × 10⁻¹¹, below 0.05, in `part_b_results.txt`. | Pass |
| 6 | Pizza has not been shown to have significantly lower average orders than Mughlai. | Welch's test p-value approximately 0.4979, above 0.05, in `part_b_results.txt`. | Pass |
| 7 | Biryani has the highest baseline investment score. | Baseline score approximately 0.8050 in `part_c_scores.csv`. | Pass |
| 8 | Biryani appears in the top three across all four scoring scenarios. | Confirmed by the four rankings in `part_c_results.txt`. | Pass |
| 9 | The dataset is synthetic. | Confirmed by the project data generator and project documentation. | Pass |

## 3. Verification Summary

- Total claims checked: 9
- Claims passed: 9
- Claims failed: 0

## 4. Potential AI Risks Identified

1. The AI may generate incorrect numerical values if it is not grounded in the project outputs.
2. The AI may confuse total monthly orders with average monthly orders.
3. The AI may interpret statistical significance as proof of causation.
4. The AI may recommend cuisines without considering alternative scoring scenarios.
5. The AI may present synthetic findings as actual Swiggy business performance.

## 5. Mitigation Measures

- Use verified project output files as the knowledge source.
- Cross-check numerical claims against the relevant CSV or results file.
- Require the AI to explain the scoring scenario used.
- Clearly communicate data limitations.
- Keep final investment decisions under human supervision.

## 6. Conclusion

The nine selected claims from the baseline and guided AI assistant responses were consistent with the available project results.

The verification process demonstrates the importance of grounding AI-generated business recommendations in reliable evidence.

The assistant should continue to be monitored because passing these checks does not guarantee that every future response will be accurate.
