from pathlib import Path

import pandas as pd


# --------------------------------------------------
# 1. Project paths and load cleaned dataset
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_DIR / "outputs"
DOCS_DIR = PROJECT_DIR / "docs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
DOCS_DIR.mkdir(parents=True, exist_ok=True)

input_file = OUTPUT_DIR / "restaurants_clean.csv"

df = pd.read_csv(input_file)

print("Cleaned dataset loaded:", df.shape)


# --------------------------------------------------
# 2. Cuisine-level analysis
# --------------------------------------------------

cuisine_analysis = (
    df.groupby("cuisine")
    .agg(
        restaurant_count=("restaurant_id", "count"),
        total
