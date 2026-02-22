"""
Complete Pipeline Runner
Executes all steps in sequence
"""

import subprocess
import sys
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n{'='*60}")
    print(f"🚀 {description}")
    print(f"{'='*60}")
    
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    
    if result.returncode != 0:
        print(f"❌ Error: {description} failed")
        print(result.stderr)
        return False
    
    print(result.stdout)
    print(f"✅ {description} completed successfully")
    return True

def main():
    """Run complete pipeline"""
    print("\n" + "="*60)
    print("🎯 FRAUD DETECTION - COMPLETE PIPELINE")
    print("="*60)
    
    steps = [
        ("python src/data_ingest.py", "Data Ingestion"),
        ("python src/data_cleaning.py", "Data Cleaning"),
        ("python src/feature_engineering.py", "Feature Engineering"),
        ("python src/train.py", "Model Training"),
        ("python src/evaluate.py", "Model Evaluation"),
    ]
    
    for command, description in steps:
        if not run_command(command, description):
            print(f"\n❌ Pipeline failed at: {description}")
            sys.exit(1)
    
    print("\n" + "="*60)
    print("✅ PIPELINE COMPLETED SUCCESSFULLY!")
    print("="*60)
    print("\nNext steps:")
    print("1. Review results in reports/")
    print("2. Start API: uvicorn api.main:app --reload")
    print("3. View MLflow: mlflow ui")
    print("4. Check drift: python monitoring/drift_check.py --reference data/processed/train.csv --current data/processed/test.csv")

if __name__ == "__main__":
    main()
