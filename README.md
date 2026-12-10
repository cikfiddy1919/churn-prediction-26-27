# Churn Prediction 26/27

Kaggle competition `churn-prediction-26-27`: predict churn for 2,904 users of a music
streaming service from 17.5M event-log rows.

## Findings

- **Task:** predict which users cancel in the 10 days after 2018-11-20; scored by balanced accuracy.
- **Design:** each training row is a (user, cut-off) pair. Features use only events before the cut-off; the label is a cancellation in the next 10 days. Six cut-offs, every 5 days from 16 Oct to 10 Nov. Folds are grouped by user so a user is never in both train and validation.
- **Model:** LightGBM tuned with Optuna, 5 seeds averaged, 39 features (rates, trends, session shape). Cross-validated AUC about 0.75, balanced accuracy about 0.69. The threshold is the one that maximises balanced accuracy on out-of-fold predictions.
- **What did not help:** class weights, extra feature families, fixed time windows, blending with Extra Trees (+0.002 AUC, within noise).
- **Leaderboard:** scores of 0.68 to 0.69 for all versions. With about 150 churners in the test set the public score has a noise of roughly ±0.02, so the versions cannot be told apart.
- **Open question:** the model flags about 47% of test users but about 33% in cross-validation. Test users have longer history and more recent activity. Flagging 35% instead scored 0.689 (no clear difference).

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
| `.gitignore` | keeps the data files and the venv out of git |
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
| 2026-12-03 | David& Kim| LightGBM tuned, 3 cut-offs | 39 | 0.752 | 0.68198 |
| 2026-12-10 | David & Kim | LightGBM tuned, 6 cut-offs, 5 seeds | 39 | 0.750 | 0.68495 |
| 2026-12-10 | David & Kim | same, flag 35% of test users | 39 | 0.750 | 0.68866 |

## Working together

- One person per notebook, agreed before you start.
- `git pull` before you start, `git push` when you stop.
- If you only ran a notebook without changing it, discard the output churn with
  `git checkout <notebook>` instead of committing it.
