"""
Model Evaluation Module
Evaluates models using PR-AUC, F1, Recall@Precision
"""

import pandas as pd
import numpy as np
import yaml
import json
import mlflow
from pathlib import Path
from sklearn.metrics import (
    precision_recall_curve, auc, f1_score, 
    confusion_matrix, classification_report,
    roc_auc_score, average_precision_score
)
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

def load_config():
    with open('configs/config.yaml', 'r') as f:
        return yaml.safe_load(f)

def load_test_data(config):
    """Load test data"""
    test_path = Path(config['data']['processed_path']) / config['data']['test_file']
    print(f"📂 Loading test data from {test_path}...")
    
    df = pd.read_csv(test_path)
    X_test = df.drop('Class', axis=1)
    y_test = df['Class']
    
    print(f"✅ Loaded {len(X_test)} test samples")
    return X_test, y_test

def load_models():
    """Load all trained models"""
    models = {}
    models_path = Path("models")
    
    for model_file in models_path.glob("*.pkl"):
        if model_file.name != "scaler.pkl":
            model_name = model_file.stem
            models[model_name] = joblib.load(model_file)
            print(f"✅ Loaded {model_name}")
    
    return models

def calculate_pr_auc(y_true, y_pred_proba):
    """Calculate Precision-Recall AUC"""
    precision, recall, _ = precision_recall_curve(y_true, y_pred_proba)
    pr_auc = auc(recall, precision)
    return pr_auc, precision, recall

def calculate_recall_at_precision(y_true, y_pred_proba, target_precision=0.9):
    """Calculate recall at a specific precision threshold"""
    precision, recall, thresholds = precision_recall_curve(y_true, y_pred_proba)
    
    # Find recall at target precision
    idx = np.where(precision >= target_precision)[0]
    if len(idx) > 0:
        return recall[idx[0]]
    return 0.0

def evaluate_model(model, model_name, X_test, y_test, config):
    """Evaluate a single model"""
    print(f"\n📊 Evaluating {model_name}...")
    
    # Get predictions
    if model_name == 'isolation_forest':
        # Isolation Forest returns -1 for outliers, 1 for inliers
        y_pred = model.predict(X_test)
        y_pred = np.where(y_pred == -1, 1, 0)  # Convert to 0/1
        y_pred_proba = model.score_samples(X_test)
        y_pred_proba = -y_pred_proba  # Higher score = more anomalous
    else:
        y_pred = model.predict(X_test)
        y_pred_proba = model.predict_proba(X_test)[:, 1]
    
    # Calculate metrics
    pr_auc, precision, recall = calculate_pr_auc(y_test, y_pred_proba)
    f1 = f1_score(y_test, y_pred)
    roc_auc = roc_auc_score(y_test, y_pred_proba)
    avg_precision = average_precision_score(y_test, y_pred_proba)
    
    target_precision = config['evaluation']['precision_target']
    recall_at_precision = calculate_recall_at_precision(y_test, y_pred_proba, target_precision)
    
    # Confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    
    metrics = {
        'pr_auc': float(pr_auc),
        'f1_score': float(f1),
        'roc_auc': float(roc_auc),
        'avg_precision': float(avg_precision),
        f'recall_at_{int(target_precision*100)}p_precision': float(recall_at_precision),
        'confusion_matrix': cm.tolist()
    }
    
    # Print results
    print(f"   PR-AUC: {pr_auc:.4f}")
    print(f"   F1 Score: {f1:.4f}")
    print(f"   ROC-AUC: {roc_auc:.4f}")
    print(f"   Recall@{int(target_precision*100)}%Precision: {recall_at_precision:.4f}")
    
    return metrics, precision, recall

def plot_pr_curves(results, config):
    """Plot Precision-Recall curves for all models"""
    print("\n📈 Generating PR curves...")
    
    plt.figure(figsize=(10, 6))
    
    for model_name, data in results.items():
        plt.plot(data['recall'], data['precision'], 
                label=f"{model_name} (AUC={data['metrics']['pr_auc']:.3f})")
    
    plt.xlabel('Recall')
    plt.ylabel('Precision')
    plt.title('Precision-Recall Curves - Fraud Detection')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    output_path = Path("reports") / "pr_curves.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"✅ Saved PR curves to {output_path}")
    plt.close()

def plot_confusion_matrices(results):
    """Plot confusion matrices for all models"""
    print("\n📊 Generating confusion matrices...")
    
    n_models = len(results)
    fig, axes = plt.subplots(1, n_models, figsize=(5*n_models, 4))
    
    if n_models == 1:
        axes = [axes]
    
    for idx, (model_name, data) in enumerate(results.items()):
        cm = np.array(data['metrics']['confusion_matrix'])
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=axes[idx])
        axes[idx].set_title(f'{model_name}')
        axes[idx].set_ylabel('True Label')
        axes[idx].set_xlabel('Predicted Label')
    
    plt.tight_layout()
    output_path = Path("reports") / "confusion_matrices.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"✅ Saved confusion matrices to {output_path}")
    plt.close()

def save_metrics(results, config):
    """Save metrics to JSON"""
    print("\n💾 Saving metrics...")
    
    metrics_summary = {
        model_name: data['metrics']
        for model_name, data in results.items()
    }
    
    output_path = Path("reports") / "metrics.json"
    with open(output_path, 'w') as f:
        json.dump(metrics_summary, f, indent=2)
    
    print(f"✅ Saved metrics to {output_path}")

def main():
    print("=" * 60)
    print("📊 FRAUD DETECTION - MODEL EVALUATION")
    print("=" * 60)
    
    # Load config, data, and models
    config = load_config()
    X_test, y_test = load_test_data(config)
    models = load_models()
    
    # Create reports directory
    Path("reports").mkdir(exist_ok=True)
    
    # Evaluate all models
    results = {}
    for model_name, model in models.items():
        metrics, precision, recall = evaluate_model(model, model_name, X_test, y_test, config)
        results[model_name] = {
            'metrics': metrics,
            'precision': precision,
            'recall': recall
        }
    
    # Generate visualizations
    plot_pr_curves(results, config)
    plot_confusion_matrices(results)
    
    # Save metrics
    save_metrics(results, config)
    
    # Find best model
    best_model = max(results.items(), key=lambda x: x[1]['metrics']['pr_auc'])
    
    print("\n" + "=" * 60)
    print("✅ EVALUATION COMPLETE!")
    print("=" * 60)
    print(f"🏆 Best Model: {best_model[0]} (PR-AUC: {best_model[1]['metrics']['pr_auc']:.4f})")

if __name__ == "__main__":
    main()
