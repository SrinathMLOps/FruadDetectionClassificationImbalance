"""
Prediction Module
Makes predictions on new transaction data
"""

import pandas as pd
import numpy as np
import yaml
import joblib
from pathlib import Path

def load_config():
    with open('configs/config.yaml', 'r') as f:
        return yaml.safe_load(f)

def load_model_and_scaler(model_name='xgboost'):
    """Load trained model and scaler"""
    model_path = Path("models") / f"{model_name}.pkl"
    scaler_path = Path("models") / "scaler.pkl"
    
    model = joblib.load(model_path)
    scaler = joblib.load(scaler_path)
    
    print(f"✅ Loaded {model_name} model")
    return model, scaler

def preprocess_transaction(transaction_data, scaler):
    """Preprocess a single transaction"""
    df = pd.DataFrame([transaction_data])
    
    # Create time features if Time exists
    if 'Time' in df.columns:
        df['Hour'] = (df['Time'] / 3600) % 24
        df['Day'] = (df['Time'] / 86400).astype(int)
    
    # Scale Amount
    if 'Amount' in df.columns:
        df['Amount_scaled'] = scaler.transform(df[['Amount']])
        df = df.drop(['Amount', 'Time'], axis=1, errors='ignore')
    
    return df

def predict_fraud(transaction_data, model_name='xgboost'):
    """Predict if a transaction is fraudulent"""
    model, scaler = load_model_and_scaler(model_name)
    
    # Preprocess
    X = preprocess_transaction(transaction_data, scaler)
    
    # Predict
    prediction = model.predict(X)[0]
    probability = model.predict_proba(X)[0, 1]
    
    result = {
        'prediction': int(prediction),
        'probability': float(probability),
        'is_fraud': bool(prediction == 1),
        'confidence': float(max(model.predict_proba(X)[0]))
    }
    
    return result

def main():
    """Example usage"""
    print("=" * 60)
    print("🔮 FRAUD DETECTION - PREDICTION")
    print("=" * 60)
    
    # Example transaction
    example_transaction = {
        'Time': 12345,
        'V1': -1.359807,
        'V2': -0.072781,
        'V3': 2.536347,
        'V4': 1.378155,
        'V5': -0.338321,
        'V6': 0.462388,
        'V7': 0.239599,
        'V8': 0.098698,
        'V9': 0.363787,
        'V10': 0.090794,
        'V11': -0.551600,
        'V12': -0.617801,
        'V13': -0.991390,
        'V14': -0.311169,
        'V15': 1.468177,
        'V16': -0.470401,
        'V17': 0.207971,
        'V18': 0.025791,
        'V19': 0.403993,
        'V20': 0.251412,
        'V21': -0.018307,
        'V22': 0.277838,
        'V23': -0.110474,
        'V24': 0.066928,
        'V25': 0.128539,
        'V26': -0.189115,
        'V27': 0.133558,
        'V28': -0.021053,
        'Amount': 149.62
    }
    
    # Make prediction
    result = predict_fraud(example_transaction)
    
    print("\n📋 Transaction Details:")
    print(f"   Amount: ${example_transaction['Amount']:.2f}")
    print(f"   Time: {example_transaction['Time']}s")
    
    print("\n🔮 Prediction:")
    print(f"   Fraud: {'YES ⚠️' if result['is_fraud'] else 'NO ✅'}")
    print(f"   Probability: {result['probability']:.4f}")
    print(f"   Confidence: {result['confidence']:.4f}")

if __name__ == "__main__":
    main()
