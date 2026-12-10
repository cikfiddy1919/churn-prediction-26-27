# Churn Prediction 26/27

Kaggle competition `churn-prediction-26-27`. We predict which of 2,904 users of a music
streaming service will churn, using a log of 17.5M user actions (songs played, pages visited, etc.).

**Churn** means the user confirms the cancellation of their account.
**Score:** balanced accuracy on 0/1 predictions (1 = will churn).

## What we found

- **The question:** which users will cancel in the 10 days after 20 November 2018, the last day of the data.
- **How we trained:** churners' logs stop when they cancel, so we can't just use their full history. Instead we pretend it is an earlier date, build features only from what happened before that date, and check who cancelled in the next 10 days. We repeat this for 6 dates, every 5 days from 16 October to 10 November.
- **Fair testing:** a user never appears in both the training part and the checking part of cross-validation.
- **Final model:** LightGBM, tuned with Optuna and trained 5 times with different random seeds, then averaged. It uses 39 features (activity rates, trends, session habits).
- **Turning probabilities into 0/1:** we picked the cut-off score that gave the best balanced accuracy on data the model had not seen during training.
- **Scores:** cross-validation AUC 0.75, balanced accuracy 0.69. Kaggle score 0.68 to 0.69.
- **What did not help:** class weights, extra feature families, fixed time windows, and mixing LightGBM with Extra Trees (+0.002 AUC, too small to matter).
- **Why our versions all score the same on Kaggle:** the test set has only about 150 churners, so any difference under 0.02 is luck.
- **Open question:** the model flags 47% of test users as churners but only 33% in training. Test users have longer histories and were active more recently, but we checked history length and long-silent users and neither explains it, so the cause is unknown. Flagging only 35% scored 0.689, no real difference.

## Setup

```bash
git clone git@github.com:cikfiddy1919/churn-prediction-26-27.git
cd churn-prediction-26-27
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

On macOS, LightGBM also needs a system library: `brew install libomp`.

Put the Kaggle data in `data/raw/`. Never commit it: the files are too big for GitHub.
Download them from the competition's **Data** tab, or with the Kaggle CLI
(`pip install kaggle`, your API token in `~/.kaggle/kaggle.json`, and you must have joined the competition):

```bash
kaggle competitions download -c churn-prediction-26-27 -p data/raw
unzip data/raw/*.zip -d data/raw && rm data/raw/*.zip
```

## What's in the repo

| path | what it is |
|---|---|
| `README.md` | this file |
| `.gitignore` | keeps data files and the virtual environment out of git |
| `requirements.txt` | Python packages to install |
| `.vscode/settings.json` | hides clutter folders in VS Code |
| `data/raw/` | the three Kaggle files (not in git) |
| `data/processed/` | files created by notebooks 02 and 03 (not in git) |
| `submissions/` | the final file we submitted to Kaggle |
| `notebooks/` | the three notebooks, run in order |

## How to run it

Run the notebooks in this order. Each one uses what the previous one saved.

1. `01_eda.ipynb`: look at the data, check its quality, define churn, compare train and test.
2. `02_features.ipynb`: build one row per user with their features and label. Saves `train_panel.parquet` and `test_features.parquet` in `data/processed/`.
3. `03_models.ipynb`: train and compare models, pick the best one. Saves `submission.csv` and `submission_flag35.csv` (35% of users flagged) in `data/processed/`. A copy of the final file is kept in `submissions/`.

`data/processed/` is not in git. After cloning, or after a pull that changes notebook 02, run 02 again before 03.

## Results

**Models compared (cross-validation)**

| model | AUC | balanced accuracy |
|---|---|---|
| Logistic regression | 0.724 | 0.667 |
| Extra Trees (tuned) | 0.749 | 0.690 |
| **LightGBM (tuned, 5 seeds), final model** | **0.750** | **0.687** |
| LightGBM + Extra Trees mixed | 0.752 | 0.690 |

We kept LightGBM alone. The mix is only 0.002 better, which is within the normal variation between folds (about 0.006).

**Kaggle submissions**

| date | model | CV AUC | Kaggle score |
|---|---|---|---|
| 2026-12-03 | LightGBM tuned, 3 dates | 0.752 | 0.68198 |
| 2026-12-10 | LightGBM tuned, 6 dates, 5 seeds | 0.750 | 0.68495 |
| 2026-12-10 | same, 35% of users flagged | 0.750 | 0.68866 |

All by David & Kim, with 39 features.

**Final submission:** `submissions/v2_flag35_0.68866_FINAL.csv` (Kaggle score 0.68866), made by `03_models.ipynb` and marked with the git tag `final-submission`. We kept the version that flags 35% of users because cross-validation puts the best share of flagged users near 33%. Its lead over the other version (+0.004) is within the noise of the leaderboard.

## Working together

- Agree on who works on which notebook before starting.
- `git pull` before you start, `git push` when you stop.
- If you only ran a notebook without changing it, undo the output changes with `git checkout <notebook>` instead of committing them.
