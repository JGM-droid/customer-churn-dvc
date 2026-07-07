# Contributing

Thanks for contributing to this reproducible MLOps demo project.

## Project Setup
1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies.
4. Pull DVC-tracked artifacts.

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Pull DVC Artifacts

```bash
dvc pull
```

This downloads DVC-tracked files (dataset/model artifacts) referenced by the repository.

## Run Training

```bash
python src/train.py data/raw/customers.csv
```

Expected outputs:
- `models/churn_model.pkl`
- `metrics/results.json`

## Optional: Regenerate Synthetic Data

```bash
python src/generate_data.py 5000 data/raw/customers.csv
```

## Important Git vs DVC Note
- Git tracks source code and DVC metadata/pointer files.
- DVC tracks large datasets and model artifacts.

Please do not commit raw data or model binary files directly to Git when they should be tracked via DVC.
