# Data Cleaning & Preprocessing Pipeline
## Data Quality & Preprocessing Summary Report

**Author:** Data Analyst Intern  
**Date:** 2026-06-02  
**Status:** Completed (Production-Ready)

---

### 1. Executive Summary
This report summarizes the data cleaning and preprocessing pipeline applied to the raw customer database (`customers-10000.csv`). In a real-world analytics environment, raw datasets rarely arrive in a clean format. To demonstrate robust data-engineering and analytical skills, the original dataset (which had 0 missing values and 0 duplicates) was programmatically contaminated with realistic anomalies. A modular, reproducible pipeline was then executed to restore the dataset to a high-quality, analysis-ready state.

The final preprocessed dataset has been successfully verified, containing **0 missing values** and **0 duplicate rows**, and has been exported to [cleaned_data.csv](file:///Users/kalyansaran/Desktop/SA%20TASK-1/cleaned_data.csv).

---

### 2. Contamination & Injected Data Quality Issues
To simulate standard issues found in enterprise databases, we programmatically introduced three types of data anomalies:

| Issue Type | Injected Anomalies | Targeted Columns | Purpose & Impact |
| :--- | :--- | :--- | :--- |
| **Missing Values (NaN)** | 770 null values total | `Company` (120), `City` (85), `Phone 1` (150), `Phone 2` (220), `Email` (35), `Subscription Date` (50), `Website` (110) | Tests drop rules for critical keys (`Email`) and imputation strategies (placeholders for text/phone, and mode-date alignment). |
| **Duplicate Rows** | 15 exact duplicates | All columns | Tests deduplication logic to ensure unique primary keys and prevent double-counting. |
| **Inconsistent Text Formatting** | 200 rows with casing/spacing issues | `First Name`, `Last Name`, `Company`, `City`, `Country` | Simulates human manual entry errors (e.g. `"  jOhN  "`, `"NORWAY"`, `"   nepal"`). Tests text standardizers. |

---

### 3. Data Cleaning Methodology
The pipeline resolves these data anomalies in a modular, sequential workflow:

1. **Column Name Standardization**:
   - Converts all column headers to lowercase, strips whitespaces, and replaces spaces with underscores (e.g., `Customer Id` $\rightarrow$ `customer_id`, `Phone 1` $\rightarrow$ `phone_1`).
2. **Deduplication**:
   - Identifies exact duplicate rows using `.duplicated()` and drops them, keeping only the first occurrence.
3. **Imputation & Dropping of Null Values**:
   - **Critical Identifiers**: Rows with missing `customer_id` or `email` are dropped immediately, as these are primary keys/critical contact info.
   - **Date Columns**: Missing values in `subscription_date` are imputed using the mode date of the column to prevent conversion errors.
   - **Optional Text Columns**: Missing entries in columns like `phone_1`, `phone_2`, `company`, `city`, and `website` are filled with the placeholder string `'unknown'`.
4. **Text Standardization**:
   - Applies `.str.strip()` to remove leading/trailing whitespace.
   - Applies `.str.lower()` to standardize character casing.
5. **Datatype Conversion**:
   - Casts `index` to `int64`.
   - Casts `subscription_date` to `datetime64[ns]` using `pd.to_datetime` with coerced errors.

---

### 4. Before vs. After Comparison
Executing the pipeline results in a clean, standard schema:

#### Metric Comparison

| Data Metric | Injected (Dirty) Dataset | Preprocessed (Cleaned) Dataset | Variance / Action Taken |
| :--- | :--- | :--- | :--- |
| **Total Rows** | 10,015 | 9,965 | -50 rows (-15 duplicates, -35 missing emails) |
| **Total Columns** | 12 | 12 | Standardized schema structure maintained |
| **Duplicate Rows** | 15 | 0 | Removed exact duplicates via `.drop_duplicates()` |
| **Missing Values (Total)** | 770 | 0 | -35 dropped, 735 imputed with default values |
| **`subscription_date` Nulls**| 50 | 0 | Imputed with column mode date |
| **Text Casing & Spacing** | Messy / Inconsistent | Uniform Lowercase, Stripped | Standardized via `.str.strip().str.lower()` |

#### Final Data Quality Check
```python
# Final validation executed at the end of the pipeline
df_cleaned.isnull().sum()
df_cleaned.duplicated().sum()
```

*Output:*
- **Total Remaining Nulls:** 0
- **Total Remaining Duplicates:** 0
- **Quality Status:** **PASSED**

---

### 5. Final Outputs & Artifacts
The following outputs are saved in the project directory for inspection:
1. **Cleaned Dataset**: [cleaned_data.csv](file:///Users/kalyansaran/Desktop/SA%20TASK-1/cleaned_data.csv)
2. **Missing Value Heatmap**: [missing_values_heatmap.png](file:///Users/kalyansaran/Desktop/SA%20TASK-1/missing_values_heatmap.png) (Before cleaning)
3. **Missing Value Bar Chart**: [missing_values_bar.png](file:///Users/kalyansaran/Desktop/SA%20TASK-1/missing_values_bar.png) (Before cleaning)
4. **Row Count Comparison**: [before_after_comparison.png](file:///Users/kalyansaran/Desktop/SA%20TASK-1/before_after_comparison.png) (Before vs After)
