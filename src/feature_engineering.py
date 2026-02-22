"""
Feature Engineering Module
Handles scaling, time features, and imbalance correction (SMOTE)
"""

import pandas as pd
import numpy as np
import yaml
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE
from imblearn.under_sampling import RandomUnderSampler
from imblearn.combine import SMOTETomek
import joblib

def load_config():
    with open('configs/config.yaml', 'r') as f:
        return yaml.safe_load(f)

def create_time_features(df):
    """Extract hour and day features from Time"""
    print("\n⏰ Creating time-based features...")
    
    # Time is in seconds from first transaction
    df['Hour'] = (df['Time'] / 3600) % 24
    df['Day'] = (df['Time'] / 86400).astype(int)
    
    print(f"✅ Added Hour and Day features")
    return df

def scale_features(df, config):
    """Scale Amount and Time features"""
    print("\n📏 Scaling features...")
    
    scaler = StandardScaler()
    
    if config['features']['scale_amount']:
        df['Amount_scaled'] = scaler.fit_transform(df[['Amount']])
        print("✅ Scaled Amount")
    
    # Save scaler for inference
    Path("models").mkdir(exist_ok=True)
    joblib.dump(scaler, 'models/scaler.pkl')
    
    return df

def prepare_features(df, config):
    """Prepare feature matrix and target"""
    print("\n🔧 Preparing features...")
    
    # Drop original Time and Amount if scaled versions exist
    feature_cols = [col for col in df.columns if col not in ['Class', 'Time', 'Amount']]
    
    X = df[feature_cols]
    y = df['Class']
    
    print(f"✅ Feature matrix: {X.shape}")
    print(f"   Features: {len(feature_cols)}")
    
    return X, y

def handle_imbalance(X_train, y_train, config):
    """Apply SMOTE or other techniques to handle class imbalance"""
    print("\n⚖️  Handling class imbalance...")
    print(f"   Original distribution: {dict(pd.Series(y_train).value_counts())}")
    
    method = config['imbalance']['method']
    random_state = config['imbalance']['random_state']
    
    if method == 'smote':
        smote = SMOTE(
            sampling_strategy=config['imbalance']['smote_ratio'],
            random_state=random_state
        )
        X_resampled, y_resampled = smote.fit_resample(X_train, y_train)
        print(f"✅ Applied SMOTE")
        
    elif method == 'undersample':
        rus = RandomUnderSampler(random_state=random_state)
        X_resampled, y_resampled = rus.fit_resample(X_train, y_train)
        print(f"✅ Applied Random Undersampling")
        
    elif method == 'hybrid':
        smotetomek = SMOTETomek(random_state=random_state)
        X_resampled, y_resampled = smotetomek.fit_resample(X_train, y_train)
        print(f"✅ Applied SMOTE + Tomek Links")
        
    else:  # class_weights
        print(f"ℹ️  Using class weights in models (no resampling)")
        return X_train, y_train
    
    print(f"   Resampled distribution: {dict(pd.Series(y_resampled).value_counts())}")
    
    return X_resampled, y_resampled

def split_data(X, y, config):
    """Split data into train and test sets"""
    print("\n✂️  Splitting data...")
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=config['preprocessing']['test_size'],
        random_state=config['preprocessing']['random_state'],
        stratify=y if config['preprocessing']['stratify'] else None
    )
    
    print(f"✅ Train set: {X_train.shape[0]} samples")
    print(f"✅ Test set: {X_test.shape[0]} samples")
    
    return X_train, X_test, y_train, y_test

def save_processed_data(X_train, X_test, y_train, y_test, config):
    """Save processed datasets"""
    print("\n💾 Saving processed data...")
    
    processed_path = Path(config['data']['processed_path'])
    
    # Combine features and target
    train_df = X_train.copy()
    train_df['Class'] = y_train.values
    
    test_df = X_test.copy()
    test_df['Class'] = y_test.values
    
    train_df.to_csv(processed_path / 'train.csv', index=False)
    test_df.to_csv(processed_path / 'test.csv', index=False)
    
    print(f"✅ Saved train.csv and test.csv")

def main():
    print("=" * 60)
    print("🔧 FRAUD DETECTION - FEATURE ENGINEERING")
    print("=" * 60)
    
    # Load config and cleaned data
    config = load_config()
    
    cleaned_path = Path(config['data']['processed_path']) / 'cleaned_data.csv'
    print(f"📂 Loading cleaned data from {cleaned_path}...")
    df = pd.read_csv(cleaned_path)
    
    # Feature engineering pipeline
    if config['features']['time_features']:
        df = create_time_features(df)
    
    df = scale_features(df, config)
    
    # Prepare features
    X, y = prepare_features(df, config)
    
    # Split data
    X_train, X_test, y_train, y_test = split_data(X, y, config)
    
    # Handle imbalance on training data only
    X_train_resampled, y_train_resampled = handle_imbalance(X_train, y_train, config)
    
    # Save processed data
    save_processed_data(X_train_resampled, X_test, y_train_resampled, y_test, config)
    
    print("\n" + "=" * 60)
    print("✅ FEATURE ENGINEERING COMPLETE!")
    print("=" * 60)

if __name__ == "__main__":
    main()
