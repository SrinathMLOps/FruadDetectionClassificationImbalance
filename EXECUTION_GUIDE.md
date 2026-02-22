# Fraud Detection - Step-by-Step Execution Guide

## 📋 Complete Execution Checklist

### Phase 1: Environment Setup ✓

#### Step 1.1: Clone Repository
```bash
git clone https://github.com/SrinathMLOps/FraudDetectionClassificationImbalance.git
cd FraudDetectionClassificationImbalance
```

#### Step 1.2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

#### Step 1.3: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Verification:**
```bash
python -c "import sklearn, xgboost, mlflow; print('✅ All packages installed')"
```

---

### Phase 2: Data Acquisition ✓

#### Step 2.1: Setup Kaggle API
```bash
# Install Kaggle CLI
pip install kaggle

# Place kaggle.json in:
# Windows: C:\Users\<username>\.kaggle\kaggle.json
# Linux/Mac: ~/.kaggle/kaggle.json

# Set permissions (Linux/Mac)
chmod 600 ~/.kaggle/kaggle.json
```

#### Step 2.2: Download Dataset
```bash
python src/data_ingest.py
```

**Expected Output:**
- File: `data/raw/creditcard.csv`
- Size: ~150 MB
- Rows: 284,807
- Columns: 31

**Manual Download (if Kaggle API fails):**
1. Visit: https://www.kaggle.com/mlg-ulb/creditcardfraud
2. Download `creditcard.csv`
3. Place in `data/raw/`

---

### Phase 3: Data Cleaning ✓

#### Step 3.1: Run Cleaning Pipeline
```bash
python src/data_cleaning.py
```

**What it does:**
- ✅ Check for missing values
- ✅ Remove duplicates
- ✅ Validate data types
- ✅ Detect outliers (keep them - may be fraud!)
- ✅ Validate data integrity

**Expected Output:**
- File: `data/processed/cleaned_data.csv`
- No missing values
- No duplicates
- All validations passed

---

### Phase 4: Exploratory Data Analysis ✓

#### Step 4.1: Run Jupyter Notebook
```bash
jupyter notebook notebooks/01_eda.ipynb
```

**Analysis includes:**
- Class distribution visualization
- Amount distribution (fraud vs legitimate)
- Correlation analysis
- Auto-generated EDA report

#### Step 4.2: Generate Auto EDA Report
```python
# Run in notebook
from ydata_profiling import ProfileReport
profile = ProfileReport(df, title="Fraud Detection EDA")
profile.to_file("../reports/eda_report.html")
```

**Expected Output:**
- File: `reports/eda_report.html`
- Interactive HTML report with all statistics

---

### Phase 5: Feature Engineering ✓

#### Step 5.1: Run Feature Engineering
```bash
python src/feature_engineering.py
```

**What it does:**
- ✅ Create time features (Hour, Day)
- ✅ Scale Amount feature
- ✅ Split train/test (70/30)
- ✅ Apply SMOTE to training data
- ✅ Save processed datasets

**Expected Output:**
- Files: `data/processed/train.csv`, `data/processed/test.csv`
- Scaler: `models/scaler.pkl`
- Balanced training set

**Verify Balance:**
```bash
python -c "import pandas as pd; df=pd.read_csv('data/processed/train.csv'); print(df['Class'].value_counts())"
```

---

### Phase 6: Model Training ✓

#### Step 6.1: Start MLflow UI (Optional)
```bash
# In a separate terminal
mlflow ui
# Open http://localhost:5000
```

#### Step 6.2: Train All Models
```bash
python src/train.py
```

**Models trained:**
1. Logistic Regression (baseline)
2. XGBoost (primary)
3. Random Forest
4. Isolation Forest

**Expected Output:**
- Model files in `models/`:
  - `logistic_regression.pkl`
  - `xgboost.pkl`
  - `random_forest.pkl`
  - `isolation_forest.pkl`
- MLflow experiments in `mlruns/`

**Training time:** ~5-10 minutes

---

### Phase 7: Model Evaluation ✓

#### Step 7.1: Evaluate Models
```bash
python src/evaluate.py
```

**Metrics calculated:**
- PR-AUC (Primary metric)
- F1 Score
- ROC-AUC
- Recall @ 90% Precision
- Confusion matrices

**Expected Output:**
- `reports/metrics.json` - All metrics
- `reports/pr_curves.png` - PR curves comparison
- `reports/confusion_matrices.png` - Confusion matrices

#### Step 7.2: Review Results
```bash
# View metrics
cat reports/metrics.json

# Or in Python
python -c "import json; print(json.dumps(json.load(open('reports/metrics.json')), indent=2))"
```

