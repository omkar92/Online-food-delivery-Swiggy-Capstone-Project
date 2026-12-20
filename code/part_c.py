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
        total_monthly_orders=("monthly_orders", "sum"),
        avg_monthly_orders=("monthly_orders", "mean"),
        avg_rating=("rating", "mean")
    )
    .reset_index()
)


# --------------------------------------------------
# 3. Calculate Z-scores
# --------------------------------------------------

def calculate_z_score(series):
    return (series - series.mean()) / series.std(ddof=1)


cuisine_analysis["z_orders"] = calculate_z_score(
    cuisine_analysis["avg_monthly_orders"]
)

cuisine_analysis["z_rating"] = calculate_z_score(
    cuisine_analysis["avg_rating"]
)

cuisine_analysis["z_restaurants"] = calculate_z_score(
    cuisine_analysis["restaurant_count"]
)


# --------------------------------------------------
# 4. Calculate scores under four models
# --------------------------------------------------

# Baseline scenario
cuisine_analysis["investment_score"] = (
    0.50 * cuisine_analysis["z_orders"]
    + 0.30 * cuisine_analysis["z_rating"]
    - 0.20 * cuisine_analysis["z_restaurants"]
)

# Demand scenario
cuisine_analysis["score_demand"] = (
    0.70 * cuisine_analysis["z_orders"]
    + 0.20 * cuisine_analysis["z_rating"]
    - 0.10 * cuisine_analysis["z_restaurants"]
)

# Quality scenario
cuisine_analysis["score_quality"] = (
    0.30 * cuisine_analysis["z_orders"]
    + 0.50 * cuisine_analysis["z_rating"]
    - 0.20 * cuisine_analysis["z_restaurants"]
)

# Headroom scenario
cuisine_analysis["score_headroom"] = (
    0.40 * cuisine_analysis["z_orders"]
    + 0.20 * cuisine_analysis["z_rating"]
    - 0.40 * cuisine_analysis["z_restaurants"]
)


# --------------------------------------------------
# 5. Rank cuisines under each scenario
# --------------------------------------------------

scenarios = {
    "Baseline": "investment_score",
    "Demand": "score_demand",
    "Quality": "score_quality",
    "Headroom": "score_headroom"
}

top_three = {}
rankings = {}

for scenario, column in scenarios.items():

    ranking = cuisine_analysis.sort_values(
        by=column,
        ascending=False
    ).reset_index(drop=True)

    rankings[scenario] = ranking

    top_three[scenario] = (
        ranking.head(3)["cuisine"].tolist()
    )

    print(f"\n{scenario.upper()} TOP 3")

    print(
        ranking[["cuisine", column]]
        .head(3)
        .to_string(index=False)
    )


# --------------------------------------------------
# 6. Identify stable recommendations
# --------------------------------------------------

stable_cuisines = set.intersection(
    *[set(cuisines) for cuisines in top_three.values()]
)

print("\nStable cuisines across all four models:")

print(sorted(stable_cuisines))


# --------------------------------------------------
# 7. Save complete scoring table
# --------------------------------------------------

cuisine_analysis.to_csv(
    OUTPUT_DIR / "part_c_scores.csv",
    index=False
)


# --------------------------------------------------
# 8. Save Part C results
# --------------------------------------------------

with open(
    OUTPUT_DIR / "part_c_results.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("PART C - INVESTMENT DECISION RESULTS\n\n")

    for scenario, column in scenarios.items():

        file.write(f"{scenario.upper()} TOP 3\n")

        for _, row in rankings[scenario].head(3).iterrows():

            file.write(
                f"{row['cuisine']}: {row[column]:.4f}\n"
            )

        file.write("\n")

    file.write("STABLE CUISINES ACROSS ALL FOUR MODELS\n")

    for cuisine in sorted(stable_cuisines):
        file.write(f"{cuisine}\n")


# --------------------------------------------------
# 9. Completion message
# --------------------------------------------------

print("\nPart C completed successfully!")

print("Saved:")
print("- outputs/part_c_scores.csv")
print("- outputs/part_c_results.txt")

print("\nExisting detailed findings document preserved:")
print("- docs/part_c_findings.md")
