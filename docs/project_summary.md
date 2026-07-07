# Project Summary (Recruiter Version)

## Problem
Customer churn prediction is a common business problem: identify customers likely to leave so teams can prioritize retention actions.

## Tools Used
- Python
- Git
- GitHub
- DVC
- CSV/JSON artifacts

## Workflow
1. Generate synthetic churn data (`src/generate_data.py`).
2. Track dataset/model artifacts with DVC.
3. Train a baseline rule-based model (`src/train.py`).
4. Save model artifact (`models/churn_model.pkl`) and metrics (`metrics/results.json`).
5. Reproduce project state using `git clone` + `dvc pull`.

## What This Demonstrates
- Practical Git + DVC separation of responsibilities.
- Artifact versioning for datasets and models.
- Reproducible ML collaboration setup for teammates.

This repository is an MLOps workflow demo, not a production-grade churn modeling system.

## Future Improvements
- Replace rule-based logic with a scikit-learn baseline.
- Add MLflow experiment tracking.
- Move DVC remote to cloud storage (for example, Amazon S3).
- Add CI/CD checks and automated tests.
