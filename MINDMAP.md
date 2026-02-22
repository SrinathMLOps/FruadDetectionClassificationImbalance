# Fraud Detection Project - Mind Map

```
                                    FRAUD DETECTION
                                    CLASSIFICATION
                                         │
                    ┌────────────────────┼────────────────────┐
                    │                    │                    │
                 PROBLEM              SOLUTION            DEPLOYMENT
                    │                    │                    │
        ┌───────────┼───────────┐       │       ┌────────────┼────────────┐
        │           │           │       │       │            │            │
    IMBALANCE   METRICS    DATASET     │      API      MONITORING    MLOPS
        │           │           │       │       │            │            │
    <1% Fraud   PR-AUC    Kaggle       │    FastAPI   Evidently    MLflow
    492/284K    F1 Score  Credit       │    Docker    Drift Det    Feast
                Recall@P  Card         │    REST      Alerts       Tracking
                                        │
                            ┌───────────┼───────────┐
                            │           │           │
                        PIPELINE     MODELS      FEATURES
                            │           │           │
                    ┌───────┼───────┐   │   ┌───────┼───────┐
                    │       │       │   │   │       │       │
                 INGEST  CLEAN   ENG   │  TIME   SCALE  BALANCE
                    │       │       │   │   │       │       │
                Download Missing  SMOTE │  Hour  Amount  SMOTE
                Kaggle  Duplicates 0.5  │  Day   Scaled  Class
                CSV     Outliers        │                Weights
                        Validate        │
                                        │
                            ┌───────────┼───────────┐
                            │           │           │
                        BASELINE    PRIMARY    COMPARISON
                            │           │           │
                        Logistic   XGBoost   Random Forest
                        Regression  Scale     Isolation
                        Class Wt   Pos Wt    Forest
                        PR-AUC:    PR-AUC:   Anomaly
                        0.75       0.85      Detection
```

## Detailed Component Breakdown

### 1. PROBLEM SPACE
```
Problem
├── Imbalanced Data
│   ├── Fraud: 492 (0.17%)
│   ├── Legitimate: 284,315 (99.83%)
│   └── Ratio: 577:1
├── Business Impact
│   ├── False Negatives: Missed fraud ($$$ loss)
│   ├── False Positives: Customer friction
│   └── Balance: Precision vs Recall
└── Challenges
    ├── Evolving fraud patterns
    ├── Real-time detection
    └── Explainability
```

### 2. DATA PIPELINE
```
Data Pipeline
├── 1. Ingestion
│   ├── Source: Kaggle API
│   ├── Format: CSV (150MB)
│   └── Validation: Schema check
├── 2. Cleaning
│   ├── Missing values: None found
│   ├── Duplicates: Remove
│   ├── Outliers: Keep (fraud indicators)
│   └── Types: Validate int/float
├── 3. EDA
│   ├── Distribution analysis
│   ├── Correlation matrix
│   ├── Auto profiling (ydata)
│   └── Visualization
└── 4. Feature Engineering
    ├── Time features (Hour, Day)
    ├── Amount scaling (StandardScaler)
    ├── Train/Test split (70/30)
    └── SMOTE balancing (training only)
```

### 3. MODELS
```
Models
├── Baseline: Logistic Regression
│   ├── Class weights: balanced
│   ├── Max iter: 1000
│   ├── PR-AUC: ~0.75
│   └── Purpose: Benchmark
├── Primary: XGBoost
│   ├── N estimators: 100
│   ├── Scale pos weight: 100
│   ├── PR-AUC: ~0.85
│   └── Purpose: Production model
├── Ensemble: Random Forest
│   ├── N estimators: 100
│   ├── Class weights: balanced
│   ├── PR-AUC: ~0.83
│   └── Purpose: Comparison
└── Anomaly: Isolation Forest
    ├── Contamination: 0.002
    ├── Unsupervised approach
    ├── PR-AUC: ~0.70
    └── Purpose: Alternative method
```

### 4. EVALUATION
```
Evaluation
├── Primary Metrics
│   ├── PR-AUC (main metric)
│   ├── F1 Score
│   └── Recall @ 90% Precision
├── Secondary Metrics
│   ├── ROC-AUC
│   ├── Average Precision
│   └── Confusion Matrix
├── Visualization
│   ├── PR curves
│   ├── Confusion matrices
│   └── Feature importance
└── Comparison
    ├── Model ranking
    ├── Best model selection
    └── MLflow tracking
```

