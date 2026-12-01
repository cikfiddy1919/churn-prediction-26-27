# Churn Prediction 26/27 — project context

Kaggle class competition (private): predict churn for users of a music-streaming service.
Two-person project. Goal is a well-organised, defensible repo, not just leaderboard score.

## Data (never commit — 737 MB)

| file | rows | note |
|---|---|---|
| `train.parquet` | 17,499,636 | 19,140 users. Event log, one row per interaction. |
| `test.parquet` | 4,393,179 | 2,904 users. Zero user overlap with train. |
| `Example_submission.csv` | 2,904 | columns `id`,`target`; `id` is the test `userId`. |
| `cache/` | — | user-level aggregates, regenerable, gitignored |

Window: 2018-10-01 → 2018-11-20 00:00:00. Treat `2018-11-20 00:00:00` as "now".

## The five facts that drive every decision

1. **No `target` column.** Label is derived: `page == 'Cancellation Confirmation'`.
   4,271 / 19,140 train users = 22.31%. Cancellation is terminal — zero events follow it.
2. **Test contains zero cancellation events.** Test users were selected for being alive at
   the cut-off; their label comes from a period not shipped with the data.
3. **Recency is a leakage trap.** Because a churner's log stops at cancellation,
   `recency_days` scores AUC 0.874 on the naive label — that is the label read backwards.
   Test median recency is 3 days, so every test user looks like a survivor.
   A model built on it tops local CV and dies on the leaderboard.
4. **Use an observation cut-off.** Features strictly before `T`, label = cancelled in
   `[T, END]`, population = users active in the 14 days before `T` and not yet cancelled.
   Base rates: 3.6% @ 7d, 7.2% @ 14d, 10.6% @ 21d (~0.5%/day hazard).
   Honest single-feature ceiling ≈ 0.70 AUC. Expect CV AUC 0.72–0.78, NOT 0.95.
5. **One latent factor.** The nine "best" honest features (`n_events`, `n_sessions`,
   `n_songs`, `listen_hours`, `n_uniq_songs`, …) correlate 0.98–1.00. It is all *volume*.
   Churn by volume decile climbs monotonically 1.3% → 16.5%. New features must be
   orthogonal to volume to earn their place — `thumbs_down_rate` (0.58) is the best of them.

## Gotchas that will bite

- **Placeholder user `1261737`**: all 653,681 logged-out/guest rows in test are filed under
  this one fabricated id, with null gender/name/location/userAgent. It appears in no
  logged-in row, and it IS one of the 2,904 submission rows. Exclude it from every
  aggregate; predict the base rate for it at submission time.
- **Train and test were filtered differently.** Train keeps only `auth='Logged In'`
  (+ 4,271 `Cancelled` rows); test still carries `Logged Out` / `Guest`. Compute every
  feature with `auth = 'Logged In'` on both sides or the features mean different things.
- **Covariate shift is real.** Test users average 1.41× the logged-in events of train users.
  If your test predictions average ~22%, you have rebuilt the leaky model.
- **`__index_level_0__`** is a leftover pandas index. 3,768,829 positions are missing but in
  only three contiguous blocks — whole user chunks dropped, not per-row censoring.
  Drop the column for modelling; it is useful only as a forensic audit.
- **DuckDB reserved words**: `error`, `location`, `rows`, `both` cannot be used as column
  aliases. Prefix with `n_` (`n_error`) or rename (`loc`).
- **Metric is unknown** — the competition page is private. Sample submission has hard 0/1.
  Keep scoring metric-agnostic (report AUC *and* F1-at-threshold) until confirmed.
  To recover the test positive rate: submit all-zeros then all-ones. For accuracy the two
  scores give it directly; for F1 an all-ones score `f` implies a rate of `f / (2 - f)`.

## Conventions

- Logic lives in `src/`, notebooks import from it. Never maintain two copies of a feature.
- Heavy aggregations go through the `cached()` helper → `cache/*.parquet`. Delete the
  folder to force a rebuild. A full pass over train is ~15s with DuckDB.
- DuckDB over pandas for anything touching the raw log; set `memory_limit` and a
  `temp_directory` so 17M rows spill instead of OOM.
- Fold assignment is `GroupKFold` on `userId`, generated once and saved — both of us score
  on identical splits. Stacking several cut-offs puts one user in several rows; they must
  all land in the same fold.
- Every experiment appends one row to `experiments/results.csv`. Track the CV→LB gap; a
  widening gap means leakage came back.
- Notebooks commit with outputs stripped (`nbstripout`). The readable EDA lives at
  `reports/01_eda.html`.

## Environment

`pip install duckdb pandas numpy matplotlib pyarrow scikit-learn lightgbm`
(`pyarrow` is required — the cache layer uses `pd.read_parquet`.)

## Status

- [x] Phase 1 — EDA complete. See `Kaggle.ipynb` (54 cells, 8 figures) and `PLAN.md`.
- [ ] Phase 0 — repo scaffolding + GitHub (not started)
- [ ] Phase 2 — feature pipeline into `src/features.py`
- [ ] Phase 3 — validation harness (do this BEFORE any model)
