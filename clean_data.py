#!/usr/bin/env python3
"""
Data Cleaning & Preprocessing Pipeline
Author: Data Analyst Intern
Date: 2026-06-02

This script performs modular, production-ready data cleaning and preprocessing
on a customer database CSV file using Pandas, NumPy, and Matplotlib.
It implements standard column formatting, duplicate removal, missing value handling,
string standardization, and data type conversions.
"""

import argparse
import logging
import os
import sys
from typing import Dict, Tuple, Any
import pandas as pd
import numpy as np

# Configure logging to console
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


def load_dataset(file_path: str) -> pd.DataFrame:
    """
    Requirement 1: Load a CSV dataset.
    Loads data from the specified file path into a pandas DataFrame.
    """
    logger.info(f"Loading dataset from: {file_path}")
    if not os.path.exists(file_path):
        logger.error(f"File not found: {file_path}")
        sys.exit(1)
    
    try:
        df = pd.read_csv(file_path)
        logger.info(f"Dataset successfully loaded. Shape: {df.shape}")
        return df
    except Exception as e:
        logger.error(f"Error loading CSV file: {e}")
        sys.exit(1)


def introduce_dirty_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Simulates real-world dirty data by injecting missing values, duplicate rows,
    and inconsistent formatting.
    """
    logger.info("Injecting sample data issues (missing values, duplicates, formatting)...")
    df_dirty = df.copy()
    np.random.seed(42)  # For reproducibility
    
    n_rows = len(df_dirty)
    
    # 1. Introduce sample missing values in multiple columns
    cols_to_nullify = {
        'Company': 120,
        'City': 85,
        'Phone 1': 150,
        'Phone 2': 220,
        'Email': 35,
        'Subscription Date': 50,
        'Website': 110
    }
    
    for col, num_nulls in cols_to_nullify.items():
        if col in df_dirty.columns:
            null_indices = np.random.choice(n_rows, size=num_nulls, replace=False)
            df_dirty.loc[null_indices, col] = np.nan
            logger.info(f"Injected {num_nulls} null values into column '{col}'.")
            
    # 2. Add duplicate rows (add 15 duplicate rows)
    dup_indices = np.random.choice(n_rows, size=15, replace=False)
    duplicates = df_dirty.iloc[dup_indices].copy()
    df_dirty = pd.concat([df_dirty, duplicates], ignore_index=True)
    logger.info(f"Appended 15 duplicate rows to the dataset.")
    
    # 3. Create inconsistent text formatting (uppercase, lowercase, extra spaces)
    text_cols_to_mess = ['First Name', 'Last Name', 'Company', 'City', 'Country']
    for col in text_cols_to_mess:
        if col in df_dirty.columns:
            # We select 200 random rows to apply inconsistent formatting
            messy_indices = np.random.choice(len(df_dirty), size=200, replace=False)
            for idx in messy_indices:
                val = df_dirty.loc[idx, col]
                if pd.notnull(val):
                    val_str = str(val)
                    rand_style = np.random.randint(0, 4)
                    if rand_style == 0:
                        df_dirty.loc[idx, col] = f"   {val_str}   "
                    elif rand_style == 1:
                        df_dirty.loc[idx, col] = "".join([c.upper() if i % 2 == 0 else c.lower() for i, c in enumerate(val_str)])
                    elif rand_style == 2:
                        df_dirty.loc[idx, col] = val_str.upper()
                    else:
                        df_dirty.loc[idx, col] = f"  {val_str.lower()}  "
            logger.info(f"Introduced inconsistent formatting in 200 rows of '{col}'.")
            
    return df_dirty


def assess_data(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Requirements 2, 3, 4, 5: Initial Data Assessment.
    Gathers initial shapes, head, info, missing values, and duplicate rows.
    """
    logger.info("Starting initial data assessment...")
    
    # Requirement 2: Display first 5 rows using head()
    print("\n" + "="*50)
    print("FIRST 5 ROWS (head()):")
    print("="*50)
    print(df.head())
    print("="*50 + "\n")
    
    # Requirement 3: Show dataset information using info()
    print("DATASET INFORMATION (info()):")
    print("="*50)
    df.info()
    print("="*50 + "\n")
    
    # Requirement 4: Check missing values using isnull().sum()
    null_counts = df.isnull().sum()
    print("MISSING VALUES COUNTS (isnull().sum()):")
    print("="*50)
    print(null_counts)
    print("="*50 + "\n")
    
    # Requirement 5: Check duplicate rows using duplicated().sum()
    duplicate_count = df.duplicated().sum()
    print("DUPLICATE ROWS COUNT (duplicated().sum()):")
    print("="*50)
    print(f"Total duplicate rows: {duplicate_count}")
    print("="*50 + "\n")
    
    return {
        "initial_rows": len(df),
        "initial_cols": len(df.columns),
        "initial_nulls": null_counts.to_dict(),
        "initial_duplicates": int(duplicate_count)
    }