### 5. DEPLOYMENT
```
Deployment
├── API Layer
│   ├── Framework: FastAPI
│   ├── Endpoints: /predict, /health
│   ├── Validation: Pydantic
│   └── Port: 8000
├── Containerization
│   ├── Docker image
│   ├── Python 3.10 slim
│   ├── Dependencies: requirements.txt
│   └── Uvicorn server
├── Model Serving
│   ├── Load: XGBoost model
│   ├── Preprocess: Scaler transform
│   ├── Predict: Probability + class
│   └── Response: JSON format
└── Infrastructure
    ├── Local: Development
    ├── Cloud: AWS/GCP/Azure
    └── Orchestration: Kubernetes (optional)
```

### 6. MLOPS
```
MLOps
├── Experiment Tracking
│   ├── Tool: MLflow
│   ├── Metrics: PR-AUC, F1, etc.
│   ├── Parameters: Hyperparameters
│   └── Artifacts: Models, plots
├── Feature Store
│   ├── Tool: Feast
│   ├── Online serving
│   ├── Offline training
│   └── Feature versioning
├── Monitoring
│   ├── Tool: Evidently AI
│   ├── Feature drift
│   ├── Prediction drift
│   └── Performance degradation
└── CI/CD
    ├── Testing: Unit + Integration
    ├── Validation: Model performance
    ├── Deployment: Automated
    └── Rollback: Version control
```

### 7. MONITORING
```
Monitoring
├── Data Drift
│   ├── Amount distribution changes
│   ├── Time pattern shifts
│   ├── Feature correlations
│   └── Alert threshold: 0.1
├── Model Drift
│   ├── Prediction distribution
│   ├── Confidence scores
│   ├── PR-AUC degradation
│   └── Retraining trigger
├── Business Metrics
│   ├── False positive rate
│   ├── False negative rate
│   ├── Detection latency
│   └── Cost per transaction
└── Fraud Patterns
    ├── New attack vectors
    ├── Seasonal trends
    ├── Geographic patterns
    └── Amount thresholds
```

## Workflow Sequence

```
START
  │
  ├─→ [1] Download Data (Kaggle)
  │
  ├─→ [2] Clean Data (Missing, Duplicates)
  │
  ├─→ [3] EDA (Visualize, Analyze)
  │
  ├─→ [4] Feature Engineering (Time, Scale, SMOTE)
  │
  ├─→ [5] Train Models (LR, XGB, RF, IF)
  │
  ├─→ [6] Evaluate (PR-AUC, F1, Recall@P)
  │
  ├─→ [7] Select Best Model (XGBoost)
  │
  ├─→ [8] Deploy API (FastAPI + Docker)
  │
  ├─→ [9] Monitor (Drift Detection)
  │
  └─→ [10] Retrain (If drift detected)
        │
        └─→ Back to [4]
```

## Technology Stack Map

```
Technology Stack
├── Languages
│   └── Python 3.10
├── Data Processing
│   ├── pandas
│   ├── numpy
│   └── scikit-learn
├── ML Libraries
│   ├── XGBoost
│   ├── imbalanced-learn
│   └── scikit-learn
├── Visualization
│   ├── matplotlib
│   ├── seaborn
│   └── plotly
├── MLOps
│   ├── MLflow
│   ├── Feast
│   └── Evidently
├── API
│   ├── FastAPI
│   ├── Pydantic
│   └── Uvicorn
├── Deployment
│   ├── Docker
│   └── Kubernetes (optional)
└── Monitoring
    └── Evidently AI
```

## Key Decisions Map

```
Key Decisions
├── Why PR-AUC?
│   └── Handles imbalanced data better than accuracy
├── Why SMOTE?
│   └── Synthetic oversampling preserves patterns
├── Why XGBoost?
│   └── Best performance on imbalanced classification
├── Why FastAPI?
│   └── Modern, fast, auto-documented
├── Why Docker?
│   └── Portable, reproducible deployments
└── Why Evidently?
    └── Specialized in ML monitoring and drift
```
