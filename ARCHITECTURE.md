# Fraud Detection System Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                        FRAUD DETECTION SYSTEM                        │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────┐
│  DATA SOURCES   │
└────────┬────────┘
         │
         │ Kaggle CSV
         │ creditcard.csv
         ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         DATA PIPELINE                                │
├─────────────────────────────────────────────────────────────────────┤
│  ┌──────────────┐   ┌──────────────┐   ┌──────────────────────┐   │
│  │ Data Ingest  │──▶│ Data Cleaning│──▶│ Feature Engineering  │   │
│  │              │   │              │   │                      │   │
│  │ • Download   │   │ • Missing    │   │ • Time features      │   │
│  │ • Load CSV   │   │ • Duplicates │   │ • Scaling            │   │
│  │ • Validate   │   │ • Outliers   │   │ • SMOTE balancing    │   │
│  └──────────────┘   └──────────────┘   └──────────────────────┘   │
└─────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      FEATURE STORE (FEAST)                           │
├─────────────────────────────────────────────────────────────────────┤
│  • Transaction features (V1-V28, Amount, Time)                      │
│  • Engineered features (Hour, Day, Amount_scaled)                   │
│  • Online/Offline serving                                           │
└─────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                        MODEL TRAINING                                │
├─────────────────────────────────────────────────────────────────────┤
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────────┐   │
│  │   Logistic     │  │    XGBoost     │  │   Random Forest    │   │
│  │  Regression    │  │                │  │                    │   │
│  │  (Baseline)    │  │  • Gradient    │  │  • Ensemble        │   │
│  │                │  │    Boosting    │  │  • Class weights   │   │
│  │  • Class       │  │  • Scale pos   │  │                    │   │
│  │    weights     │  │    weight      │  │                    │   │
│  └────────────────┘  └────────────────┘  └────────────────────┘   │
│                                                                      │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │              Isolation Forest (Anomaly Detection)          │    │
│  │              • Unsupervised approach                       │    │
│  └────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      MLFLOW TRACKING                                 │
├─────────────────────────────────────────────────────────────────────┤
│  • Experiment tracking                                               │
│  • Hyperparameter logging                                           │
│  • Model versioning                                                 │
│  • Metrics comparison (PR-AUC, F1, Recall@Precision)               │
└─────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         EVALUATION                                   │
├─────────────────────────────────────────────────────────────────────┤
│  Primary Metrics:                                                    │
│  • PR-AUC (Precision-Recall Area Under Curve)                       │
│  • F1 Score                                                         │
│  • Recall @ 90% Precision                                           │
│  • Confusion Matrix                                                 │
│                                                                      │
│  Secondary Metrics:                                                 │
│  • ROC-AUC                                                          │
│  • Average Precision                                                │
└─────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      MODEL REGISTRY                                  │
├─────────────────────────────────────────────────────────────────────┤
│  • Best model selection (XGBoost)                                   │
│  • Model artifacts (.pkl files)                                     │
│  • Scaler artifacts                                                 │
└─────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         DEPLOYMENT                                   │
├─────────────────────────────────────────────────────────────────────┤
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                      FastAPI Service                         │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────────────┐    │  │
│  │  │ POST       │  │ GET        │  │ GET                │    │  │
│  │  │ /predict   │  │ /health    │  │ /                  │    │  │
│  │  └────────────┘  └────────────┘  └────────────────────┘    │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                    Docker Container                          │  │
│  │  • Python 3.10                                               │  │
│  │  • All dependencies                                          │  │
│  │  • Port 8000                                                 │  │
│  └──────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    MONITORING & DRIFT DETECTION                      │
├─────────────────────────────────────────────────────────────────────┤
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                    Evidently AI                              │  │
│  │  • Feature drift detection                                   │  │
│  │  • Prediction drift monitoring                               │  │
│  │  • Performance degradation alerts                            │  │
│  │  • New fraud pattern detection                               │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                      │
│  Monitored Aspects:                                                 │
│  • Transaction amount distribution changes                          │
│  • Time pattern shifts                                              │
│  • Model confidence scores                                          │
│  • PR-AUC degradation                                               │
└─────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         FEEDBACK LOOP                                │
├─────────────────────────────────────────────────────────────────────┤
│  • Retrain on new fraud patterns                                    │
│  • Update feature engineering                                       │
│  • Adjust SMOTE ratios                                              │
│  • Hyperparameter tuning                                            │
└─────────────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Data Pipeline
- **Input**: Raw CSV from Kaggle (284,807 transactions)
- **Processing**: Clean, validate, engineer features
- **Output**: Train/test splits with balanced classes

### 2. Imbalance Handling
- **Challenge**: Fraud cases < 1% of total
- **Solutions**:
  - SMOTE oversampling
  - Class weights in models
  - Ensemble methods
  - Isolation Forest (unsupervised)

### 3. Model Architecture
- **Baseline**: Logistic Regression
- **Primary**: XGBoost (best performance)
- **Ensemble**: Random Forest
- **Anomaly**: Isolation Forest

### 4. Evaluation Strategy
- **Primary Metric**: PR-AUC (handles imbalance)
- **Business Metric**: Recall @ 90% Precision
- **Avoid**: Accuracy (misleading for imbalanced data)

### 5. Deployment
- **API**: FastAPI with Pydantic validation
- **Container**: Docker for portability
- **Serving**: Real-time predictions

### 6. MLOps
- **Tracking**: MLflow experiments
- **Monitoring**: Evidently drift detection
- **Features**: Feast feature store
- **CI/CD**: Automated retraining pipeline

## Data Flow

```
Raw Transaction → Clean → Engineer → Balance → Train → Evaluate → Deploy → Monitor → Retrain
```

## Technology Stack

| Layer | Technology |
|-------|-----------|
| Data Processing | pandas, numpy |
| ML Models | scikit-learn, XGBoost |
| Imbalance | imbalanced-learn (SMOTE) |
| Tracking | MLflow |
| API | FastAPI, Pydantic |
| Deployment | Docker |
| Monitoring | Evidently AI |
| Feature Store | Feast |
| Visualization | matplotlib, seaborn |

## Key Design Decisions

1. **PR-AUC over Accuracy**: Handles class imbalance better
2. **SMOTE for Training**: Synthetic minority oversampling
3. **XGBoost as Primary**: Best performance on imbalanced data
4. **FastAPI for Serving**: Modern, fast, auto-documented
5. **Drift Monitoring**: Detect evolving fraud patterns
