# Swiggy Restaurant Catalog Decision Pack

## Project Overview

This project focuses on analysing restaurant catalog data in the online food delivery industry, using a synthetic Swiggy dataset.

The objective is to identify which cuisines and price segments drive the highest monthly order volumes and recommend three cuisines that deserve greater catalog investment.

The analysis covers data cleaning, exploratory data analysis, statistical hypothesis testing, investment scoring, sensitivity analysis and AI-assisted business insights.

**Business Questions:**
- Can the restaurant listing data be trusted?
- Which cuisines and price tiers generate the highest order volumes?
- Are Premium restaurants receiving fewer orders than Mid-tier restaurants?
- Are Pizza restaurants receiving fewer orders than Mughlai restaurants?
- Which three cuisines should receive additional catalog investment?

## Tools & Technologies

- Python
- Pandas
- NumPy
- SciPy
- Git & GitHub

## Dataset Information

The project uses a synthetically generated restaurant dataset containing information about:

- Restaurant ID and Name
- City
- Cuisine
- Price for Two
- Customer Rating
- Rating Count
- Monthly Orders
- Chain Restaurant Status

The raw dataset intentionally contains data-quality issues such as duplicate records, missing values, inconsistent spellings and impossible values.

**Note:** This is synthetic data generated using the provided `generate_data.py` script. It does not represent actual Swiggy business records.

## Project Structure

```text
Swiggy-Restaurant-Catalog/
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
│   └── part_c_scores.csv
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

## How to Run the Project

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Swiggy-Restaurant-Catalog
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Generate the dataset

```bash
python generate_data.py
```

### 4. Run the analysis scripts

Execute the scripts from the repository root in the following order:

```bash
python code/part_a.py
python code/part_b.py
python code/part_c.py
```

## Data Fingerprint

The following values are expected from the original generated dataset:

```text
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700
```

These values are verified before performing data cleaning and analysis.

## Project Methodology

### Part A – Data Foundation
- Data loading and validation.
- Duplicate detection and removal.
- Handling missing and impossible values.
- Standardisation of city and cuisine names.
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

*To be updated after completing the analysis.*

- Highest-performing cuisine: [To be calculated]
- Highest-performing price tier: [To be calculated]
- Statistical test findings: [To be calculated]
- Top three investment recommendations: [To be calculated]

## AI Assistance Disclosure

AI assistance was used to support selected coding tasks, including code explanation, debugging, Python syntax clarification and analytical workflow guidance.

All analytical results and reported business findings are based on code executed against the supplied dataset. The final implementation and interpretations were reviewed and validated.

## Conclusion

This project demonstrates an end-to-end business analytics workflow, transforming raw restaurant listing data into actionable insights through Python, statistical analysis and structured business decision-making.

