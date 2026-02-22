"""
Data Ingestion Module
Downloads and loads the Kaggle Credit Card Fraud dataset
"""

import os
import pandas as pd
import yaml
from pathlib import Path

def load_config():
    """Load configuration from YAML file"""
    with open('configs/config.yaml', 'r') as f:
        return yaml.safe_load(f)

def download_kaggle_dataset():
    """
    Download dataset from Kaggle
    Requires: kaggle.json in ~/.kaggle/
    """
    print("📥 Downloading dataset from Kaggle...")
    
    # Ensure kaggle API is configured
    try:
        os.system("kaggle datasets download -d mlg-ulb/creditcardfraud -p data/raw --unzip")
        print("✅ Dataset downloaded successfully!")
    except Exception as e:
        print(f"❌ Error downloading dataset: {e}")
        print("Please download manually from: https://www.kaggle.com/mlg-ulb/creditcardfraud")
        print("Place creditcard.csv in data/raw/")

def load_data(config):
    """Load raw data from CSV"""
    raw_path = config['data']['raw_path']
    
    if not os.path.exists(raw_path):
        print(f"⚠️  File not found: {raw_path}")
        print("Attempting to download...")
        download_kaggle_dataset()
    
    print(f"📂 Loading data from {raw_path}...")
    df = pd.read_csv(raw_path)
    
    print(f"✅ Data loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"\n📊 Class Distribution:")
    print(df['Class'].value_counts())
    print(f"\n⚖️  Imbalance Ratio: {df['Class'].value_counts()[0] / df['Class'].value_counts()[1]:.2f}:1")
    
    return df

def main():
    """Main execution"""
    print("=" * 60)
    print("🚀 FRAUD DETECTION - DATA INGESTION")
    print("=" * 60)
    
    # Create directories
    Path("data/raw").mkdir(parents=True, exist_ok=True)
    Path("data/processed").mkdir(parents=True, exist_ok=True)
    
    # Load config and data
    config = load_config()
    df = load_data(config)
    
    # Basic info
    print("\n📋 Dataset Info:")
    print(df.info())
    print("\n📈 Statistical Summary:")
    print(df.describe())
    
    print("\n✅ Data ingestion complete!")

if __name__ == "__main__":
    main()
