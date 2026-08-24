"""Dataset loading utilities for Used Vehicle Data Mining project.

Expects CSV files at:
  data/raw/used_cars/used_cars.csv (50k sample)
  data/raw/used_cars/train.csv (80% split)
  data/raw/used_cars/test.csv (20% split)

Raises clear FileNotFoundError if files are unavailable.
"""

import pandas as pd
import os
from pathlib import Path


DATA_DIR = Path(__file__).parent.parent.parent / "data" / "raw" / "used_cars"
TRAIN_PATH = DATA_DIR / "train.csv"
TEST_PATH = DATA_DIR / "test.csv"
RAW_PATH = DATA_DIR / "used_cars.csv"


def load_train() -> pd.DataFrame:
    """Load the training partition of the dataset.

    Returns
    -------
    pd.DataFrame
        Training data with 20 columns.

    Raises
    ------
    FileNotFoundError
        If train.csv does not exist at the expected path.
    """
    if not TRAIN_PATH.exists():
        raise FileNotFoundError(
            f"Training data not found at {TRAIN_PATH}. "
            "Place the used cars dataset train.csv at this path."
        )
    return pd.read_csv(TRAIN_PATH)


def load_test() -> pd.DataFrame:
    """Load the test partition of the dataset.

    Returns
    -------
    pd.DataFrame
        Test data with 20 columns.

    Raises
    ------
    FileNotFoundError
        If test.csv does not exist at the expected path.
    """
    if not TEST_PATH.exists():
        raise FileNotFoundError(
            f"Test data not found at {TEST_PATH}. "
            "Place the used cars dataset test.csv at this path."
        )
    return pd.read_csv(TEST_PATH)


def load_raw() -> pd.DataFrame:
    """Load the raw dataset.

    Returns
    -------
    pd.DataFrame
        Raw data with 20 columns.

    Raises
    ------
    FileNotFoundError
        If used_cars.csv does not exist at the expected path.
    """
    if not RAW_PATH.exists():
        raise FileNotFoundError(
            f"Raw data not found at {RAW_PATH}. "
            "Place the used cars dataset at this path."
        )
    return pd.read_csv(RAW_PATH)


def load_raw() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load both raw and partitioned datasets.

    Returns
    -------
    tuple[pd.DataFrame, pd.DataFrame]
        (train_df, test_df)

    Raises
    ------
    FileNotFoundError
        If either CSV file is missing.
    """
    train = load_train()
    test = load_test()
    raw = load_raw()
    return train, test


def get_column_names() -> list[str]:
    """Return the actual column names of the used cars dataset.

    Returns
    -------
    list[str]
        List of 20 column names in order.
    """
    return [
        "manufacturer", "model", "year", "mileage", "engine",
        "transmission", "drivetrain", "fuel_type", "mpg",
        "exterior_color", "interior_color", "accidents_or_damage",
        "one_owner", "personal_use_only", "seller_name",
        "seller_rating", "driver_rating", "driver_reviews_num",
        "price_drop", "price"
    ]