**Expected Performance:**
| Model | PR-AUC | F1 Score |
|-------|--------|----------|
| XGBoost | ~0.85 | ~0.82 |
| Random Forest | ~0.83 | ~0.80 |
| Logistic Regression | ~0.75 | ~0.72 |

---

### Phase 8: Deployment ✓

#### Step 8.1: Test Prediction Script
```bash
python src/predict.py
```

#### Step 8.2: Start FastAPI Server
```bash
# Local development
uvicorn api.main:app --reload

# Production
uvicorn api.main:app --host 0.0.0.0 --port 8000
```

**API Endpoints:**
- `GET /` - API info
- `GET /health` - Health check
- `POST /predict` - Fraud prediction

#### Step 8.3: Test API
```bash
# Health check
curl http://localhost:8000/health

# Prediction
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d @test_transaction.json
```

**Create test_transaction.json:**
```json
{
  "Time": 12345,
  "V1": -1.359807,
  "V2": -0.072781,
  "V3": 2.536347,
  "V4": 1.378155,
  "V5": -0.338321,
  "V6": 0.462388,
  "V7": 0.239599,
  "V8": 0.098698,
  "V9": 0.363787,
  "V10": 0.090794,
  "V11": -0.551600,
  "V12": -0.617801,
  "V13": -0.991390,
  "V14": -0.311169,
  "V15": 1.468177,
  "V16": -0.470401,
  "V17": 0.207971,
  "V18": 0.025791,
  "V19": 0.403993,
  "V20": 0.251412,
  "V21": -0.018307,
  "V22": 0.277838,
  "V23": -0.110474,
  "V24": 0.066928,
  "V25": 0.128539,
  "V26": -0.189115,
  "V27": 0.133558,
  "V28": -0.021053,
  "Amount": 149.62
}
```

#### Step 8.4: Docker Deployment
```bash
# Build image
docker build -t fraud-detection -f docker/Dockerfile .

# Run container
docker run -p 8000:8000 fraud-detection

# Test
curl http://localhost:8000/health
```

---

### Phase 9: Monitoring ✓

#### Step 9.1: Run Drift Detection
```bash
python monitoring/drift_check.py \
  --reference data/processed/train.csv \
  --current data/processed/test.csv
```

**Expected Output:**
- `reports/drift_report.html` - Drift analysis
- `reports/drift_tests.html` - Test results

#### Step 9.2: Review Drift Reports
```bash
# Open in browser
start reports/drift_report.html  # Windows
open reports/drift_report.html   # Mac
xdg-open reports/drift_report.html  # Linux
```

---

### Phase 10: Git Push ✓

#### Step 10.1: Initialize Git
```bash
git init
git add .
git commit -m "Initial commit: Complete fraud detection pipeline"
```

#### Step 10.2: Push to GitHub
```bash
git branch -M main
git remote add origin https://github.com/SrinathMLOps/FraudDetectionClassificationImbalance.git
git push -u origin main
```

---

## 🎯 Quick Start (All Steps)

```bash
# 1. Setup
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 2. Data Pipeline
python src/data_ingest.py
python src/data_cleaning.py
python src/feature_engineering.py

# 3. Training & Evaluation
python src/train.py
python src/evaluate.py

# 4. Deployment
uvicorn api.main:app --reload

# 5. Monitoring
python monitoring/drift_check.py --reference data/processed/train.csv --current data/processed/test.csv
```

---

## 🔍 Troubleshooting

### Issue: Kaggle API not working
**Solution:** Download manually from Kaggle website

### Issue: Out of memory during SMOTE
**Solution:** Reduce `smote_ratio` in `configs/config.yaml`

### Issue: Models not found during prediction
**Solution:** Run `python src/train.py` first

### Issue: Port 8000 already in use
**Solution:** Use different port: `uvicorn api.main:app --port 8001`

---

## 📊 Expected Timeline

| Phase | Time |
|-------|------|
| Setup | 10 min |
| Data Download | 5 min |
| Data Cleaning | 2 min |
| EDA | 15 min |
| Feature Engineering | 3 min |
| Model Training | 10 min |
| Evaluation | 2 min |
| Deployment | 5 min |
| **Total** | **~50 min** |

---

## ✅ Final Verification

Run this script to verify everything:

```bash
python -c "
import os
from pathlib import Path

checks = {
    'Data': Path('data/raw/creditcard.csv').exists(),
    'Cleaned': Path('data/processed/cleaned_data.csv').exists(),
    'Train': Path('data/processed/train.csv').exists(),
    'Models': Path('models/xgboost.pkl').exists(),
    'Metrics': Path('reports/metrics.json').exists(),
}

for name, status in checks.items():
    print(f'{'✅' if status else '❌'} {name}')
"
```

All checks should show ✅
