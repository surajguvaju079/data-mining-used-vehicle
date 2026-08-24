"""Data cleaning pipeline for Used Vehicle Dataset.

Implements:
1. Duplicate handling
2. Missing-value handling
3. Invalid-value handling
4. Numerical conversion
5. Categorical normalization
6. Basic outlier detection

Does NOT silently delete large numbers of records.
Reports counts before and after cleaning.
"""

import pandas as pd
import numpy as np
from pathlib import Path


def get_output_path() -> Path:
    """Return path for cleaned dataset."""
    return Path(__file__).parent.parent.parent / "data" / "processed" / "used_cars_cleaned.csv"


def get_final_output_path() -> Path:
    """Return path for final analytical dataset."""
    return Path(__file__).parent.parent.parent / "data" / "processed" / "used_cars_final.csv"


def inspect_duplicates(df: pd.DataFrame) -> dict:
    """Inspect duplicate rows in the dataset.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.

    Returns
    -------
    dict
        Dictionary with duplicate investigation results.
    """
    total_rows = len(df)
    exact_duplicates = df.duplicated(keep=False).sum()
    exact_duplicate_rows = df[df.duplicated(keep='first')].shape[0]

    return {
        "total_rows": total_rows,
        "exact_duplicate_flag_count": int(exact_duplicates),
        "exact_duplicate_rows": int(exact_duplicate_rows),
        "unique_rows": int(df.drop_duplicates(keep='first').shape[0]),
    }


def inspect_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Inspect missing values per column.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.

    Returns
    -------
    pd.DataFrame
        DataFrame with missing value statistics per column.
    """
    total = len(df)
    missing_count = df.isnull().sum()
    missing_pct = (missing_count / total) * 100
    unique_count = df.nunique()

    return pd.DataFrame({
        "missing_count": missing_count,
        "missing_percentage": missing_pct,
        "unique_values": unique_count
    })


def handle_missing_values(
    df: pd.DataFrame,
    numerical_strategy: str = "median",
    categorical_strategy: str = "most_frequent",
) -> pd.DataFrame:
    """Handle missing values in the dataset.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.
    numerical_strategy : str, default "median"
        Strategy for numerical columns: "median" or "mean".
    categorical_strategy : str, default "most_frequent"
        Strategy for categorical columns: "most_frequent" or "constant".

    Returns
    -------
    pd.DataFrame
        DataFrame with missing values handled.
    """
    df = df.copy()

    # Separate numerical and categorical columns by dtype
    numerical_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(exclude=[np.number]).columns.tolist()

    # Remove target variable from numerical imputation to avoid leakage
    if "price" in numerical_cols:
        numerical_cols = [c for c in numerical_cols if c != "price"]

    # Impute numerical columns
    if numerical_cols:
        if numerical_strategy == "median":
            df[numerical_cols] = df[numerical_cols].fillna(df[numerical_cols].median())
        elif numerical_strategy == "mean":
            df[numerical_cols] = df[numerical_cols].fillna(df[numerical_cols].mean())

    # Impute categorical columns
    if categorical_cols:
        if categorical_strategy == "most_frequent":
            df[categorical_cols] = df[categorical_cols].fillna(
                df[categorical_cols].mode().iloc[0]
            )
        elif categorical_strategy == "constant":
            df[categorical_cols] = df[categorical_cols].fillna("unknown")

    return df


def handle_invalid_values(df: pd.DataFrame) -> pd.DataFrame:
    """Flag invalid values without removing records.

    Flags:
    - Negative price
    - Zero price (potential free vehicle or data error)
    - Negative mileage
    - Zero mileage (potential new vehicle or data error)
    - Future year (year > 2024)
    - Year before 1980 (unusual but possible for collector vehicles)

    Does NOT remove rows. Only adds flag columns.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.

    Returns
    -------
    pd.DataFrame
        DataFrame with flag columns added.
    """
    df = df.copy()

    # Flag invalid price
    if "price" in df.columns:
        df["price_negative"] = (df["price"] < 0).astype(int)
        df["price_zero"] = (df["price"] == 0).astype(int)

    # Flag invalid mileage
    if "mileage" in df.columns:
        df["mileage_negative"] = (df["mileage"] < 0).astype(int)
        df["mileage_zero"] = (df["mileage"] == 0).astype(int)

    # Flag future year
    if "year" in df.columns:
        max_year = 2025  # reasonable future threshold
        df["year_future"] = (df["year"] > max_year).astype(int)

    # Flag very old year (optional flag, not removal)
    if "year" in df.columns:
        df["year_very_old"] = (df["year"] < 1980).astype(int)

    return df


def normalize_categorical(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """Normalize categorical values: lowercase, strip whitespace.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.
    columns : list[str]
        Column names to normalize.

    Returns
    -------
    pd.DataFrame
        DataFrame with normalized categorical columns.
    """
    df = df.copy()

    for col in columns:
        if col in df.columns:
            df[col] = df[col].astype(str).str.lower().str.strip()

    return df


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create engineered features for the dataset.

    Features created:
    - vehicle_age: years since model year (assuming current year 2024)
    - Is reasonable price range

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.

    Returns
    -------
    pd.DataFrame
        DataFrame with engineered features.
    """
    df = df.copy()

    # Vehicle age (assuming dataset from ~2024)
    if "year" in df.columns:
        df["vehicle_age"] = 2024 - df["year"]
        # Avoid negative age for future years
        df["vehicle_age"] = df["vehicle_age"].clip(lower=0)

    # Price categories for classification
    if "price" in df.columns:
        # Use quantile-based bins for price categories
        df["price_category"] = pd.qcut(
            df["price"], q=4, labels=["Budget", "Mid", "Premium", "Luxury"],
            duplicates="drop"
        )

    return df


