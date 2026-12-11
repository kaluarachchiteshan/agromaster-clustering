# Data

Raw and processed data are **not committed** (see `.gitignore`).

- **Raw:** downloaded in Colab by `notebooks/01_data_loading_eda.ipynb`:

  ```python
  import kagglehub
  path = kagglehub.dataset_download("khandelwalmanas/daily-commodity-prices-india")
  # Parquet files are in f"{path}/parquet"
  ```

- **Processed:** saved to Google Drive under `MyDrive/AgroMaster/data/`:

  | File | Written by | Contents |
  |---|---|---|
  | `selected_crops.parquet` | 01 | filtered rows for the chosen commodities |
  | `clean.parquet` | 02 | cleaned daily prices |
  | `features.parquet` | 03 | weekly regime features |
  | `labels_<algo>.parquet` | 04a–04f | cluster labels per algorithm |
  | `regimes.parquet` | 06 | final Normal / Glut / Shortage labels |
