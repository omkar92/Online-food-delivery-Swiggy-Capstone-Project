import pandas as pd
from pathlib import Path

from helpers import welch_test, fmt


# Automatically identify the project root folder
PROJECT_DIR = Path(__file__).resolve().parent.parent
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
    tier
