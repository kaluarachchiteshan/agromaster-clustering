# Data

Raw and processed data are **not committed** (see `.gitignore`): the Parquet
files are too large for GitHub. Small result tables are copied to
[`outputs/tables/`](../outputs/tables/).

- **Raw:** downloaded in Colab by `notebooks/01_data_loading_eda.ipynb`:

  ```python
  import kagglehub
  path = kagglehub.dataset_download("khandelwalmanas/daily-commodity-prices-india")
  # Parquet files are in f"{path}/parquet"
  ```

- **Processed:** saved to Google Drive under `MyDrive/AgroMaster/data/`
  (or `data/` here when a notebook runs outside Colab):

  | File | Written by | Contents |
  |---|---|---|
  | `selected_crops.parquet` | 01 | 50,078,038 daily rows of the 35 selected crops, 2003-01-06 onwards |
  | `crops.csv` | 01 | the 35 crops with group, MSP flag and coverage |
  | `cleaning_log.csv` | 02 | rows removed by each cleaning rule |
  | `market_week.parquet` | 02 | 11,615,318 market-weeks (median price per market, crop and week) |
  | `national_weekly.parquet` | 03 | national weekly price and cross-market statistics per crop |
  | `features.parquet` | 03 | 35,813 crop-weeks × 10 features |
  | `protocol.json` | 03, 04a | shared features, seed, fit-sample size, stability runs and K = 4 |
  | `results/<model>.parquet` | 04a–04f | cluster label of every crop-week for each of the 8 models |
  | `results/<model>.json` | 04a–04f | scores, stability (ARI) and settings of each model |
  | `results/final_choice.json` | 05 | selected model (K-Means, K = 4) |
  | `results/final_labels.parquet` | 05 | labels of the selected model |
  | `results/regimes.parquet`, `regime_names.json` | 06 | named regime of every crop-week |
  | `results/transition_matrix.csv` | 06 | week-to-week regime transition probabilities |
  | `results/glut_risk_calendar.csv` | 07 | share of past weeks in glut per crop and month |
