
import pandas as pd
import numpy as np

from helpers import (
    load_csv,
    drop_exact_duplicates,
    count_distinct,
    fmt
)

# --------------------------------
# PART A - DATA FOUNDATION
# --------------------------------

# Step 1: Load raw dataset
df = load_csv("data/restaurants_raw.csv")

print("Original dataset shape:", df.shape)

# Step 2: Remove exact duplicates
df = drop_exact_duplicates(df)

print("Shape after removing duplicates:", df.shape)

# Step 3: Inspect missing values
print("\nMissing values:")
print(df.isnull().sum())

# Step 4: Inspect distinct values
print("\nDistinct cities:", count_distinct(df["city"]))
print("Distinct cuisines:", count_distinct(df["cuisine"]))

# Step 5: Inspect categorical values
print("\nCity values:")
print(df["city"].value_counts(dropna=False))

print("\nCuisine values:")
print(df["cuisine"].value_counts(dropna=False))

print("\nChain values:")
print(df["is_chain"].value_counts(dropna=False))

# Step 6: Inspect invalid values
print("\nInvalid ratings:")
print(df[(df["rating"] < 1) | (df["rating"] > 5)])

print("\nNegative monthly orders:")
print(df[df["monthly_orders"] < 0])

print("\nPrice statistics:")
print(df["price_for_two"].describe())
