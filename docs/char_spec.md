# Part D.3 – Chart Specifications

## Chart 1: Cuisine Demand Comparison

**Chart type:** Horizontal bar chart

**Business question:** Which cuisines generate the highest total monthly orders?

**X-axis:** Total monthly orders

**Y-axis:** Cuisine

**Data source:** `outputs/part_b_cuisine_table.csv`

**Value field:** `total_orders`

**Recommended sorting:** Descending by total monthly orders.

**Key insight to communicate:** North Indian generates the highest total monthly orders, followed by Fast Food and Biryani.

**Business purpose:** Helps the category management team identify cuisines with strong overall demand.

---

## Chart 2: Price Tier Performance

**Chart type:** Column chart

**Business question:** Which price tier generates the strongest monthly demand?

**X-axis:** Price tier (Budget, Mid, Premium, Luxe)

**Y-axis:** Total monthly orders

**Data source:** `outputs/part_b_tier_table.csv`

**Value field:** `total_orders`

**Recommended sorting:** Budget, Mid, Premium, Luxe.

**Key insight to communicate:** Mid-price restaurants generate the highest total monthly orders, followed by Budget restaurants.

**Business purpose:** Helps the pricing and category teams understand demand distribution across price segments.

---

## Chart 3: Cuisine Investment Score Comparison

**Chart type:** Grouped horizontal bar chart

**Business question:** Which cuisines remain attractive under different investment strategies?

**X-axis:** Investment score

**Y-axis:** Cuisine

**Series:**
- Baseline score
- Demand score
- Quality score
- Headroom score

**Data source:** `outputs/part_c_scores.csv`

**Recommended sorting:** Descending by baseline investment score.

**Key insight to communicate:** Biryani remains in the top three under all four scoring models, making it the most stable investment recommendation.

**Business purpose:** Helps management compare investment opportunities and understand how recommendations change with business priorities.

---

## Suggested Dashboard Layout

1. **Header:** Swiggy Restaurant Catalog Investment Analysis.
2. **KPI cards:** Total monthly orders (480,255), Tier-1 restaurants (1,257), highest average cuisine orders (Biryani: approximately 590), and highest average price-tier orders (Mid: approximately 433).
3. **First chart row:** Cuisine Demand Comparison and Price Tier Performance.
4. **Second chart row:** Cuisine Investment Score Comparison, using all four scoring scenarios.
5. **Footer:** State that the dataset is synthetic and that investment scores are scenario-based.

## General Design Guidelines

- Use clear chart titles and axis labels.
- Display order counts as whole numbers and investment scores consistently to two decimal places.
- Avoid unnecessary visual clutter.
- Use consistent formatting across all charts.
- Highlight important findings without hiding other data.
- Include the data source for transparency.
- Keep the four investment scenarios visually distinguishable.
