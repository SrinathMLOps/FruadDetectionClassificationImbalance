# 🚀 Quick Start Guide - Fraud Detection

## ⚡ 5-Minute Setup

### Option 1: Using Makefile (Recommended)

```bash
# 1. Setup environment
make setup
source venv/bin/activate  # Windows: venv\Scripts\activate

# 2. Install dependencies
make install

# 3. Run complete pipeline
make pipeline

# 4. Start API
make api
```

### Option 2: Manual Commands

```bash
# 1. Setup
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 2. Run pipeline
python run_pipeline.py

# 3. Start API
uvicorn api.main:app --reload
```

### Option 3: Docker (Fastest)

```bash
# Build and run
docker-compose up -d

# API available at http://localhost:8000
# MLflow UI at http://localhost:5000
```

---

## 📊 Test the API

### Using curl:
```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d @test_transaction.json
```

### Using Python:
```python
import requests

transaction = {
    "Time": 12345,
    "V1": -1.359807,
    "V2": -0.072781,
    # ... (see test_transaction.json for full example)
    "Amount": 149.62
}

response = requests.post("http://localhost:8000/predict", json=transaction)
print(response.json())
```

### Expected Response:
```json
{
  "prediction": 0,
  "probability": 0.023,
  "is_fraud": false,
  "confidence": 0.977
}
```

---

## 📈 View Results

### MLflow UI:
```bash
mlflow ui
# Open http://localhost:5000
```

### Reports:
- EDA Report: `reports/eda_report.html`
- Metrics: `reports/metrics.json`
- PR Curves: `reports/pr_curves.png`
- Confusion Matrices: `reports/confusion_matrices.png`

---

## 🔍 Monitor Drift

```bash
python monitoring/drift_check.py \
  --reference data/processed/train.csv \
  --current data/processed/test.csv

# View report: reports/drift_report.html
```

---

## 🛠️ Common Commands

| Command | Description |
|---------|-------------|
| `make help` | Show all available commands |
| `make data` | Download and process data |
| `make train` | Train all models |
| `make evaluate` | Evaluate models |
| `make api` | Start API server |
| `make mlflow` | Start MLflow UI |
| `make docker` | Build Docker image |
| `make clean` | Clean generated files |

---

## 📁 Project Structure

```
FraudDetectionClassificationImbalance/
├── src/                    # Source code
│   ├── data_ingest.py     # Download data
│   ├── data_cleaning.py   # Clean data
│   ├── feature_engineering.py  # Engineer features
│   ├── train.py           # Train models
│   ├── evaluate.py        # Evaluate models
│   └── predict.py         # Make predictions
├── api/                    # FastAPI application
│   └── main.py
├── configs/                # Configuration files
│   └── config.yaml
├── data/                   # Data directory
│   ├── raw/               # Raw data
│   └── processed/         # Processed data
├── models/                 # Trained models
├── reports/                # Generated reports
├── notebooks/              # Jupyter notebooks
│   └── 01_eda.ipynb
├── docker/                 # Docker files
│   └── Dockerfile
├── monitoring/             # Monitoring scripts
│   └── drift_check.py
└── run_pipeline.py         # Complete pipeline runner
```

---

## 🎯 What Gets Created

After running the pipeline, you'll have:

1. **Cleaned Data**: `data/processed/cleaned_data.csv`
2. **Train/Test Sets**: `data/processed/train.csv`, `test.csv`
3. **Trained Models**: 
   - `models/logistic_regression.pkl`
   - `models/xgboost.pkl`
   - `models/random_forest.pkl`
   - `models/isolation_forest.pkl`
4. **Scaler**: `models/scaler.pkl`
5. **Reports**:
   - `reports/eda_report.html`
   - `reports/metrics.json`
   - `reports/pr_curves.png`
   - `reports/confusion_matrices.png`
6. **MLflow Experiments**: `mlruns/`

---

## ⚠️ Troubleshooting

### Issue: Kaggle API not working
```bash
# Download manually from:
# https://www.kaggle.com/mlg-ulb/creditcardfraud
# Place creditcard.csv in data/raw/
```

### Issue: Port 8000 already in use
```bash
# Use different port
uvicorn api.main:app --port 8001
```

### Issue: Out of memory
```bash
# Reduce SMOTE ratio in configs/config.yaml
# Change smote_ratio from 0.5 to 0.3
```

---

## 📚 Next Steps

1. ✅ Review model performance in `reports/metrics.json`
2. ✅ Explore MLflow experiments at http://localhost:5000
3. ✅ Test API with different transactions
4. ✅ Monitor drift with `monitoring/drift_check.py`
5. ✅ Deploy to production (AWS/GCP/Azure)

---

## 🤝 Need Help?

- 📖 Full Guide: See `EXECUTION_GUIDE.md`
- 🏗️ Architecture: See `ARCHITECTURE.md`
- 🗺️ Mind Map: See `MINDMAP.md`
- ✅ Checklist: See `CHECKLIST.md`
- 📝 README: See `README.md`

---

**Estimated Time**: 
- Setup: 5 minutes
- Data Pipeline: 10 minutes
- Training: 10 minutes
- Total: ~25 minutes

**Ready to start? Run:** `make pipeline`
