"""Model zoo and fit/predict helpers."""
import numpy as np
import pandas as pd


def get_model(name: str, **params):
    """Return an unfitted estimator by name (logistic, lightgbm, xgboost, catboost)."""


def fit(model, X: pd.DataFrame, y: pd.Series):
    """Fit `model` on (X, y) and return it."""


def predict_proba(model, X: pd.DataFrame) -> np.ndarray:
    """Return P(churn) for each row of X."""


def log_experiment(row: dict) -> None:
    """Append one row to experiments/results.csv (date, author, features, params, CV, LB)."""
