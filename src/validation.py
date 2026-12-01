"""Validation harness: leak-free folds, metrics, threshold search.

Built BEFORE any model. Folds are GroupKFold on userId, generated once and saved so
both teammates score on identical splits.
"""
import numpy as np
import pandas as pd


def make_folds(user_ids: pd.Series, n_splits: int, seed: int) -> pd.DataFrame:
    """Assign each userId to a fold and save to disk. A user stays in a single fold."""


def load_folds() -> pd.DataFrame:
    """Load the saved userId -> fold mapping."""


def best_f1_threshold(y_true: np.ndarray, y_prob: np.ndarray) -> tuple[float, float]:
    """Return (threshold, F1) maximising F1 over candidate thresholds."""


def score(y_true: np.ndarray, y_prob: np.ndarray) -> dict:
    """Metric-agnostic scoring: AUC and F1 at a tuned threshold (metric is unconfirmed)."""


def cross_validate(model, X: pd.DataFrame, y: pd.Series, groups: pd.Series) -> dict:
    """Run grouped CV on the saved folds; return per-fold and mean ± std scores."""
