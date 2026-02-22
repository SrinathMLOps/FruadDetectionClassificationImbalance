"""
Drift Detection Module
Monitors fraud pattern drift using Evidently
"""

import pandas as pd
import argparse
from pathlib import Path
from evidently.report import Report
from evidently.metric_preset import DataDriftPreset, TargetDriftPreset
from evidently.test_suite import TestSuite
from evidently.tests import TestColumnDrift

def load_data(reference_path, current_path):
    """Load reference and current datasets"""
    print(f"📂 Loading reference data from {reference_path}...")
    reference = pd.read_csv(reference_path)
    
    print(f"📂 Loading current data from {current_path}...")
    current = pd.read_csv(current_path)
    
    return reference, current

def generate_drift_report(reference, current):
    """Generate drift detection report"""
    print("\n🔍 Analyzing drift...")
    
    report = Report(metrics=[
        DataDriftPreset(),
        TargetDriftPreset()
    ])
    
    report.run(reference_data=reference, current_data=current)
    
    # Save report
    output_path = Path("reports") / "drift_report.html"
    report.save_html(str(output_path))
    
    print(f"✅ Drift report saved to {output_path}")
    
    return report

def run_drift_tests(reference, current):
    """Run drift tests"""
    print("\n🧪 Running drift tests...")
    
    test_suite = TestSuite(tests=[
        TestColumnDrift(column_name='Amount_scaled'),
        TestColumnDrift(column_name='Hour'),
    ])
    
    test_suite.run(reference_data=reference, current_data=current)
    
    # Save test results
    output_path = Path("reports") / "drift_tests.html"
    test_suite.save_html(str(output_path))
    
    print(f"✅ Test results saved to {output_path}")

def main():
    parser = argparse.ArgumentParser(description='Detect fraud pattern drift')
    parser.add_argument('--reference', required=True, help='Path to reference dataset')
    parser.add_argument('--current', required=True, help='Path to current dataset')
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("🔍 FRAUD DETECTION - DRIFT MONITORING")
    print("=" * 60)
    
    # Load data
    reference, current = load_data(args.reference, args.current)
    
    # Generate reports
    generate_drift_report(reference, current)
    run_drift_tests(reference, current)
    
    print("\n" + "=" * 60)
    print("✅ DRIFT ANALYSIS COMPLETE!")
    print("=" * 60)

if __name__ == "__main__":
    main()
