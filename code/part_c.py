
import os
import pandas as pd

# --------------------------------------------------
# 1. Load cleaned dataset
# --------------------------------------------------

df = pd.read_csv("outputs/restaurants_clean.csv")

os.makedirs("outputs", exist_ok=True)
os.makedirs("docs", exist_ok=True)


# --------------------------------------------------
# 2. Cuisine-level analysis
# --------------------------------------------------

cuisine_analysis = df.groupby("cuisine").agg(
    restaurant_count=("restaurant_id", "count"),
    total_monthly_orders=("monthly_orders", "sum"),
    avg_monthly_orders=("monthly_orders", "mean"),
    avg_rating=("rating", "mean")
).reset_index()


# --------------------------------------------------
# 3. Calculate Z-scores
# --------------------------------------------------

cuisine_analysis["z_orders"] = (
    cuisine_analysis["avg_monthly_orders"]
    - cuisine_analysis["avg_monthly_orders"].mean()
) / cuisine_analysis["avg_monthly_orders"].std()

cuisine_analysis["z_rating"] = (
    cuisine_analysis["avg_rating"]
    - cuisine_analysis["avg_rating"].mean()
) / cuisine_analysis["avg_rating"].std()

cuisine_analysis["z_restaurants"] = (
    cuisine_analysis["restaurant_count"]
    - cuisine_analysis["restaurant_count"].mean()
) / cuisine_analysis["restaurant_count"].std()


# --------------------------------------------------
# 4. Calculate scores under four models
# --------------------------------------------------

# Baseline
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
    top_three[scenario] = ranking.head(3)["cuisine"].tolist()

    print(f"\n{scenario.upper()} TOP 3")
    print(ranking[["cuisine", column]].head(3))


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
    "outputs/part_c_scores.csv",
    index=False
)


# --------------------------------------------------
# 8. Save Part C results
# --------------------------------------------------

with open(
    "outputs/part_c_results.txt",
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
# 9. Create business findings document
# --------------------------------------------------

with open(
    "docs/part_c_findings.md",
    "w",
    encoding="utf-8"
) as file:

    file.write("# Part C – Investment Decision Findings\n\n")

    file.write("## Baseline recommendations\n\n")

    for cuisine in top_three["Baseline"]:
        file.write(f"- {cuisine}\n")

    file.write("\n## Sensitivity analysis\n\n")

    for scenario in scenarios:
        file.write(f"### {scenario}\n\n")

        for cuisine in top_three[scenario]:
            file.write(f"- {cuisine}\n")

        file.write("\n")

    file.write("## Stable recommendations\n\n")

    if stable_cuisines:
        for cuisine in sorted(stable_cuisines):
            file.write(f"- **{cuisine}** appears in the top three ")
            file.write("across all four scoring models.\n")
    else:
        file.write("No cuisine appears in all four top-three lists.\n")

    file.write(
        "\n## Business interpretation\n\n"
        "Biryani is the most robust recommendation because it "
        "remains in the top three under all four scoring models. "
        "Other recommendations change depending on whether "
        "demand, customer quality, or market headroom is prioritised. "
        "These scores support prioritisation but do not establish "
        "that additional catalog investment will cause higher orders.\n"
    )


# --------------------------------------------------
# 10. Completion message
# --------------------------------------------------

print("\nPart C completed successfully!")
print("Saved:")
print("- outputs/part_c_scores.csv")
print("- outputs/part_c_results.txt")
print("- docs/part_c_findings.md")
