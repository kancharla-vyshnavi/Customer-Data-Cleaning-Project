# Python Data Cleaning & Preprocessing Pipeline

This repository contains a production-ready data cleaning and preprocessing pipeline built using **Python, Pandas, NumPy, and Matplotlib/Seaborn**. The pipeline loads customer data, simulates real-world dirty data by programmatically injecting missing values, duplicate entries, and inconsistent string formatting, then executes a robust preprocessing workflow to restore data quality. 

This project simulates a real-world Data Analyst internship submission and includes comprehensive reporting and data visualizations.

---

## Project Structure
- `requirements.txt`: Project dependencies.
- `clean_data.py`: A modular command-line Python script that runs the data cleaning pipeline with comprehensive logging and error handling.
- `data_cleaning_pipeline.ipynb`: An interactive Jupyter Notebook demonstrating each step step-by-step with interactive tables and quality visualizations.
- `summary_report.md`: A formal executive summary documenting injected issues, processing methodologies, and before vs after validation results.
- `cleaned_data.csv`: The final preprocessed output dataset (0 missing values, 0 duplicate rows).
- `missing_values_bar.png`: Visualization showing missing counts per column before cleaning.
- `missing_values_heatmap.png`: Visualization mapping missing value density across the dataset.
- `before_after_comparison.png`: Visualization comparing dataset size before and after preprocessing.

---

## Contamination & Preprocessing Workflow

To demonstrate data cleaning skills, the pipeline performs the following actions:

### 1. Data Ingest & Injected Issues (Before Cleaning)
- **Missing Values (NaN)**: 770 null values are programmatically injected across columns: `Company` (120), `City` (85), `Phone 1` (150), `Phone 2` (220), `Email` (35), `Subscription Date` (50), and `Website` (110).
- **Duplicate Rows**: 15 exact duplicate rows are randomly sampled and appended.
- **Inconsistent Formatting**: 200 rows in `First Name`, `Last Name`, `Company`, `City`, and `Country` are formatted with leading/trailing whitespaces, mixed casing, and extra spaces.

### 2. Preprocessing & Cleaning Steps
- **Deduplication**: Identifies and drops exact duplicates from the dataset.
- **Imputation & Dropping of Null Values**:
  - Dropping: Rows with missing critical identifiers (`customer_id` and `email`) are dropped.
  - Imputing: Optional fields like `phone_1`, `phone_2`, `company`, `city`, and `website` are filled with `'unknown'`.
  - Date Alignment: Missing dates in `subscription_date` are filled with the column's mode date.
- **Column Standardization**: Converts all column headers to lowercase and replaces spaces with underscores (e.g. `Customer Id` becomes `customer_id`).
- **Text Cleaning**: Applies `.strip()` and `.lower()` to clean whitespaces and standardize character casings in text fields.
- **Type Conversion**: Converts data types to their appropriate formats (e.g., `subscription_date` to `datetime64[ns]`, indices to `int64`).
- **Final Validation**: Programmatically asserts that the final dataset contains exactly 0 missing values and 0 duplicate rows before saving.

For a detailed analysis of issues and final results, refer to the [summary_report.md](file:///Users/kalyansaran/Desktop/SA%20TASK-1/summary_report.md).

---

## Getting Started

### 1. Prerequisites
Ensure you have Python 3.8+ installed.

### 2. Setup Environment
Clone or navigate to the project directory, create a virtual environment, and install dependencies:
```bash
# Create a virtual environment
python3 -m venv venv

# Activate it (macOS/Linux)
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### 3. Run the CLI Pipeline
You can run the script using command-line arguments to load, contaminate, clean, and validate the dataset:
```bash
python3 clean_data.py --input /Users/kalyansaran/Downloads/customers-10000.csv --output cleaned_data.csv
```
Options:
- `--input` (default: `/Users/kalyansaran/Downloads/customers-10000.csv`): Path to the raw customer CSV.
- `--output` (default: `cleaned_data.csv`): Path where the cleaned CSV will be written.

### 4. Run the Jupyter Notebook
Open the notebook in VS Code or run:
```bash
jupyter notebook data_cleaning_pipeline.ipynb
```
Select the virtual environment kernel and run all cells to see interactive steps and visualizations.
