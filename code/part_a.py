import sys
sys.path.insert(0, ".")

import os
import pandas as pd

from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


def clean_data():
    # Step 1: Load the raw dataset and count rows before deduplication.
    df = load_csv("data/restaurants_raw.csv")
    raw_rows = len(df)

    # Count exact duplicate rows, then remove them while keeping first occurrence.
    df = drop_exact_duplicates(df)
    rows_after_dedupe = len(df)
    duplicate_rows = raw_rows - rows_after_dedupe

    # Step 2: Count defects after deduplication and before any replacements.
    blank_rating = int(df["rating"].isna().sum())
    impossible_rating = int((df["rating"] > 5).sum())
    impossible_price = int((df["price_for_two"] > 3000).sum())
    negative_orders = int((df["monthly_orders"] < 0).sum())

    distinct_city_spellings_before = count_distinct(df["city"])
    distinct_cuisine_spellings_before = count_distinct(df["cuisine"])

    # Required by A.3: count values that are not exactly "Yes" or "No".
    # Keep this as a separate variable; it is not one of the 25 A.1 result keys.
    nonstandard_chain_values = int(
        (~df["is_chain"].isin(["Yes", "No"])).sum()
    )

    # Step 3: Standardise city, cuisine and chain values using map() functions.
    def standardise_city(value):
        value = value.strip().lower()

        synonyms = {
            "bangalore": "Bengaluru",
            "new delhi": "Delhi",
            "bombay": "Mumbai",
            "calcutta": "Kolkata",
            "madras": "Chennai",
        }

        if value in synonyms:
            return synonyms[value]

        return value.title()

    def standardise_cuisine(value):
        value = value.strip().lower().replace("-", " ")

        if value == "fastfood":
            value = "fast food"

        return value.title()

    def standardise_chain(value):
        value = value.strip().lower()
        return 1 if value in ["yes", "y"] else 0

    df["city"] = df["city"].map(standardise_city)
    df["cuisine"] = df["cuisine"].map(standardise_cuisine)
    df["is_chain"] = df["is_chain"].map(standardise_chain)

    distinct_city_after = count_distinct(df["city"])
    distinct_cuisine_after = count_distinct(df["cuisine"])

    # Step 4: Calculate all valid-value medians on the deduplicated,
    # all-city table before replacing any impossible values.
    median_valid_rating = df.loc[
        df["rating"].isna() | (df["rating"] <= 5), "rating"
    ].median()

    median_valid_price = df.loc[
        df["price_for_two"] <= 3000, "price_for_two"
    ].median()

    median_valid_orders = df.loc[
        df["monthly_orders"] >= 0, "monthly_orders"
    ].median()

    # Replace impossible values with their corresponding valid-value medians.
    df.loc[df["rating"] > 5, "rating"] = median_valid_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = median_valid_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = median_valid_orders

    # Step 5: Calculate the mean of non-blank ratings after Step 4,
    # then fill blank ratings with that mean.
    mean_rating_observed = df["rating"].mean()
    df["rating"] = df["rating"].fillna(mean_rating_observed)

    # Step 6: Keep only the eight Tier-1 cities.
    tier1_cities = [
        "Mumbai",
        "Delhi",
        "Bengaluru",
        "Hyderabad",
        "Chennai",
        "Kolkata",
        "Pune",
        "Ahmedabad",
    ]

    tier1_mask = df["city"].isin(tier1_cities)
    tier1_rows = int(tier1_mask.sum())
    tier2_rows_excluded = int(len(df) - tier1_rows)
    df = df[tier1_mask].copy()

    # Step 7: Create price tiers from the cleaned price_for_two values.
    def assign_price_tier(price):
        if price < 300:
            return "Budget"
        elif price < 600:
            return "Mid"
        elif price < 1000:
            return "Premium"
        else:
            return "Luxe"

    df["price_tier"] = df["price_for_two"].map(assign_price_tier)

    # Calculate the 25 required A.1 results.
    chain_restaurants = int(df["is_chain"].sum())

    tier_Budget = int((df["price_tier"] == "Budget").sum())
    tier_Mid = int((df["price_tier"] == "Mid").sum())
    tier_Premium = int((df["price_tier"] == "Premium").sum())
    tier_Luxe = int((df["price_tier"] == "Luxe").sum())

    total_monthly_orders = int(df["monthly_orders"].sum())
    mean_monthly_orders = df["monthly_orders"].mean()
    mean_rating_clean = df["rating"].mean()

    results = {
        "raw_rows": raw_rows,
        "duplicate_rows": duplicate_rows,
        "rows_after_dedupe": rows_after_dedupe,
        "blank_rating": blank_rating,
        "impossible_rating": impossible_rating,
        "impossible_price": impossible_price,
        "negative_orders": negative_orders,
        "distinct_city_spellings_before": distinct_city_spellings_before,
        "distinct_cuisine_spellings_before": distinct_cuisine_spellings_before,
        "distinct_city_after": distinct_city_after,
        "distinct_cuisine_after": distinct_cuisine_after,
        "median_valid_rating": median_valid_rating,
        "median_valid_price": median_valid_price,
        "median_valid_orders": median_valid_orders,
        "mean_rating_observed": mean_rating_observed,
        "tier1_rows": tier1_rows,
        "tier2_rows_excluded": tier2_rows_excluded,
        "chain_restaurants": chain_restaurants,
        "tier_Budget": tier_Budget,
        "tier_Mid": tier_Mid,
        "tier_Premium": tier_Premium,
        "tier_Luxe": tier_Luxe,
        "total_monthly_orders": total_monthly_orders,
        "mean_monthly_orders": mean_monthly_orders,
        "mean_rating_clean": mean_rating_clean,
    }

    return df, results, nonstandard_chain_values


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)

    cleaned_df, results, nonstandard_chain_values = clean_data()
    cleaned_df.to_csv("outputs/restaurants_clean.csv", index=False)

    with open("outputs/part_a_results.txt", "w", encoding="utf-8") as file:
        for key, value in results.items():
            file.write(f"{key} = {fmt(value)}\n")

    print("Part A cleaning completed.")
    print("Cleaned Tier-1 dataset shape:", cleaned_df.shape)
    print("Non-standard is_chain values for A.3:", nonstandard_chain_values)
    print("\nPart A results:")
    for key, value in results.items():
        print(f"{key} = {fmt(value)}")
