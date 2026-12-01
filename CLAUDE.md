# Churn Prediction 26/27 — project context

Kaggle class competition (`churn-prediction-26-27`, private): predict churn for users of a
music-streaming service. Two-person project. The goal is a well-organised, defensible repo,
not just leaderboard score. Both of us write the notebooks ourselves.

## Data (never commit — 737 MB)

| file | rows | note |
|---|---|---|
| `data/raw/train.parquet` | 17,499,636 | 19,140 users. Event log, one row per interaction. |
| `data/raw/test.parquet` | 4,393,179 | 2,904 users. |
| `data/raw/Example_submission.csv` | 2,904 | columns `id`,`target`; `id` is the test `userId`. |

Window: 2018-10-01 → 2018-11-20.

GitHub rejects files over 100 MB; `data/` and `*.parquet` are gitignored. Only
`data/raw/.gitkeep` and `data/raw/README.md` are tracked.

## Leads to verify

Open questions — not answers. We want to prove these ourselves before relying on them.

- There is no target column. How is churn recorded in the event log?
- Do the same page values appear in both train and test?
- Could any feature encode the label by construction rather than predict it?
- Are train and test users comparable, or does one group differ systematically?
- Are there users in test with no usable history?

## Tooling gotchas

- **DuckDB reserved words**: `error`, `location`, `rows`, `both` cannot be used as column
  aliases. Prefix with `n_` (`n_error`) or rename (`loc`).
- **Memory**: 17M rows will not fit comfortably in RAM. Set DuckDB's `memory_limit` and a
  `temp_directory` so queries spill to disk instead of OOM.

## Environment

Python 3.13 was used (3.11+ should work). `pip install -r requirements.txt` — `pyarrow` is
required for `pd.read_parquet`.

## Repo layout

```
README.md
CLAUDE.md
.gitignore
.vscode/settings.json
requirements.txt
data/raw/.gitkeep
data/raw/README.md        (the three data files live here, gitignored)
notebooks/01_eda.ipynb
notebooks/02_features.ipynb
notebooks/03_models.ipynb
```

Notebook outputs are kept in git (no stripping). If you only ran a notebook without
changing it, `git checkout <notebook>` rather than committing the output churn.

## Status

Nothing analysed yet. Next: `01_eda.ipynb`.
