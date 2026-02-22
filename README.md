# Fraud Detection - Classification with Imbalanced Data

## 🎯 Project Overview
End-to-end ML project for detecting fraudulent credit card transactions using imbalanced classification techniques.

**Dataset**: Kaggle Credit Card Fraud Detection  
**Problem Type**: Binary Classification (Highly Imbalanced)  
**Key Challenge**: Fraud cases are <1% of total transactions

## 📊 Project Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   Data Source   │────▶│  Data Pipeline   │────▶│ Feature Store   │
│  (Kaggle CSV)   │     │  (Clean + EDA)   │     │    (Feast)      │
└─────────────────┘     └──────────────────┘     └─────────────────┘
                                                           │
                                                           ▼
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   Monitoring    │◀────│   Deployment     │◀────│  Model Training │
│ (Drift Check)   │     │  (FastAPI+Docker)│     │ (MLflow Track)  │
└─────────────────┘     └──────────────────┘     └─────────────────┘
```

## 🗂️ Repository Structure

```
FraudDetectionClassificationImbalance/
├── data/
│   ├── raw/                    # Original Kaggle dataset
│   └── processed/              # Cleaned and engineered features
├── notebooks/
│   └── 01_eda.ipynb           # Exploratory Data Analysis
├── src/
│   ├── data_ingest.py         # Download/load data
│   ├── data_cleaning.py       # Handle missing, duplicates
│   ├── feature_engineering.py # Create features, handle imbalance
│   ├── train.py               # Model training with MLflow
│   ├── evaluate.py            # PR-AUC, F1, Recall metrics
│   └── predict.py             # Inference pipeline
├── configs/
│   └── config.yaml            # Hyperparameters and paths
├── reports/
│   ├── eda_report.html        # Auto-generated EDA report
│   └── metrics.json           # Model performance metrics
├── models/
│   └── model.pkl              # Trained model artifacts
├── mlruns/                    # MLflow experiment tracking
├── docker/
│   └── Dockerfile             # Container for deployment
├── api/
│   └── main.py                # FastAPI service
├── monitoring/
│   └── drift_check.py         # Detect fraud pattern drift
├── feature_store/
│   └── feature_repo/          # Feast feature definitions
├── requirements.txt
└── README.md
```

## 🚀 Quick Start

### 1. Setup Environment
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Download Data
```bash
# Download from Kaggle: https://www.kaggle.com/mlg-ulb/creditcardfraud
# Place creditcard.csv in data/raw/
python src/data_ingest.py
```

### 3. Run Pipeline
```bash
# Data cleaning
python src/data_cleaning.py

# Feature engineering (handles imbalance)
python src/feature_engineering.py

# Train models
python src/train.py

# Evaluate
python src/evaluate.py
```

### 4. View MLflow UI
```bash
mlflow ui
# Open http://localhost:5000
```

### 5. Deploy API
```bash
# Local
uvicorn api.main:app --reload

# Docker
docker build -t fraud-detection -f docker/Dockerfile .
docker run -p 8000:8000 fraud-detection
```

## 📈 Key Features

### Imbalance Handling
- ✅ Class weights in models
- ✅ SMOTE oversampling
- ✅ Undersampling majority class
- ✅ Ensemble methods

### Models Implemented
1. **Logistic Regression** (Baseline)
2. **XGBoost** (Primary model)
3. **Random Forest**
4. **Isolation Forest** (Anomaly detection comparison)

### Evaluation Metrics
- **PR-AUC** (Primary metric for imbalanced data)
- **F1 Score**
- **Recall @ Precision**
- **Confusion Matrix**
- **ROC-AUC** (Secondary)

### MLOps Components
- 🔄 **MLflow**: Experiment tracking, model registry
- 📊 **Drift Detection**: Monitor fraud pattern changes
- 🗄️ **Feature Store**: Feast for feature management
- 🐳 **Docker**: Containerized deployment
- 🚀 **FastAPI**: REST API for predictions

## 📋 Execution Checklist

### Phase 1: Data Preparation ✓
- [ ] Download Kaggle dataset
- [ ] Load and inspect raw data
- [ ] Handle missing values
- [ ] Remove duplicates
- [ ] Check data types
- [ ] Detect outliers

### Phase 2: EDA ✓
- [ ] Generate descriptive statistics
- [ ] Analyze class distribution
- [ ] Correlation analysis
- [ ] Visualize fraud vs non-fraud patterns
- [ ] Generate auto EDA report (ydata-profiling)

### Phase 3: Feature Engineering ✓
- [ ] Time-based features (hour, day)
- [ ] Amount scaling
- [ ] PCA components analysis
- [ ] Apply SMOTE for balancing
- [ ] Train-test split (stratified)

### Phase 4: Model Training ✓
- [ ] Baseline: Logistic Regression
- [ ] XGBoost with class weights
- [ ] Random Forest
- [ ] Isolation Forest
- [ ] Log experiments to MLflow

### Phase 5: Evaluation ✓
- [ ] Calculate PR-AUC
- [ ] F1 Score per model
- [ ] Precision-Recall curves
- [ ] Confusion matrices
- [ ] Save metrics to reports/

### Phase 6: Deployment ✓
- [ ] Create FastAPI endpoint
- [ ] Add input validation
- [ ] Dockerize application
- [ ] Test API locally
- [ ] Document API endpoints

### Phase 7: MLOps ✓
- [ ] Setup MLflow tracking
- [ ] Implement drift detection
- [ ] Configure Feast feature store
- [ ] Create monitoring dashboard
- [ ] Setup CI/CD (optional)

## 🔍 Monitoring & Drift Detection

Fraud patterns evolve over time. Monitor:
- **Feature drift**: Distribution changes in transaction amounts, time
- **Prediction drift**: Model confidence scores
- **Performance drift**: PR-AUC degradation
- **New fraud patterns**: Emerging attack vectors

Run drift checks:
```bash
python monitoring/drift_check.py --reference data/processed/train.csv --current data/processed/new_transactions.csv
```

## 📊 Expected Results

| Model | PR-AUC | F1 Score | Recall@90%Precision |
|-------|--------|----------|---------------------|
| Logistic Regression | 0.75 | 0.72 | 0.65 |
| XGBoost | 0.85 | 0.82 | 0.78 |
| Random Forest | 0.83 | 0.80 | 0.75 |
| Isolation Forest | 0.70 | 0.68 | 0.60 |

## 🛠️ Tech Stack

- **ML**: scikit-learn, XGBoost, imbalanced-learn
- **Tracking**: MLflow
- **EDA**: pandas, matplotlib, seaborn, ydata-profiling
- **API**: FastAPI, uvicorn
- **Deployment**: Docker
- **Monitoring**: Evidently AI
- **Feature Store**: Feast

## 📝 API Usage

```python
import requests

transaction = {
    "Time": 12345,
    "V1": -1.359807,
    "V2": -0.072781,
    # ... V3-V28
    "Amount": 149.62
}

response = requests.post("http://localhost:8000/predict", json=transaction)
print(response.json())
# {"prediction": 0, "probability": 0.023, "is_fraud": false}
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/improvement`)
3. Commit changes (`git commit -m 'Add improvement'`)
4. Push to branch (`git push origin feature/improvement`)
5. Open Pull Request

## 📄 License

MIT License

## 👤 Author

**Srinath MLOps**  
GitHub: [@SrinathMLOps](https://github.com/SrinathMLOps)

---

⭐ Star this repo if you find it helpful!
