"""Download the AGMARKNET dataset and move data between notebooks via Drive."""

import os

import pandas as pd

from . import config

CATEGORY_COLUMNS = ["State", "District", "Market", "Commodity", "Variety"]


def download_dataset() -> str:
    """Download the Kaggle dataset (cached by kagglehub) and return the Parquet folder."""
    import kagglehub

    path = kagglehub.dataset_download(config.KAGGLE_DATASET)
    return os.path.join(path, "parquet")


def load_crops(parquet_dir: str, crops=None, columns=None) -> pd.DataFrame:
    """Read only the chosen commodities and columns from the Parquet files."""
    crops = crops or config.MY_CROPS
    columns = columns or config.RAW_COLUMNS
    df = pd.read_parquet(parquet_dir, columns=columns,
                         filters=[("Commodity", "in", list(crops))])
    df["Arrival_Date"] = pd.to_datetime(df["Arrival_Date"])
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
