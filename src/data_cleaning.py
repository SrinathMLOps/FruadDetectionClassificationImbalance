"""
Data Cleaning Module
Handles missing values, duplicates, outliers, and data types
"""

import pandas as pd
import numpy as np
import yaml
from pathlib import Path

def load_config():
    with open('configs/config.yaml', 'r') as f:
        return yaml.safe_load(f)

def check_missing_values(df):
    """Check for missing values"""
    print("\n🔍 Checking Missing Values...")
    missing = df.isnull().sum()
    if missing.sum() == 0:
        print("✅ No missing values found!")
    else:
        print(f"⚠️  Missing values:\n{missing[missing > 0]}")
    return df

def remove_duplicates(df):
    """Remove duplicate rows"""
    print("\n🔍 Checking Duplicates...")
    initial_rows = len(df)
    df = df.drop_duplicates()
    removed = initial_rows - len(df)
    
    if removed > 0:
        print(f"🗑️  Removed {removed} duplicate rows")
    else:
        print("✅ No duplicates found!")
    return df

def check_data_types(df):
    """Verify data types"""
    print("\n🔍 Checking Data Types...")
    print(df.dtypes)
    
    # Ensure Class is integer
    if df['Class'].dtype != 'int64':
        df['Class'] = df['Class'].astype(int)
        print("✅ Converted Class to integer")
    
    return df

def detect_outliers(df):
    """Detect outliers using IQR method"""
    print("\n🔍 Detecting Outliers in Amount...")
    
    Q1 = df['Amount'].quantile(0.25)
    Q3 = df['Amount'].quantile(0.75)
    IQR = Q3 - Q1
    
    lower_bound = Q1 - 3 * IQR
    upper_bound = Q3 + 3 * IQR
    
    outliers = df[(df['Amount'] < lower_bound) | (df['Amount'] > upper_bound)]
    print(f"📊 Found {len(outliers)} outliers in Amount")
    print(f"   Range: [{df['Amount'].min():.2f}, {df['Amount'].max():.2f}]")
    
    # Don't remove outliers in fraud detection - they might be fraud!
    print("ℹ️  Keeping outliers (may indicate fraud)")
    
    return df

def validate_data(df):
    """Validate data integrity"""
    print("\n🔍 Validating Data...")
    
    # Check Time is non-negative
    assert (df['Time'] >= 0).all(), "Time contains negative values"
    
    # Check Amount is non-negative
    assert (df['Amount'] >= 0).all(), "Amount contains negative values"
    
    # Check Class is binary
    assert df['Class'].isin([0, 1]).all(), "Class contains values other than 0 and 1"
    
    # Check V1-V28 exist
    v_columns = [f'V{i}' for i in range(1, 29)]
    assert all(col in df.columns for col in v_columns), "Missing V columns"
    
    print("✅ Data validation passed!")
    return df

def save_cleaned_data(df, config):
    """Save cleaned data"""
    output_path = Path(config['data']['processed_path']) / 'cleaned_data.csv'
    df.to_csv(output_path, index=False)
    print(f"\n💾 Cleaned data saved to: {output_path}")

def main():
    print("=" * 60)
    print("🧹 FRAUD DETECTION - DATA CLEANING")
    print("=" * 60)
    
    # Load config and data
    config = load_config()
    raw_path = config['data']['raw_path']
    
    print(f"📂 Loading data from {raw_path}...")
    df = pd.read_csv(raw_path)
    print(f"✅ Loaded {len(df)} rows")
    
    # Cleaning pipeline
    df = check_missing_values(df)
    df = remove_duplicates(df)
    df = check_data_types(df)
    df = detect_outliers(df)
    df = validate_data(df)
    
    # Save cleaned data
    save_cleaned_data(df, config)
    
    print("\n" + "=" * 60)
    print("✅ DATA CLEANING COMPLETE!")
    print("=" * 60)
    print(f"Final dataset: {df.shape[0]} rows, {df.shape[1]} columns")

if __name__ == "__main__":
    main()