def standardize_columns(df: pd.DataFrame) -> Tuple[pd.DataFrame, list]:
    """
    Requirement 8: Standardize column names (lowercase, remove spaces).
    Converts headers to lowercase, strips outer whitespace, and replaces spaces with underscores.
    """
    logger.info("Standardizing column names...")
    old_columns = list(df.columns)
    
    # Strip spaces, convert to lowercase, and replace spaces with underscores
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    new_columns = list(df.columns)
    
    for old_col, new_col in zip(old_columns, new_columns):
        if old_col != new_col:
            logger.info(f"Column name changed: '{old_col}' -> '{new_col}'")
            
    return df, new_columns


def remove_duplicates(df: pd.DataFrame) -> Tuple[pd.DataFrame, int]:
    """
    Requirement 6: Remove duplicates.
    Removes exact duplicate rows from the DataFrame.
    """
    logger.info("Removing duplicate rows...")
    initial_count = len(df)
    
    # Check duplicate count
    dup_mask = df.duplicated()
    dups_removed = dup_mask.sum()
    
    if dups_removed > 0:
        df_cleaned = df.drop_duplicates(keep='first').reset_index(drop=True)
        logger.info(f"Removed {dups_removed} duplicate rows.")
    else:
        df_cleaned = df.copy()
        logger.info("No exact duplicate rows found.")
        
    return df_cleaned, int(dups_removed)


def handle_missing_values(df: pd.DataFrame) -> Tuple[pd.DataFrame, int]:
    """
    Requirement 7: Handle missing values using fillna() and dropna().
    - Rows with missing essential fields like 'customer_id' or 'email' are dropped.
    - Fields with optional text/phone information are filled with 'unknown' or empty strings.
    """
    logger.info("Handling missing values...")
    initial_rows = len(df)
    
    # Define key identifier columns that cannot be null
    essential_cols = []
    if 'customer_id' in df.columns:
        essential_cols.append('customer_id')
    if 'email' in df.columns:
        essential_cols.append('email')
        
    # Drop rows where essential columns are missing
    df_cleaned = df.dropna(subset=essential_cols)
    rows_dropped = initial_rows - len(df_cleaned)
    if rows_dropped > 0:
        logger.info(f"Dropped {rows_dropped} rows due to missing essential fields {essential_cols}.")
    
    # Fill subscription_date with mode date to prevent NaT conversion later
    if 'subscription_date' in df_cleaned.columns:
        null_count = df_cleaned['subscription_date'].isnull().sum()
        if null_count > 0:
            non_null_dates = df_cleaned['subscription_date'].dropna()
            if not non_null_dates.empty:
                default_date = non_null_dates.mode()[0]
            else:
                default_date = '2020-01-01'
            df_cleaned['subscription_date'] = df_cleaned['subscription_date'].fillna(default_date)
            logger.info(f"Filled {null_count} missing values in column 'subscription_date' with mode date: {default_date}")

    # Fill remaining text/phone missing values using fillna()
    # Find string/object columns
    text_cols = df_cleaned.select_dtypes(include=['object', 'string']).columns
    for col in text_cols:
        null_count_in_col = df_cleaned[col].isnull().sum()
        if null_count_in_col > 0:
            df_cleaned[col] = df_cleaned[col].fillna("unknown")
            logger.info(f"Filled {null_count_in_col} missing values in column '{col}' with 'unknown'.")
            
    # If there are any numeric columns with missing values, fill with median
    num_cols = df_cleaned.select_dtypes(include=[np.number]).columns
    for col in num_cols:
        null_count_in_col = df_cleaned[col].isnull().sum()
        if null_count_in_col > 0:
            median_val = df_cleaned[col].median()
            df_cleaned[col] = df_cleaned[col].fillna(median_val)
            logger.info(f"Filled {null_count_in_col} missing values in numeric column '{col}' with median: {median_val}.")
            
    total_nulls_remaining = df_cleaned.isnull().sum().sum()
    logger.info(f"Completed missing value handling. Remaining nulls: {total_nulls_remaining}")
    
    return df_cleaned, int(rows_dropped)


def clean_text_columns(df: pd.DataFrame) -> Tuple[pd.DataFrame, list]:
    """
    Requirement 9: Clean text columns using strip() and lower().
    Removes leading/trailing whitespaces and standardizes text to lowercase.
    """
    logger.info("Cleaning text columns (strip & lowercase)...")
    cleaned_cols = []
    
    # Identify string columns
    text_cols = df.select_dtypes(include=['object', 'string']).columns
    
    for col in text_cols:
        # Exclude URL-like/Website columns or complex IDs if needed, 
        # but the requirement states: "Clean text columns using strip() and lower()"
        # We will clean all text columns, including phone/website/email/names for uniformity,
        # but keeping specific formats like websites readable if needed. Here we lowercase and strip.
        df[col] = df[col].astype(str).str.strip().str.lower()
        cleaned_cols.append(col)
        
    logger.info(f"Cleaned {len(cleaned_cols)} text columns: {cleaned_cols}")
    return df, cleaned_cols


