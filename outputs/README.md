# Outputs

Saved from the Colab runs of the notebooks.

## figures/

Every plot in the notebooks, named `<notebook>_<topic>.png`.

| Figure | Shows |
|---|---|
| `01_*` | rows and markets per year, coverage, price levels, trends and seasonality |
| `02_outlier_distance_distribution.png` | how far prices are from their crop-month median (outlier rule) |
| `03_*` | feature distributions, Spearman correlations, features at known events |
| `04a_kmeans_elbow.png`, `04a_stability_per_k.png` | evidence for K = 4 |
| `04*_k_sweep_metrics.png` | silhouette, Davies–Bouldin and Calinski–Harabasz for K = 2–8 per model |
| `04b_ward_dendrogram.png`, `04c_gmm_bic.png`, `04c_gmm_posterior.png` | model-specific checks |
| `05_model_metrics.png`, `05_model_agreement_ari.png` | fair comparison of the 8 models |
| `06_*` | regime fingerprints, PCA view, price timelines, transitions, months |
| `07_glut_risk_calendar.png` | glut and spike risk per crop and month |

## tables/

| File | Contents |
|---|---|
| `crops.csv` | the 35 selected crops with group, MSP flag and coverage |
| `cleaning_log.csv` | rows removed by each cleaning step |
| `protocol.json` | shared clustering protocol (features, seed, sample size, K) |
| `model_scores/<model>.json` | scores and stability of each of the 8 models |
| `final_choice.json` | selected model: K-Means, K = 4 |
| `regime_names.json` | cluster number → regime name |
| `transition_matrix.csv` | week-to-week regime transition probabilities |
| `glut_risk_calendar.csv` | share of past weeks in glut per crop and month |
