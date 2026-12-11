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
FEATURE_COLUMNS = [
    "rel_to_median", "weekly_return", "volatility", "spread", "n_markets",
]

# Clustering
N_CLUSTERS = 3               # Normal / Oversupply / Shortage (confirm with elbow + silhouette)
K_RANGE = range(2, 9)
RANDOM_STATE = 42
SUBSAMPLE_SIZE = 8000        # shared subsample for O(n^2) models (Agglomerative, Spectral)
