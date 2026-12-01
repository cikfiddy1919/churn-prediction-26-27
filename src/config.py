"""Project-wide constants: paths, cut-off dates, seeds, the sentinel id.

Single source of truth. Notebooks and the other modules import from here so that
no constant is ever defined twice. Constants only — no logic.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = ROOT / "data" / "raw"          # train.parquet, test.parquet, Example_submission.csv
DATA_INTERIM = ROOT / "data" / "interim"  # user-level aggregate cache (regenerable)
DATA_PROCESSED = ROOT / "data" / "processed"  # model-ready tables
SUBMISSIONS = ROOT / "submissions"
EXPERIMENTS_CSV = ROOT / "experiments" / "results.csv"
FOLDS_PATH = DATA_PROCESSED / "folds.parquet"  # saved GroupKFold assignment

END = "2018-11-20 00:00:00"        # log ends here; treated as "now"
CUTOFFS = {                        # cut-off -> horizon in days
    "2018-10-30 00:00:00": 21,
    "2018-11-06 00:00:00": 14,
    "2018-11-13 00:00:00": 7,
}
ACTIVE_WINDOW_DAYS = 14            # population: active in the 14 days before T

SENTINEL = "1261737"               # placeholder id for all logged-out/guest test rows
SEED = 42
N_FOLDS = 5
