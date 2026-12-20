# Swiggy Restaurant Catalog Decision Pack

## Project Overview

This project analyses restaurant catalog performance in the online food delivery industry using a synthetically generated Swiggy restaurant dataset.

The objective is to identify cuisines and price segments generating stronger monthly order volumes and recommend three cuisines for additional catalog investment.

The project covers data cleaning, exploratory data analysis, statistical hypothesis testing, investment scoring, sensitivity analysis and AI-assisted business insights.

## Business Questions

- Can the restaurant listing data be trusted?
- Which cuisines and price tiers generate the highest order volumes?
- Are Premium restaurants receiving fewer orders than Mid-tier restaurants?
- Are Pizza restaurants receiving fewer orders than Mughlai restaurants?
- Which three cuisines should receive additional catalog investment?

## Tools and Technologies

- Python
- Pandas
- NumPy
- SciPy
- Git and GitHub

## Dataset Information

The project uses a synthetically generated restaurant dataset containing:

- Restaurant ID and name
- City
- Cuisine
- Price for two
- Customer rating
- Rating count
- Monthly orders
- Chain restaurant status

The raw dataset intentionally includes data-quality issues such as duplicate records, missing values, inconsistent spellings and impossible values.

**Important:** This is synthetic data generated using `generate_data.py`. It does not represent actual Swiggy business records.

## Project Structure

```text
Online-food-delivery-Swiggy-Capstone-Project/
│
├── README.md
├── requirements.txt
├── generate_data.py
├── helpers.py
│
├── code/
│   ├── part_a.py
│   ├── part_b.py
│   └── part_c.py
│
├── outputs/
│   ├── fingerprint.txt
│   ├── part_a_results.txt
│   ├── part_b_results.txt
│   ├── part_c_results.txt
│   ├── part_b_cuisine_table.csv
│   ├── part_b_tier_table.csv
│   ├── part_b_cell_table.csv
│   ├── part_c_scores.csv
│   └── restaurants_clean.csv
│
├── docs/
│   ├── kpi_tree.md
│   ├── data_dictionary.md
│   ├── part_b_findings.md
│   ├── part_c_findings.md
│   ├── chart_spec.md
│   └── executive_memo.md
│
└── agent/
    ├── agent_spec.md
    ├── grounding_pack.md
    ├── baseline_run.md
    ├── run_1.md
    └── verification_log.md
```

**Note:** The `data/` folder is generated locally when running the dataset generator. It is not included in the repository structure because generated raw data is not committed.

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/omkar92/Online-food-delivery-Swiggy-Capstone-Project.git

cd Online-food-delivery-Swiggy-Capstone-Project
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Generate the dataset

```bash
python generate_data.py
```

This creates the raw restaurant dataset inside the `data/` folder.

### 4. Run the analysis scripts

Execute the scripts from the repository root in the following order:

```bash
python code/part_a.py
python code/part_b.py
python code/part_c.py
```

Part A generates the cleaned dataset required by Parts B and C.

## Data Fingerprint

The following values are expected from the original generated dataset:

| Metric | Expected value |
|---|---:|
| Raw restaurant rows | 1,665 |
| Total monthly orders | 538,485 |
| Total price for two | 800,700 |

These values help verify the original generated dataset before cleaning and analysis.

## Project Methodology

### Part A – Data Foundation

- Data loading and validation.
- Duplicate detection and removal.
- Identification and handling of missing and impossible values.
- Standardisation of city, cuisine and chain values.
- Creation of price tiers.
- KPI tree development.
- Data dictionary documentation.

### Part B – Business Diagnosis

- Cuisine-wise order analysis.
- Price-tier performance analysis.
- Cuisine and price-tier combination analysis.
- Welch's two-sample t-tests.
- Business interpretation of statistical results.

### Part C – Investment Decision

- Cuisine performance scoring.
- Standardisation using Z-scores.
- Investment prioritisation.
- Sensitivity analysis using alternative weights.
- Final top-three cuisine recommendations.

### Part D – AI-Assisted Insights

- AI agent specification.
- Grounding pack preparation.
- Baseline and guided AI runs.
- AI output verification.
- Chart specifications.
- Executive business memo.

## Key Findings

- Biryani has the highest average monthly orders per restaurant, at approximately 590.
- North Indian generates the highest total monthly orders, with 97,609.
- The Mid price tier generates the highest total monthly orders, with 252,088.
- The Premium versus Mid comparison shows statistically significant evidence of a difference in average monthly orders.
- Biryani appears in the top three under all four investment scoring scenarios.

## Investment Recommendation

Biryani is the most consistent investment candidate across the four scoring scenarios.

The baseline model recommends:

1. Biryani
2. South Indian
3. Mughlai

These recommendations are based on synthetic data and should be validated against actual business data before implementation.

## Limitations

- The dataset is synthetic and does not represent actual Swiggy transactions.
- Monthly orders do not directly measure profitability.
- Restaurant count is used as a proxy for competition.
- Investment scores depend on selected metrics and model weights.
- Statistical associations do not establish causation.

## Conclusion

This project demonstrates an end-to-end data analytics workflow, from raw data validation and statistical analysis to investment prioritisation and AI-assisted business recommendations.
