# Project plan — Churn Prediction 26/27

Two people. Target: a repo that is easy to read, easy to rerun, and easy to defend.
Phase 3 is the centrepiece of the defence — read the "why" note there before reordering.

## Target repo layout

```
churn-prediction-26-27/
├── README.md               problem, headline findings, how to run, results table
├── CLAUDE.md               project context for Claude Code
├── PLAN.md                 this file
├── .gitignore              data/, cache/, submissions/, .ipynb_checkpoints
├── requirements.txt        pinned deps
├── data/
│   ├── raw/                gitignored — train/test.parquet, Example_submission.csv
│   ├── interim/            gitignored — user-level aggregate cache
│   └── processed/          gitignored — model-ready tables
├── src/
│   ├── config.py           paths, cut-off dates, seeds, SENTINEL id
│   ├── data.py             download from Kaggle, load raw
│   ├── features.py         feature_sql + cutoff_dataset
│   ├── validation.py       GroupKFold folds, metrics, threshold search
│   ├── models.py           model zoo, fit/predict
│   └── submit.py           build submission.csv
├── notebooks/
│   ├── 01_eda.ipynb        done
│   ├── 02_features.ipynb
│   └── 03_results.ipynb
├── experiments/results.csv one row per run — committed, the audit trail
├── reports/
│   ├── 01_eda.html         rendered EDA, readable without running anything
│   └── final_report.md
└── tests/test_features.py  sanity assertions
```

## Phases

### Phase 0 — Setup
Repo, structure, `.gitignore`, `requirements.txt`, Kaggle download script, collaborator
added, `nbstripout` configured. Without nbstripout every notebook rerun is a 500-line
diff and merge conflicts become constant.

### Phase 1 — EDA ✅ done
Move `Kaggle.ipynb` → `notebooks/01_eda.ipynb`, export `reports/01_eda.html`,
lift findings into `README.md`.

### Phase 2 — Feature pipeline
Port `feature_sql` / `cutoff_dataset` out of the notebook into `src/features.py`.
Build the stacked multi-cut-off training table (Oct 30 / Nov 6 / Nov 13).
Tests: no feature reads data at or after its own cut-off; no user split across folds.

### Phase 3 — Validation harness — BEFORE any model
`GroupKFold` on `userId`, folds saved to disk so both of us score on identical splits.
A `score()` returning AUC *and* F1-at-tuned-threshold, since the metric is unconfirmed.

**Why first:** the whole competition punishes a model validated the obvious way. Building
the honest harness before fitting anything is the thing you will be asked about, and the
thing most submissions get wrong. It is also the answer to "how do you know your model
generalises?"

### Phase 4 — Baselines
Majority class → single-feature volume → logistic regression on ~10 features.
Plus the two probe submissions (all-zeros, all-ones) to recover the test positive rate.

### Phase 5 — Model experiments
LightGBM, XGBoost, CatBoost, plus a regularised linear model kept for interpretability.
Every run appends to `experiments/results.csv`: date, author, feature set, params,
CV mean ± std, LB score. Watch the CV→LB gap.

### Phase 6 — Interpretation & error analysis
Permutation importance, SHAP, calibration curve, where the model fails and on whom.
Answers "why did it predict that?", which is the question that actually gets asked.

### Phase 7 — Submission & Kaggle writeup
`src/submit.py`, then a public Kaggle notebook version of the EDA
(paths become `/kaggle/input/...`, the cache layer comes out).

### Phase 8 — Final report
Problem → data → the leakage finding → validation design → models → results → limitations.
The leakage discovery is the strongest result in this project. Structure the report so it
is the centrepiece, not a footnote.

## Collaboration

Branch per task (`feat/features-pipeline`), PR into `main`, each reviews the other's.
Suggested split so you are rarely in the same files:
- **A** — features + validation (`src/features.py`, `src/validation.py`, tests)
- **B** — models + experiment tracking (`src/models.py`, `experiments/`, reports)

## Defence checklist

Be able to answer, in one or two sentences each:
1. Why this validation scheme, and what breaks without it?
2. Why this metric, and how was the threshold chosen?
3. Why this model over the simpler one — and by how much?
4. What is the CV→LB gap, and what explains it?
5. What is the single biggest weakness, and what would you do with another week?
