"""Data access: download from Kaggle and load the raw event logs.

Heavy work goes through DuckDB (with memory_limit and a temp_directory so 17M rows
spill instead of OOM). Raw files are never committed.
"""
import duckdb
import pandas as pd


def download_raw(competition: str) -> None:
    """Download the competition files into data/raw/ via the Kaggle API."""


def get_connection(memory_limit: str = "2GB", threads: int = 4) -> duckdb.DuckDBPyConnection:
    """Open a DuckDB connection with a memory limit and a spill directory configured."""


def raw_relation(split: str) -> str:
    """Return a `read_parquet('...')` SQL fragment for 'train' or 'test'."""


def cached(name: str, build) -> pd.DataFrame:
    """Return data/interim/<name>.parquet if it exists, else call build(), save, return.

    Delete data/interim/ to force a rebuild.
    """


def load_labels() -> pd.DataFrame:
    """Per-user naive label for train: page == 'Cancellation Confirmation'.

    Diagnostic only — never a training target (see the recency leakage trap).
    """
