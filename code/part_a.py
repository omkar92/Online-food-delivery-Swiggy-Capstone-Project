
import pandas as pd
import numpy as np

# 1. Load raw dataset
df = pd.read_csv("data/restaurants_raw.csv")

print("Original shape:", df.shape)

# 2. Remove exact duplicate rows
df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

# 3. Standardise text columns
df["city"] = df["city"].str.strip().str.title()

df["cuisine"] = df["cuisine"].str.strip().str.title()

df["is_chain"] = df["is_chain"].str.strip().str.title()

# 4. Inspect missing and invalid values
print("\nMissing values:")
print(df.isnull().sum())

print("\nInvalid ratings:")
print(df[(df["rating"] < 1) | (df["rating"] > 5)])

print("\nNegative monthly orders:")
print(df[df["monthly_orders"] < 0])

print("\nPrice distribution:")
print(df["price_for_two"].describe())
