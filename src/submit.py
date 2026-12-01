"""Build submission.csv from test predictions."""
import pandas as pd


def build_submission(preds: pd.Series, base_rate: float) -> pd.DataFrame:
    """Return an `id,target` frame covering all 2,904 users.

    The placeholder user (SENTINEL) gets the base rate, not a model prediction.
    """


def write_submission(df: pd.DataFrame, name: str) -> None:
    """Write df to submissions/<name>.csv."""