def convert_types(df: pd.DataFrame) -> pd.DataFrame:
    """
    Requirement 10: Convert data types where required.
    - subscription_date -> datetime
    - index -> int
    - customer_id -> string category or string
    """
    logger.info("Converting data types...")
    
    if 'subscription_date' in df.columns:
        df['subscription_date'] = pd.to_datetime(df['subscription_date'], errors='coerce')
        logger.info("Converted 'subscription_date' to datetime64.")
        
    if 'index' in df.columns:
        df['index'] = df['index'].astype('int64')
        logger.info("Converted 'index' to int64.")
        
    return df


def save_cleaned_data(df: pd.DataFrame, output_path: str) -> None:
    """
    Requirement 11: Save cleaned dataset as cleaned_data.csv.
    """
    logger.info(f"Saving cleaned dataset to: {output_path}")
    try:
        df.to_csv(output_path, index=False)
        logger.info("Cleaned dataset successfully saved.")
    except Exception as e:
        logger.error(f"Error saving cleaned data: {e}")
        sys.exit(1)


def generate_professional_report(
    initial_stats: Dict[str, Any],
    final_df: pd.DataFrame,
    duplicates_removed: int,
    null_rows_dropped: int,
    cleaned_cols: list
) -> None:
    """
    Requirement 12 & 14: Display before/after results and print a professional report.
    """
    final_rows = len(final_df)
    final_cols = len(final_df.columns)
    
    print("\n" + "="*60)
    print("      PROFESSIONAL DATA CLEANING & QUALITY REPORT")
    print("="*60)
    print(f"{'Metric':<35} | {'Before':<10} | {'After':<10}")
    print("-"*60)
    print(f"{'Number of Rows':<35} | {initial_stats['initial_rows']:<10} | {final_rows:<10}")
    print(f"{'Number of Columns':<35} | {initial_stats['initial_cols']:<10} | {final_cols:<10}")
    print(f"{'Duplicate Rows Count':<35} | {initial_stats['initial_duplicates']:<10} | {0:<10}")
    
    # Calculate sum of initial nulls
    total_initial_nulls = sum(initial_stats['initial_nulls'].values())
    total_final_nulls = final_df.isnull().sum().sum()
    print(f"{'Total Missing Values (Nulls)':<35} | {total_initial_nulls:<10} | {total_final_nulls:<10}")
    print("-"*60)
    print("SUMMARY OF ACTIONS TAKEN:")
    print(f"1. Duplicate Rows Removed:        {duplicates_removed}")
    print(f"2. Essential Null Rows Dropped:   {null_rows_dropped}")
    print(f"3. Optional Null Values Handled:  Filled with placeholders ('unknown')")
    print(f"4. Standardized Columns:          Converted to lowercase and replaced spaces with '_'")
    print(f"5. Cleaned Text Fields:           Applied strip() and lower() to: {', '.join(cleaned_cols)}")
    print("6. Data Type Conversions:         Cast 'index' to int64, 'subscription_date' to datetime")
    print("="*60 + "\n")


def main():
    parser = argparse.ArgumentParser(description="Data Cleaning & Preprocessing Pipeline")
    parser.add_argument(
        "--input", 
        type=str, 
        default="/Users/kalyansaran/Downloads/customers-10000.csv",
        help="Path to the raw customer database CSV file"
    )
    parser.add_argument(
        "--output", 
        type=str, 
        default="cleaned_data.csv",
        help="Path to save the cleaned output CSV file"
    )
    
    args = parser.parse_args()
    
    # 1. Load Dataset
    df = load_dataset(args.input)
    
    # Inject sample data quality issues (missing values, duplicates, bad formatting)
    df = introduce_dirty_data(df)
    
    # 2, 3, 4, 5. Assess Dataset (head, info, nulls, duplicates)
    initial_stats = assess_data(df)
    
    # 8. Standardize columns first so handling missing/duplicate operations can reference standard names
    df, std_cols = standardize_columns(df)
    
    # 6. Remove duplicates
    df, dups_removed = remove_duplicates(df)
    
    # 7. Handle missing values
    df, null_rows_dropped = handle_missing_values(df)
    
    # 9. Clean text columns
    df, cleaned_text_cols = clean_text_columns(df)
    
    # 10. Convert data types
    df = convert_types(df)
    
    # 11. Save cleaned dataset
    save_cleaned_data(df, args.output)
    
    # 12 & 14. Display before/after and generate report
    generate_professional_report(
        initial_stats=initial_stats,
        final_df=df,
        duplicates_removed=dups_removed,
        null_rows_dropped=null_rows_dropped,
        cleaned_cols=cleaned_text_cols
    )


if __name__ == "__main__":
    main()
