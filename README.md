# AgroMaster — ML-Driven Prediction of Crop Price and Oversupply Risk

**EC5203 Machine Learning — Mini Project · Group 41 · University of Ruhuna**

Team: Ethipola K.J.R.R.W.M.R.E.M.W.P.T.B · Geeganage S.P · Nawodya T.H.Y · Chamuditha K.D.T

## Overview

Indian wholesale (mandi) prices have no "oversupply" label. This project uses
**unsupervised clustering** to discover **market regimes** from price behaviour:

| Regime | Meaning |
|---|---|
| 🟢 Normal | supply and demand balanced, price near its usual level |
| 🔴 Oversupply (Glut) | price well below its rolling median, falling |
| 🟡 Shortage | price well above its rolling median |

The regime labels are turned into farmer-facing advice: an oversupply-risk
calendar, best market to sell, sell-or-hold guidance and low-risk crop choices.

## Dataset

[Daily Market Prices of Commodity India (2001–2026) — AGMARKNET](https://www.kaggle.com/datasets/khandelwalmanas/daily-commodity-prices-india)
· ~75M rows · 374 commodities · prices in INR per quintal · License: GODL-India.

Columns: `State, District, Market, Commodity, Variety, Grade, Arrival_Date,
Min_Price, Max_Price, Modal_Price, Commodity_Code`. There is **no arrivals
(quantity) column**, so oversupply is inferred from price behaviour.

Data is **not stored in this repository**. Notebook `01` downloads it in Colab
with `kagglehub` and reads the **Parquet** files; processed files are kept in
Google Drive (`MyDrive/AgroMaster/data/`).

## Clustering algorithms (8 algorithms, 6 families)

| Notebook | Family | Algorithms |
|---|---|---|
| `04a` | Centroid-based | K-Means, Bisecting K-Means |
| `04b` | Hierarchical | Agglomerative (Ward), BIRCH |
| `04c` | Probabilistic | Gaussian Mixture Model |
| `04d` | Graph-based | Spectral Clustering |
| `04e` | Density-based | HDBSCAN |
| `04f` | Time-series (centroid + DTW) | TimeSeries K-Means |

`04a`–`04e` cluster **weekly regime features**; `04f` clusters **commodity
seasonal price curves**. All models use the same features, scaler, `K`,
random seed and subsample, and are compared in `05`.

All code lives inside the notebooks, and every notebook is committed **with its
outputs**, so each step shows its code, its result and the reason for the
decision taken.

## Repository layout

```
notebooks/   01–07 Colab notebooks, one per phase / algorithm family
data/        local data only (git-ignored)
outputs/     figures/ and tables/ for the report
reports/     proposal, final report, presentation
```

## Workflow

1. `01_data_loading_eda` → `02_preprocessing` → `03_feature_engineering`
2. `04a`–`04f` clustering (each saves labels + scores to Drive)
3. `05_model_comparison` → `06_regime_interpretation` → `07_farmer_advisory`

## Running in Google Colab

Click the **Open in Colab** badge at the top of any notebook, or use
*File → Open notebook → GitHub* in Colab. Processed data is passed between
notebooks through Google Drive (`MyDrive/AgroMaster/data/`). To save work back,
use *File → Save a copy in GitHub* and pick the right branch.

## Branches

- `main` — submitted versions only, tagged `v0.1-proposal`, `v0.5-models`, `v1.0-final`
- `develop` — day-to-day work
- `feature/<notebook>` — one branch per notebook, merged into `develop` when done

Commit messages: `feat:`, `fix:`, `docs:`, `refactor:`. Keep notebook outputs
when committing — they are the evidence for every decision.
