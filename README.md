# Churn Prediction 26/27

Kaggle competition `churn-prediction-26-27`: predict churn for 2,904 users of a music
streaming service from 17.5M event-log rows.

## Findings

(filled in as we go)

## Setup

```bash
git clone git@github.com:cikfiddy1919/churn-prediction-26-27.git
cd churn-prediction-26-27
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Then download the data from Kaggle into `data/raw/` (gitignored — never commit it).
Either grab the files by hand from the competition's **Data** tab, or use the Kaggle CLI
(`pip install kaggle`, API token in `~/.kaggle/kaggle.json`, and you must have joined the
competition):

```bash
kaggle competitions download -c churn-prediction-26-27 -p data/raw
unzip data/raw/*.zip -d data/raw && rm data/raw/*.zip
```

## Repo map

| path | what it is for |
|---|---|
| `README.md` | this file: problem, setup, map, results |
| `CLAUDE.md` | project context and open questions for Claude Code |
| `.gitignore` | keeps data, caches and the venv out of git |
| `requirements.txt` | pinned Python dependencies |
| `.vscode/settings.json` | hides `.venv`, `__pycache__`, `.ipynb_checkpoints` in the explorer |
| `data/raw/` | the three Kaggle files go here (gitignored; only the placeholders are tracked) |
| `notebooks/` | the analysis, one notebook per stage — see below |

## Notebook order

1. `01_eda.ipynb` — explore the files, check data quality, define the target, compare train and test, move from events to users.
2. `02_features.ipynb` — build the per-user, model-ready table, design the cut-offs, assign CV folds, save to `data/processed/`.
3. `03_models.ipynb` — baselines, gradient boosting, compare on CV, pick one, build `submission.csv`.

## Results

| date | author | model | features | CV AUC | LB score |
|---|---|---|---|---|---|

## Working together

- One person per notebook, agreed before you start.
- `git pull` before you start, `git push` when you stop.
- If you only ran a notebook without changing it, discard the output churn with
  `git checkout <notebook>` instead of committing it.
