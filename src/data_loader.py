"""Download the AGMARKNET dataset and move data between notebooks via Drive.

Dataset quirks handled here (found while profiling the full dataset):
- 2001.parquet stores Min_Price / Modal_Price as int64, other years as double,
  so reading the whole folder at once with pd.read_parquet fails. Files are
  read one by one and prices are cast to float64.
- 2001 has only ~11.6k rows from 2001-01-10, so it is skipped by default.
- From 2025 many market names gain an " APMC" suffix ("Akola" -> "Akola APMC");
  the suffix is removed so a market keeps one name across years.
- Arrival_Date is stored as a string.
"""

import glob
import os

import pandas as pd

from . import config

CATEGORY_COLUMNS = ["State", "District", "Market", "Commodity", "Variety", "Grade"]
PRICE_COLUMNS = ["Min_Price", "Max_Price", "Modal_Price"]


def download_dataset() -> str:
    """Download the Kaggle dataset (cached by kagglehub) and return the Parquet folder."""
    import kagglehub

    path = kagglehub.dataset_download(config.KAGGLE_DATASET)
    return os.path.join(path, "parquet")


def load_crops(parquet_dir: str, crops=None, columns=None,
               first_year: int = 2002) -> pd.DataFrame:
    """Read only the chosen commodities and columns, one yearly file at a time."""
    crops = list(crops or config.MY_CROPS)
    columns = list(columns or config.RAW_COLUMNS)
    parts = []
    for path in sorted(glob.glob(os.path.join(parquet_dir, "*.parquet"))):
        year = int(os.path.basename(path)[:4])
        if year < first_year:
            continue
        part = pd.read_parquet(path, columns=columns,
                               filters=[("Commodity", "in", crops)])
        for col in PRICE_COLUMNS:
            if col in part.columns:
                part[col] = part[col].astype("float64")
        parts.append(part)
    df = pd.concat(parts, ignore_index=True)

    df["Arrival_Date"] = pd.to_datetime(df["Arrival_Date"])
    if "Market" in df.columns:
        df["Market"] = df["Market"].str.replace(r"\s+APMC$", "", regex=True)
    for col in CATEGORY_COLUMNS:
        if col in df.columns:
            df[col] = df[col].astype("category")
    return df


def save(df: pd.DataFrame, name: str) -> str:
    """Save a DataFrame as Parquet in the shared Drive data folder."""
    os.makedirs(config.DATA_DIR, exist_ok=True)
    path = os.path.join(config.DATA_DIR, f"{name}.parquet")
    df.to_parquet(path, index=False)
    return path


def load(name: str) -> pd.DataFrame:
    """Load a Parquet file saved earlier with save()."""
    return pd.read_parquet(os.path.join(config.DATA_DIR, f"{name}.parquet"))
