
import os
import sys

sys.path.insert(0, ".")

import pandas as pd

from helpers import load_csv, welch_test, fmt


def run_part_b():

    # Step 1: Load the cleaned dataset created in Part A.
    df = load_csv("outputs/restaurants_clean.csv")

    print("Dataset loaded successfully.")
    print("Dataset shape:", df.shape)

    # Step 2: Cuisine-wise analysis.
    cuisine_analysis = (
        df.groupby("cuisine")
        .agg(
            restaurant_count=("restaurant_id", "count"),
            total_monthly_orders=("monthly_orders", "sum"),
            avg_monthly_orders=("monthly_orders", "mean"),
            avg_rating=("rating", "mean"),
            avg_price_for_two=("price_for_two", "mean")
        )
        .reset_index()
        .sort_values(
            by="total_monthly_orders",
            ascending=False
        )
    )

    # Step 3: Price-tier analysis.
    price_analysis = (
        df.groupby("price_tier")
        .agg(
            restaurant_count=("restaurant_id", "count"),
            total_monthly_orders=("monthly_orders", "sum"),
            avg_monthly_orders=("monthly_orders", "mean"),
            avg_rating=("rating", "mean"),
            avg_price_for_two=("price_for_two", "mean")
        )
        .reset_index()
        .sort_values(
            by="total_monthly_orders",
            ascending=False
        )
    )

    # Step 4: Cuisine and price-tier combination analysis.
    cuisine_price_analysis = (
        df.groupby(["cuisine", "price_tier"])
        .agg(
            restaurant_count=("restaurant_id", "count"),
            total_monthly_orders=("monthly_orders", "sum"),
            avg_monthly_orders=("monthly_orders", "mean"),
            avg_rating=("rating", "mean")
        )
        .reset_index()
        .sort_values(
            by="total_monthly_orders",
            ascending=False
        )
    )

    # Step 5: Hypothesis Test 1 - Premium vs Mid.
    premium_orders = df.loc[
        df["price_tier"] == "Premium",
        "monthly_orders"
    ]

    mid_orders = df.loc[
        df["price_tier"] == "Mid",
        "monthly_orders"
    ]

    premium_mean, mid_mean, t1, df1, p1 = welch_test(
        premium_orders,
        mid_orders
    )

    # Step 6: Hypothesis Test 2 - Pizza vs Mughlai.
    pizza_orders = df.loc[
        df["cuisine"] == "Pizza",
        "monthly_orders"
    ]

    mughlai_orders = df.loc[
        df["cuisine"] == "Mughlai",
        "monthly_orders"
    ]

    pizza_mean, mughlai_mean, t2, df2, p2 = welch_test(
        pizza_orders,
        mughlai_orders
    )

    # Step 7: Save analysis tables.
    os.makedirs("outputs", exist_ok=True)

    cuisine_analysis.to_csv(
        "outputs/cuisine_analysis.csv",
        index=False
    )

    price_analysis.to_csv(
        "outputs/price_analysis.csv",
        index=False
    )

    cuisine_price_analysis.to_csv(
        "outputs/cuisine_price_analysis.csv",
        index=False
    )

    # Step 8: Save statistical test results.
    results = {
        "Premium average monthly orders": premium_mean,
        "Mid average monthly orders": mid_mean,
        "Premium vs Mid t-statistic": t1,
        "Premium vs Mid degrees of freedom": df1,
        "Premium vs Mid one-tailed p-value": p1,

        "Pizza average monthly orders": pizza_mean,
        "Mughlai average monthly orders": mughlai_mean,
        "Pizza vs Mughlai t-statistic": t2,
        "Pizza vs Mughlai degrees of freedom": df2,
        "Pizza vs Mughlai one-tailed p-value": p2
    }

    with open(
        "outputs/part_b_results.txt",
        "w",
        encoding="utf-8"
    ) as file:

        for key, value in results.items():
            file.write(f"{key} = {fmt(value)}\n")

        file.write("\nHypothesis Test Interpretation\n")

        if p1 < 0.05:
            file.write(
                "Premium vs Mid: Reject H0. "
                "Premium average orders are significantly lower than Mid.\n"
            )
        else:
            file.write(
                "Premium vs Mid: Fail to reject H0.\n"
            )

        if p2 < 0.05:
            file.write(
                "Pizza vs Mughlai: Reject H0. "
                "Pizza average orders are significantly lower than Mughlai.\n"
            )
        else:
            file.write(
                "Pizza vs Mughlai: Fail to reject H0. "
                "Insufficient evidence that Pizza average orders are lower.\n"
            )

    # Step 9: Display results.
    print("\nCUISINE ANALYSIS")
    print(cuisine_analysis.to_string(index=False))

    print("\nPRICE-TIER ANALYSIS")
    print(price_analysis.to_string(index=False))

    print("\nCUISINE AND PRICE-TIER ANALYSIS")
    print(cuisine_price_analysis.to_string(index=False))

    print("\nHYPOTHESIS TEST 1: PREMIUM VS MID")
    print("Premium average:", fmt(premium_mean))
    print("Mid average:", fmt(mid_mean))
    print("t-statistic:", fmt(t1))
    print("p-value:", fmt(p1))

    print("\nHYPOTHESIS TEST 2: PIZZA VS MUGHLAI")
    print("Pizza average:", fmt(pizza_mean))
    print("Mughlai average:", fmt(mughlai_mean))
    print("t-statistic:", fmt(t2))
    print("p-value:", fmt(p2))

    print("\nPart B completed successfully.")


if __name__ == "__main__":
    run_part_b()

