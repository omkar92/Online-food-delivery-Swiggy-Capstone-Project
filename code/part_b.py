
import os
from pathlib import Path

import pandas as pd

from helpers import welch_test, fmt


# Project output folder
PROJECT_DIR = Path(r"C:\Users\omkar\Downloads")
OUTPUT_DIR = PROJECT_DIR / "outputs"

def run_part_b():

    # Step 1: Load the cleaned dataset from Part A
    input_file = OUTPUT_DIR / "restaurants_clean.csv"

    df = pd.read_csv(input_file)

    print("Cleaned dataset loaded:", df.shape)

    # Step 2: Cuisine-level analysis
    cuisine_table = (
        df.groupby("cuisine")
        .agg(
            restaurants=("cuisine", "count"),
            total_orders=("monthly_orders", "sum"),
            mean_orders=("monthly_orders", "mean"),
            mean_rating=("rating", "mean")
        )
        .reset_index()
        .sort_values("total_orders", ascending=False)
    )

    # Step 3: Price-tier analysis
    tier_table = (
        df.groupby("price_tier")
        .agg(
            restaurants=("price_tier", "count"),
            total_orders=("monthly_orders", "sum"),
            mean_orders=("monthly_orders", "mean")
        )
        .reset_index()
        .sort_values("mean_orders", ascending=False)
    )

    # Step 4: Cuisine and price-tier analysis
    cell_table = (
        df.groupby(["cuisine", "price_tier"])
        .agg(
            restaurants=("monthly_orders", "count"),
            total_orders=("monthly_orders", "sum"),
            mean_orders=("monthly_orders", "mean"),
            mean_rating=("rating", "mean")
        )
        .reset_index()
    )

    # Keep only cells with at least 10 restaurants
    cell_table = cell_table[
        cell_table["restaurants"] >= 10
    ].copy()

    cell_table["cell"] = (
        cell_table["cuisine"] + " | " + cell_table["price_tier"]
    )

    cell_table = cell_table.sort_values(
        "mean_orders",
        ascending=False
    )

    # Step 5: Statistical test 1
    # H0: Premium mean orders >= Mid mean orders
    # H1: Premium mean orders < Mid mean orders

    premium_orders = df.loc[
        df["price_tier"] == "Premium",
        "monthly_orders"
    ]

    mid_orders = df.loc[
        df["price_tier"] == "Mid",
        "monthly_orders"
    ]

    test1_mean_a, test1_mean_b, test1_t, test1_df, test1_p = (
        welch_test(premium_orders, mid_orders)
    )

    test1_reject_h0 = test1_p < 0.05

    # Step 6: Statistical test 2
    # H0: Pizza mean orders >= Mughlai mean orders
    # H1: Pizza mean orders < Mughlai mean orders

    pizza_orders = df.loc[
        df["cuisine"] == "Pizza",
        "monthly_orders"
    ]

    mughlai_orders = df.loc[
        df["cuisine"] == "Mughlai",
        "monthly_orders"
    ]

    test2_mean_a, test2_mean_b, test2_t, test2_df, test2_p = (
        welch_test(pizza_orders, mughlai_orders)
    )

    test2_reject_h0 = test2_p < 0.05

    # Step 7: Identify key results
    top_cuisine_by_total = cuisine_table.iloc[0]
    
    top_cuisine_by_mean = cuisine_table.sort_values(
        "mean_orders", ascending=False
    ).iloc[0]

    top_tier_by_mean = tier_table.iloc[0]

    best_cell = cell_table.iloc[0]

    # Step 8: Store required results
    results = {
        "top_cuisine_by_total_orders": top_cuisine_by_total["cuisine"],
        "top_cuisine_total_orders": top_cuisine_by_total["total_orders"],
        "top_cuisine_by_mean_orders": top_cuisine_by_mean["cuisine"],
        "top_cuisine_mean_orders": top_cuisine_by_mean["mean_orders"],
        "top_price_tier_by_mean_orders": top_tier_by_mean["price_tier"],

        "mean_orders_Budget": df.loc[
            df["price_tier"] == "Budget", "monthly_orders"
        ].mean(),

        "mean_orders_Mid": df.loc[
            df["price_tier"] == "Mid", "monthly_orders"
        ].mean(),

        "mean_orders_Premium": df.loc[
            df["price_tier"] == "Premium", "monthly_orders"
        ].mean(),

        "mean_orders_Luxe": df.loc[
            df["price_tier"] == "Luxe", "monthly_orders"
        ].mean(),

        "cells_with_10_or_more": len(cell_table),
        "best_cell": best_cell["cell"],
        "best_cell_mean_orders": best_cell["mean_orders"],

        "test1_mean_a": test1_mean_a,
        "test1_mean_b": test1_mean_b,
        "test1_t": test1_t,
        "test1_df": test1_df,
        "test1_p_one_tail": test1_p,
        "test1_reject_h0": test1_reject_h0,

        "test2_mean_a": test2_mean_a,
        "test2_mean_b": test2_mean_b,
        "test2_t": test2_t,
        "test2_df": test2_df,
        "test2_p_one_tail": test2_p,
        "test2_reject_h0": test2_reject_h0
    }

    # Step 9: Save the three required tables
    cuisine_table.to_csv(
        OUTPUT_DIR / "part_b_cuisine_table.csv",
        index=False
    )

    tier_table.to_csv(
        OUTPUT_DIR / "part_b_tier_table.csv",
        index=False
    )

    cell_table.to_csv(
        OUTPUT_DIR / "part_b_cell_table.csv",
        index=False
    )

    # Step 10: Save Part B results
    with open(
        OUTPUT_DIR / "part_b_results.txt",
        "w",
        encoding="utf-8"
    ) as file:

        for key, value in results.items():
            file.write(f"{key} = {fmt(value)}\n")

    # Display results
    print("\nPART B COMPLETED")

    print("\nCuisine table:")
    print(cuisine_table.to_string(index=False))

    print("\nPrice-tier table:")
    print(tier_table.to_string(index=False))

    print("\nBest cuisine-price cell:")
    print(best_cell.to_string())

    print("\nStatistical test 1:")
    print("Premium vs Mid")
    print("Means:", test1_mean_a, test1_mean_b)
    print("P-value:", test1_p)
    print("Reject H0:", test1_reject_h0)

    print("\nStatistical test 2:")
    print("Pizza vs Mughlai")
    print("Means:", test2_mean_a, test2_mean_b)
    print("P-value:", test2_p)
    print("Reject H0:", test2_reject_h0)

    print("\nAll Part B results:")
    for key, value in results.items():
        print(f"{key} = {fmt(value)}")


if __name__ == "__main__":
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    run_part_b()
