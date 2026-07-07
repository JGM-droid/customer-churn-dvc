# DVC Workflow in This Project

## Git vs DVC Responsibilities
Git tracks source code, project configuration, and DVC pointer files (for example, `.dvc` files and `dvc.yaml` in larger pipelines).

DVC tracks large ML artifacts such as datasets and model files. In this repository, that includes the raw customer dataset and trained model artifact.

## How Core DVC Commands Work
### `dvc add`
`dvc add` registers a data or model artifact with DVC.
- It creates a lightweight pointer file (such as `customers.csv.dvc`).
- The large file itself is no longer intended to be versioned directly by Git.

### `dvc push`
`dvc push` uploads DVC-tracked artifacts from local cache to the configured remote storage.
- This makes datasets/model versions available to teammates.
- In this project, the remote is configured as a local Windows folder (`C:\tmp\dvc-remote`) for demonstration.

### `dvc pull`
`dvc pull` downloads required artifacts from remote storage into a local workspace.
- After `git clone`, this restores the exact dataset/model versions referenced by the repository.
- This is the key to reproducible setup across machines.

## Why This Supports Reproducible ML Collaboration
This workflow separates concerns cleanly:
- Git handles code history and collaboration.
- DVC handles heavy artifact versioning.

As a result, collaborators can:
1. Clone code from Git.
2. Retrieve matching data/model artifacts with `dvc pull`.
3. Re-run training and evaluation using consistent inputs.

This project intentionally uses a simple baseline model to keep focus on reproducibility and MLOps workflow fundamentals.
