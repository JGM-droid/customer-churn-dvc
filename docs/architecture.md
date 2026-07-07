# Architecture Overview

This project demonstrates a reproducible ML workflow where code and large artifacts are versioned separately:
- GitHub stores source code and DVC pointer files.
- DVC remote stores large artifacts such as dataset and model files.
- Local scripts generate data and train a baseline churn model.

## System Diagram

```text
                 GitHub Repository
        (code + .dvc pointer metadata)
                         │
                         │ git clone
                         ▼
                Local Working Directory
                         │
        ┌────────────────┴────────────────┐
        │                                 │
        ▼                                 ▼
src/generate_data.py                src/train.py
        │                                 │
        ▼                                 ├──────────────► models/churn_model.pkl
data/raw/customers.csv                    │
        │                                 └──────────────► metrics/results.json
        │
        ├── dvc add ──► data/raw/customers.csv.dvc
        │
        └── dvc push / dvc pull ◄──────► DVC Remote (C:\tmp\dvc-remote)
```

## Artifact Flow
1. Data is generated as `data/raw/customers.csv`.
2. `dvc add` creates a pointer file (`customers.csv.dvc`) and tracks the artifact in DVC.
3. `dvc push` uploads tracked artifacts to the configured DVC remote.
4. Teammates run `git clone` and `dvc pull` to restore matching artifact versions.
5. Training produces `models/churn_model.pkl` and `metrics/results.json`.

This architecture keeps Git history lightweight while preserving reproducibility for ML collaboration.

## Note on Remote Configuration
The configured DVC remote (`C:\tmp\dvc-remote`) is local-machine storage for demonstration and learning purposes. In team or production settings, a shared remote (for example, cloud object storage) is typically used.
