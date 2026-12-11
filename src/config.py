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

# 24 crops chosen by the criteria in docs/crop_selection.md
# (>=10 markets in >=95% of weeks 2002-2026, longest gap <=15 weeks,
#  raw farm produce, one name per product, spread across crop groups).
# Exact spelling as in the dataset.
CROP_GROUPS = {
    "Vegetables": ["Potato", "Onion", "Tomato", "Cauliflower", "Cabbage", "Brinjal",
                   "Green Chilli", "Bhindi (Ladies Finger)", "Garlic", "Ginger (Green)"],
    "Fruits":     ["Banana", "Apple", "Grapes"],
    "Cereals":    ["Wheat", "Maize", "Jowar (Sorghum)", "Bajra (Pearl Millet/Cumbu)"],
    "Pulses":     ["Bengal Gram (Gram)(Whole)", "Arhar (Tur/Red Gram)(Whole)",
                   "Black Gram (Urd Beans)(Whole)", "Green Gram (Moong)(Whole)"],
    "Oilseeds":   ["Groundnut", "Mustard", "Soyabean"],
}
MY_CROPS = [crop for crops in CROP_GROUPS.values() for crop in crops]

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
