"""Project-wide settings. Every notebook imports from here so all models are
trained on the same data, features, K and random seed (fair comparison)."""

KAGGLE_DATASET = "khandelwalmanas/daily-commodity-prices-india"

# Google Drive folder that holds processed data shared between notebooks
DRIVE_ROOT = "/content/drive/MyDrive/AgroMaster"
DATA_DIR = f"{DRIVE_ROOT}/data"
OUTPUT_DIR = f"{DRIVE_ROOT}/outputs"

# Columns read from the raw Parquet files
RAW_COLUMNS = [
    "State", "District", "Market", "Commodity", "Variety",
    "Arrival_Date", "Min_Price", "Max_Price", "Modal_Price",
]

# TODO (notebook 01): replace with the final list chosen from the row counts.
# Use the exact spelling that appears in the dataset.
MY_CROPS = [
    "Onion", "Tomato", "Potato", "Cabbage", "Cauliflower",
    "Brinjal", "Green Chilli", "Wheat", "Banana",
]

# Feature engineering
RESAMPLE_FREQ = "W"          # weekly
ROLLING_MEDIAN_WEEKS = 26    # "normal" price level = 26-week rolling median
VOLATILITY_WEEKS = 8
# Weekly regime features (all relative / unit-free, so crops can be pooled).
# Rolling statistics use PAST weeks only (.shift(1)) to avoid look-ahead leakage.
FEATURE_COLUMNS = [
    "rel_med26",    # log(price) - 26-week rolling median of log(price)
    "rel_med52",    # same with 52 weeks
    "seasonal_dev", # log(price) - median for the same week-of-year in past years
    "ret1",         # 1-week log return
    "ret4",         # 4-week log return
    "vol8",         # 8-week rolling std of ret1
    "drawdown13",   # log(price) - 13-week rolling max
    "spread",       # median (Max - Min) / Modal across markets
    "disp",         # cross-market coefficient of variation of Modal_Price
    "min_ratio",    # median Min_Price / Modal_Price (distress sales)
    "breadth_down", # share of markets below their own 26-week median
    "mkt_ratio",    # markets reporting vs their 26-week median (weak at national level)
]

# Clustering
N_CLUSTERS = 4               # profiling suggested 4 regimes; confirm with elbow + silhouette + BIC
K_RANGE = range(2, 9)
RANDOM_STATE = 42
SUBSAMPLE_SIZE = 8000        # shared subsample for O(n^2) models (Agglomerative, Spectral)
