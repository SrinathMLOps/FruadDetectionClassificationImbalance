# Fraud Detection Makefile

.PHONY: help setup install data clean train evaluate api docker test

help:
	@echo "Fraud Detection - Available Commands:"
	@echo "  make setup      - Create virtual environment"
	@echo "  make install    - Install dependencies"
	@echo "  make data       - Download and process data"
	@echo "  make train      - Train all models"
	@echo "  make evaluate   - Evaluate models"
	@echo "  make api        - Start FastAPI server"
	@echo "  make docker     - Build and run Docker container"
	@echo "  make mlflow     - Start MLflow UI"
	@echo "  make pipeline   - Run complete pipeline"
	@echo "  make test       - Run tests"
	@echo "  make clean      - Clean generated files"

setup:
	python -m venv venv
	@echo "✅ Virtual environment created"
	@echo "Activate with: source venv/bin/activate (Linux/Mac) or venv\\Scripts\\activate (Windows)"

install:
	pip install --upgrade pip
	pip install -r requirements.txt
	@echo "✅ Dependencies installed"

data:
	python src/data_ingest.py
	python src/data_cleaning.py
	python src/feature_engineering.py
	@echo "✅ Data pipeline completed"

train:
	python src/train.py
	@echo "✅ Models trained"

evaluate:
	python src/evaluate.py
	@echo "✅ Models evaluated"

api:
	uvicorn api.main:app --reload --host 0.0.0.0 --port 8000

mlflow:
	mlflow ui

pipeline:
	python run_pipeline.py

docker:
	docker build -t fraud-detection -f docker/Dockerfile .
	docker run -p 8000:8000 fraud-detection

docker-compose:
	docker-compose up -d

test:
	pytest tests/ -v

clean:
	rm -rf data/processed/*.csv
	rm -rf models/*.pkl
	rm -rf reports/*.html reports/*.png reports/*.json
	rm -rf mlruns/
	rm -rf __pycache__ src/__pycache__ api/__pycache__
	@echo "✅ Cleaned generated files"

all: install data train evaluate
	@echo "✅ Complete pipeline executed"
