# AgroMaster — ML-Driven Prediction of Crop Price and Oversupply Risk

**EC5203 Machine Learning — Mini Project · Group 41 · University of Ruhuna**

Team: Ethipola K.J.R.R.W.M.R.E.M.W.P.T.B · Geeganage S.P · Nawodya T.H.Y · Chamuditha K.D.T

## Overview

Indian wholesale (mandi) prices have no "oversupply" label. This project uses
**unsupervised clustering** to discover **market regimes** from price behaviour:

| Regime | Meaning | Share of crop-weeks |
|---|---|---|
| 🔵 Oversupply (glut) | price far below its 26-week median, falling, many markets reporting | 10.8% |
| 🟢 Softening | most markets a little cheaper than last week | 28.2% |
| ⚪ Stable | price near its usual level, low volatility | 43.4% |
| 🔴 Shortage (spike) | price far above its 26-week median and above the usual seasonal level | 17.6% |

The regime labels are turned into farmer-facing advice: an oversupply-risk
calendar, a 4-week regime outlook, the best markets in the farmer's own state
and sell-or-hold guidance.

## Dataset

[Daily Market Prices of Commodity India (2001–2026) — AGMARKNET](https://www.kaggle.com/datasets/khandelwalmanas/daily-commodity-prices-india)
· 75,984,017 rows · 389 commodities · 35 crops used · prices in INR per quintal · License: GODL-India.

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

`04a`–`04e` cluster the **10 weekly regime features** of each crop-week; `04f`
clusters the same features as **4-week sequences** with DTW. All models use the
same features, scaler, random seed and 10,000-week fit sample, use `K = 4`
(HDBSCAN finds its own number of clusters), and are compared in `05`.

## Results

- **Final model: K-Means, K = 4.** It had the best mean rank over silhouette,
  Davies–Bouldin, Calinski–Harabasz, stability (ARI 0.83 ± 0.006) and speed. A
  model trained on 2006–2019 only gives largely the same labels for 2020–2026 (ARI 0.84).
- **Validation:** in 6 widely reported market events, 81.8% of weeks fall in the
  expected regime (28.3% expected by chance). This is a check, not an accuracy.
- **MSP hypothesis supported:** MSP crops are in glut 0.8% of weeks vs 16.8% for
  other crops (chi-square p < 0.001). This is a link, not a proven cause.
- **Farmer advice:** never store into a glut. Hold only storable crops during a
  spike. Tested on 2020–2026: prices rose 3.3% on average in the 4 weeks after
  HOLD advice (before storage costs) vs +0.3% for storable crops in other weeks.

| Model (K = 4) | Silhouette ↑ | Davies–Bouldin ↓ | Calinski–Harabasz ↑ | Stability ARI ↑ | Fit (s) ↓ | Largest cluster | Mean rank |
|---|---|---|---|---|---|---|---|
| **K-Means** | 0.134 | 1.912 | 1,931 | 0.832 | 0.20 | 43% | **1.2** |
| Bisecting K-Means | 0.083 | 1.986 | 1,790 | 0.812 | 0.26 | 34% | 2.4 |
| Spectral | 0.081 | 1.917 | 1,761 | 0.805 | 74.26 | 30% | 3.4 |
| TimeSeries K-Means | 0.175 | 2.169 | 1,481 | 0.630 | 145.24 | 57% | 4.4 |
| Agglomerative (Ward) | 0.066 | 2.049 | 1,561 | 0.312 | 5.96 | 49% | 4.6 |
| Gaussian Mixture | −0.027 | 3.424 | 905 | 0.770 | 2.19 | 28% | 5.0 |
| BIRCH | 0.236 | 1.923 | 1,246 | 0.218 | 0.64 | 79% | excluded |
| HDBSCAN | 0.400 | 0.735 | 55 | 0.195 | 1.14 | 97% | excluded |

BIRCH and HDBSCAN are excluded because one cluster holds more than 70% of the weeks.

**Limitations:** the data has no quantities, so oversupply is inferred from
prices; regimes blend into each other (silhouette 0.134); 56% of glut weeks come
within 13 weeks after a spike; national prices can hide local changes.

Every decision and the notebook cell that is its evidence:
[`reports/decision_log.md`](reports/decision_log.md).

All code lives inside the notebooks, and every notebook is committed **with its
outputs**, so each step shows its code, its result and the reason for the
decision taken.

## Reports and outputs

| File | Contents |
|---|---|
| [`reports/final_report/AgroMaster_2page_report.pdf`](reports/final_report/AgroMaster_2page_report.pdf) | 2-page report with cover (A4) |
| [`reports/final_report/AgroMaster_project_report.pdf`](reports/final_report/AgroMaster_project_report.pdf) | full project report: method, experiments, results, references |
| [`reports/presentation/AgroMaster_presentation.pptx`](reports/presentation/AgroMaster_presentation.pptx) | 20-slide presentation with speaker notes |
| [`reports/presentation/AgroMaster_slides.pdf`](reports/presentation/AgroMaster_slides.pdf) | 3-slide summary: Data, Models, Insight |
| [`reports/decision_log.md`](reports/decision_log.md) | every decision with the notebook cell that is its evidence |
| [`outputs/figures/`](outputs/figures/) | all 29 plots from the notebooks |
| [`outputs/tables/`](outputs/tables/) | crop list, cleaning log, model scores, regimes, transition matrix, risk calendar |

## Repository layout

```
notebooks/   01–07 Colab notebooks (run in Colab, saved with outputs)
data/        local data only (git-ignored); data/README.md lists every file
outputs/     figures/ and tables/ from the Colab runs
reports/     final reports, presentation, decision log
```

## Workflow

1. `01_data_loading_eda` → `02_preprocessing` → `03_feature_engineering`
2. `04a`–`04f` clustering (each saves labels + scores to Drive)
3. `05_model_comparison` → `06_regime_interpretation` → `07_farmer_advisory`

## Running in Google Colab

Open any notebook in Colab with *File → Open notebook → GitHub*. Processed data
is passed between notebooks through Google Drive (`MyDrive/AgroMaster/data/`).

## Branches

- `main` — submitted versions, tagged `v1.0-final` and `v1.1-final` (latest)
- `develop` — day-to-day work
- `feature/<notebook>` — one branch per notebook, merged into `develop` when done

Commit messages: `feat:`, `fix:`, `docs:`, `refactor:`. Keep notebook outputs
when committing — they are the evidence for every decision.
