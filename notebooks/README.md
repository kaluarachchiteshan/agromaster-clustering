# Notebooks

All project code lives in these Google Colab notebooks. Each notebook is run in
Colab and committed **with its outputs**, because the outputs are the evidence
for every decision (see [`../reports/decision_log.md`](../reports/decision_log.md)).

| Notebook | Step | Main output (Google Drive `MyDrive/AgroMaster/data/`) |
|---|---|---|
| `01_data_loading_eda.ipynb` | Data loading, EDA, choice of the 35 crops | `selected_crops.parquet`, `crops.csv` |
| `02_preprocessing.ipynb` | Cleaning, outliers, market-week aggregation | `market_week.parquet`, `cleaning_log.csv` |
| `03_feature_engineering.ipynb` | National weekly price, 10 regime features | `features.parquet`, `protocol.json` |
| `04a_centroid_clustering.ipynb` | K-Means, Bisecting K-Means; choice of K = 4 | `results/kmeans.*`, `results/bisecting_kmeans.*` |
| `04b_hierarchical_clustering.ipynb` | Agglomerative (Ward), BIRCH | `results/agglomerative_ward.*`, `results/birch.*` |
| `04c_probabilistic_clustering.ipynb` | Gaussian Mixture Model | `results/gmm.*` |
| `04d_graph_clustering.ipynb` | Spectral clustering | `results/spectral.*` |
| `04e_density_clustering.ipynb` | HDBSCAN | `results/hdbscan.*` |
| `04f_timeseries_clustering.ipynb` | TimeSeries K-Means (DTW) | `results/ts_kmeans_dtw.*` |
| `05_model_comparison.ipynb` | Fair comparison of the 8 models, final choice | `results/final_choice.json`, `results/final_labels.parquet` |
| `06_regime_interpretation.ipynb` | Regime names, event validation, MSP test, transitions | `results/regimes.parquet`, `results/transition_matrix.csv` |
| `07_farmer_advisory.ipynb` | Risk calendar, 4-week outlook, best markets, sell/hold | `results/glut_risk_calendar.csv` |

Run them in this order: `01` → `02` → `03` → `04a`–`04f` → `05` → `06` → `07`.
