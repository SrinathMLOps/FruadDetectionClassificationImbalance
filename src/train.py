"""
Model Training Module
Trains multiple models with MLflow tracking
"""

import pandas as pd
import numpy as np
import yaml
import mlflow
import mlflow.sklearn
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from xgboost import XGBClassifier
import joblib

def load_config():
    with open('configs/config.yaml', 'r') as f:
        return yaml.safe_load(f)

def load_data(config):
    """Load processed training data"""
    train_path = Path(config['data']['processed_path']) / config['data']['train_file']
    print(f"📂 Loading training data from {train_path}...")
    
    df = pd.read_csv(train_path)
    X_train = df.drop('Class', axis=1)
    y_train = df['Class']
    
    print(f"✅ Loaded {len(X_train)} training samples")
    return X_train, y_train

def train_logistic_regression(X_train, y_train, config):
    """Train Logistic Regression baseline"""
    print("\n🔵 Training Logistic Regression...")
    
    params = config['models']['logistic_regression']
    
    with mlflow.start_run(run_name="logistic_regression"):
        model = LogisticRegression(**params)
        model.fit(X_train, y_train)
        
        # Log parameters
        mlflow.log_params(params)
        mlflow.sklearn.log_model(model, "model")
        
        print("✅ Logistic Regression trained")
        return model

def train_xgboost(X_train, y_train, config):
    """Train XGBoost classifier"""
    print("\n🟢 Training XGBoost...")
    
    params = config['models']['xgboost']
    
    with mlflow.start_run(run_name="xgboost"):
        model = XGBClassifier(**params)
        model.fit(X_train, y_train)
        
        # Log parameters
        mlflow.log_params(params)
        mlflow.sklearn.log_model(model, "model")
        
        print("✅ XGBoost trained")
        return model

def train_random_forest(X_train, y_train, config):
    """Train Random Forest classifier"""
    print("\n🟡 Training Random Forest...")
    
    params = config['models']['random_forest']
    
    with mlflow.start_run(run_name="random_forest"):
        model = RandomForestClassifier(**params)
        model.fit(X_train, y_train)
        
        # Log parameters
        mlflow.log_params(params)
        mlflow.sklearn.log_model(model, "model")
        
        print("✅ Random Forest trained")
        return model

def train_isolation_forest(X_train, y_train, config):
    """Train Isolation Forest for anomaly detection"""
    print("\n🔴 Training Isolation Forest...")
    
    params = config['models']['isolation_forest']
    
    with mlflow.start_run(run_name="isolation_forest"):
        model = IsolationForest(**params)
        model.fit(X_train)
        
        # Log parameters
        mlflow.log_params(params)
        mlflow.sklearn.log_model(model, "model")
        
        print("✅ Isolation Forest trained")
        return model

def save_models(models, config):
    """Save trained models"""
    print("\n💾 Saving models...")
    
    models_path = Path("models")
    models_path.mkdir(exist_ok=True)
    
    for name, model in models.items():
        model_file = models_path / f"{name}.pkl"
        joblib.dump(model, model_file)
        print(f"✅ Saved {name} to {model_file}")

def main():
    print("=" * 60)
    print("🚀 FRAUD DETECTION - MODEL TRAINING")
    print("=" * 60)
    
    # Load config and data
    config = load_config()
    X_train, y_train = load_data(config)
    
    # Setup MLflow
    mlflow.set_experiment(config['mlflow']['experiment_name'])
    mlflow.set_tracking_uri(config['mlflow']['tracking_uri'])
    
    # Train models
    models = {}
    
    if config['models']['logistic_regression']['enabled']:
        models['logistic_regression'] = train_logistic_regression(X_train, y_train, config)
    
    if config['models']['xgboost']['enabled']:
        models['xgboost'] = train_xgboost(X_train, y_train, config)
    
    if config['models']['random_forest']['enabled']:
        models['random_forest'] = train_random_forest(X_train, y_train, config)
    
    if config['models']['isolation_forest']['enabled']:
        models['isolation_forest'] = train_isolation_forest(X_train, y_train, config)
    
    # Save models
    save_models(models, config)
    
    print("\n" + "=" * 60)
    print("✅ MODEL TRAINING COMPLETE!")
    print("=" * 60)
    print(f"Trained {len(models)} models")
    print("View experiments: mlflow ui")

if __name__ == "__main__":
    main()