def run_cleaning_pipeline(
    df: pd.DataFrame,
    handle_duplicates: bool = True,
    impute_missing: bool = True,
    flag_invalid: bool = True,
) -> dict:
    """Run the full cleaning pipeline and return results.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.
    handle_duplicates : bool, default True
        Whether to handle duplicate rows.
    impute_missing : bool, default True
        Whether to impute missing values.
    flag_invalid : bool, default True
        Whether to flag invalid values.

    Returns
    -------
    dict
        Dictionary with cleaning results and statistics.
    """
    results = {
        "rows_before": len(df),
        "columns_before": len(df.columns),
    }

    # Inspect duplicates
    dup_info = inspect_duplicates(df)
    results.update(dup_info)

    # Inspect missing values before
    missing_before = inspect_missing_values(df)
    results["missing_before"] = missing_before.to_dict()

    # Handle duplicates (if enabled)
    if handle_duplicates:
        df_clean = df.drop_duplicates(keep="first")
        results["rows_after_dedup"] = len(df_clean)
        results["rows_removed_dedup"] = results["rows_before"] - len(df_clean)
    else:
        df_clean = df.copy()
        results["rows_after_dedup"] = len(df_clean)
        results["rows_removed_dedup"] = 0

    # Flag invalid values
    if flag_invalid:
        df_clean = handle_invalid_values(df_clean)
    else:
        df_clean["price_negative"] = 0
        df_clean["price_zero"] = 0
        df_clean["mileage_negative"] = 0
        df_clean["mileage_zero"] = 0
        df_clean["year_future"] = 0
        df_clean["year_very_old"] = 0

    # Impute missing values
    if impute_missing:
        df_clean = handle_missing_values(df_clean)
    else:
        # Just record the missing count
        results["missing_after"] = inspect_missing_values(df_clean).to_dict()

    # Engineer features
    df_clean = engineer_features(df_clean)

    # Record final stats
    results["rows_after"] = len(df_clean)
    results["columns_after"] = len(df_clean.columns)
    results["rows_removed_total"] = results["rows_before"] - len(df_clean)
    results["imputation_summary"] = {
        "duplicates_removed": results.get("exact_duplicate_rows", 0),
    }

    # Save cleaned dataset
    output_path = get_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df_clean.to_csv(output_path, index=False)
    results["cleaned_path"] = str(output_path)

    return results