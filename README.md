# Customer Churn Prediction with Git & DVC

This project demonstrates a reproducible machine learning workflow using Git and Data Version Control (DVC). It shows how datasets, model artifacts, and source code can be versioned independently while maintaining full reproducibility across development environments.

The project uses a synthetic customer churn dataset and a simple rule-based model to demonstrate MLOps best practices rather than advanced machine learning techniques.

## Recruiter Snapshot
- Objective: Demonstrate end-to-end reproducibility for an ML project using Git + DVC.
- Scope: Baseline rule-based churn model (intentionally simple).
- Outcome: Teammates can clone the repo, run `dvc pull`, and reproduce the same data/model state.

## Business / ML Problem
Customer churn prediction helps identify customers who are likely to leave a service, enabling retention strategies.

In this project, churn is predicted from synthetic customer features using a baseline rule-based approach. The objective is to show an end-to-end, reproducible ML pipeline with versioned data and model artifacts.

## What This Project Demonstrates
- Generating and using a synthetic churn dataset for experimentation.
- Separating responsibilities between Git and DVC.
- Tracking raw data and trained model artifacts with DVC.
- Training a baseline churn model from data/raw/customers.csv.
- Saving evaluation metrics to metrics/results.json.
- Saving the model artifact to models/churn_model.pkl.
- Reproducing results via git clone + dvc pull.

## Technologies Used
- Python
- Git
- GitHub
- DVC
- CSV
- JSON

## Project Structure

```text
customer-churn-dvc/
|
├── data/
│   ├── raw/
│   └── processed/
├── models/
├── metrics/
├── src/
│   ├── generate_data.py
│   └── train.py
├── notebooks/
├── tests/
├── configs/
├── .dvc/
├── .gitignore
└── README.md
```

## Reproducibility Workflow
1. Clone the repository with Git.
2. Pull tracked data/model artifacts from DVC remote.
3. Run the training script to regenerate metrics and model output.

DVC remote is configured as a local Windows folder:
- C:\tmp\dvc-remote

This setup demonstrates how teammates can reproduce the same project state with source from Git and artifacts from DVC.

## Commands

```bash
pip install dvc
dvc pull
python src/train.py data/raw/customers.csv
```

Optional: regenerate synthetic data before training.

```bash
python src/generate_data.py 5000 data/raw/customers.csv
```

## Workflow Diagram

```text
Synthetic Data
	│
	▼
generate_data.py
	│
	▼
customers.csv
	│
   dvc add
	│
	▼
customers.csv.dvc
	│
	▼
train.py
	│
	├────────► churn_model.pkl
	│
	└────────► results.json
```

## Git vs DVC Responsibilities
### Git tracks
- Source code (for example, training and data-generation scripts).
- Configuration and project structure.
- DVC pointer files (such as .dvc metadata files).

### DVC tracks
- Raw dataset artifacts (for example, data/raw/customers.csv).
- Model artifacts (for example, models/churn_model.pkl).
- Artifact versions and storage location metadata.

This separation keeps the repository lightweight while preserving reproducibility for ML assets.

## Why DVC?
Git is excellent for tracking source code but is not designed to efficiently version large datasets or machine learning model artifacts.

DVC complements Git by storing large files separately while keeping lightweight pointer files inside the repository. This allows ML teams to reproduce experiments without bloating Git history.

## Documentation
- DVC workflow details: [docs/dvc_workflow.md](docs/dvc_workflow.md)
- Recruiter-facing project summary: [docs/project_summary.md](docs/project_summary.md)

## Current Model Metrics

| Metric | Value |
|---------|------:|
| Accuracy | 0.682 |
| Precision | 0.3964 |
| Recall | 0.4269 |

> This baseline model is intentionally simple and exists to demonstrate reproducible ML workflows rather than maximize predictive performance.

## Future Improvements
- Replace the rule-based model with a scikit-learn model.
- Add MLflow for experiment tracking.
- Configure an Amazon S3 DVC remote.
- Add GitHub Actions CI/CD.
- Add automated testing and data validation.

This repository is a reproducible MLOps workflow demo, not a production churn modeling system.
