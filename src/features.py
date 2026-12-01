"""Feature engineering on the event log, strictly before an observation cut-off.

Compute every feature with auth = 'Logged In' on both train and test, and exclude
the SENTINEL user. New features must be orthogonal to volume to earn their place.
"""
import pandas as pd


def feature_sql(source: str, cutoff: str) -> str:
    """SQL producing one row per user using only events strictly before `cutoff`."""


def cutoff_dataset(cutoff: str) -> pd.DataFrame:
    """Features at `cutoff` plus label y = cancelled in [cutoff, END].

    Population: users active in the 14 days before the cut-off and not yet cancelled.
    """


def stacked_dataset(cutoffs: list[str]) -> pd.DataFrame:
    """Stack several cut-offs into one training table (a user may appear several times)."""
