# Decision log: every decision and its evidence

Each row points to the notebook cell whose output is the evidence.

## 01 · Data loading and EDA

| Decision | Evidence | Why |
|---|---|---|
| Read Parquet, one year at a time, cast prices to float64 | 01 Cells 1–3: Parquet 0.67 GB vs CSV 6.93 GB; 2001 stores prices as int64 | Smaller and faster. One schema for all years |
| Analysis window 2003-01-06 to 2026-04-20 | 01 Cells 4–5: 2001 partial, 2002 ramp-up, 2026 ends in April | Every crop gets the same, full time window |
| Normalise market names (strip "APMC", lower case) | 01 Cell 7: 2,250 names gained "APMC" in 2025 | Otherwise one market becomes two |
| 35 crops by rules R1–R6 | 01 Cells 9–18: weekly coverage of 389 commodities | Coverage ≥ 95%, gap ≤ 16 weeks, ≥ 100 markets, raw food crop, no duplicate product |
| Features must be relative (log ratios) | 01 Cell 24: median price differs 9x between crops | Raw prices would cluster "cheap vs expensive crops" |
| Detrend with rolling medians | 01 Cell 25: prices trend 3–4x up | Raw levels would cluster "2005 vs 2024" |
| Separate seasonal and abnormal moves | 01 Cell 26: Cauliflower 0.50–1.63 by month, MSP crops flat | A winter dip is expected and not a crisis |

## 02 · Preprocessing

| Decision | Evidence | Why |
|---|---|---|
| Min/Max = 0 means "not recorded": set to missing, keep row | 02 Cell 2: 1.18M rows with Min = Max = 0 but valid Modal; 12.7% in 2003, 0.1% after 2018 | Dropping them would remove old years unevenly (bias). Modal is valid |
| Drop rows where Modal is outside [Min, Max] | 02 Cell 6: 17,175 rows (0.03%) | We cannot tell which value is wrong |
| Per-crop Tukey k = 3 fence on log(price / crop-month median), limited to 2x–10x | 02 Cells 3–5: plain k = 3 removes 3–4% of MSP-crop rows (too tight) and allows 16x for vegetables (too loose) | Remove clear errors only; keep real regional differences |
| Median per market-crop-day, then per market-week | 02 Cell 7: 4.86% extra rows per market-day (varieties) | Our unit is the crop. The median is not pulled by one odd variety |
| Market = State + Market; "Uttrakhand" → "Uttarakhand" | 02 Cells 9–10: 36 names in two states at the same time; state spelling changed Nov 2025 | Different markets stay apart; the same market stays one |

Local rebuild check: every count matched Colab exactly (50,078,038 rows; 299,506 outliers; 11,615,318 market-weeks; 4,074 markets).

## 03 · Feature engineering

| Decision | Evidence | Why |
|---|---|---|
| National weekly price = median over markets; < 10 markets → missing | 03 Cell 2: 195 of 42,560 crop-weeks (Nov 2025 gap) | Too few markets is not a national price. No interpolation |
| Past-only features (shift(1) before rolling) | 03 Cell 4 code | No look-ahead: week t never uses t+1 |
| seasonal_dev uses previous years only (≥ 3) | 03 Cell 5: learned 2025 norm repeats the 01 heatmap | Leak-free seasonal baseline |
| Drop rel_med52 | 03 Cell 8: ρ = 0.80 with rel_med26, 0.71 with seasonal_dev | Its information is already kept in the other two |
| disp, spread → disp_rel, spread_rel | 03 Cell 10: η² 0.87 and 0.63 (crop identity) | Otherwise clusters split by crop type, not market state |
| Clip 0.5–99.5%, then standardise | 03 Cell 7: kurtosis up to 7.8 | Extreme weeks would otherwise dominate distances |
| Final 10 features, period 2006-07 to 2026-04 (35,813 crop-weeks) | 03 Cells 6, 11–13 | Within the 10–15 feature requirement; max \|ρ\| = 0.71 |

## 04 · Clustering (same features, scaler, seed 42, 10,000-week fit sample, 5 stability refits)

| Decision | Evidence | Why |
|---|---|---|
| K = 4 for every model that needs K (HDBSCAN finds its own) | 04a Cells 4–7: elbow flattens after 4; K-Means ARI 0.83 ± 0.006 at K = 4 vs 0.72 ± 0.12 at K = 5; K = 3 separates shortage from glut but leaves 62% of weeks in one neutral cluster, which K = 4 splits into Softening and Stable | Largest stable K that is still useful to a farmer. Silhouette prefers K = 2 but only splits "falling vs not" |
| BIRCH threshold 1.25 | 04b Cell 4: best silhouette with no cluster < 5% | Rule, not by eye |
| GMM full covariance | 04c Cell 3: lowest BIC for every K | Best penalised fit |
| Spectral n_neighbors 80 | 04d Cell 3: best silhouette with no cluster < 5% | Rule |
| HDBSCAN min_cluster_size 10, min_samples 1 | 04e Cell 3: only setting with ≤ 25% noise and ≥ 2 clusters | Finding: the data has no separate dense islands |

## 05 · Model comparison

| Decision | Evidence | Why |
|---|---|---|
| Exclude BIRCH and HDBSCAN from selection | 05 Cell 4: biggest cluster 79% and 97% of weeks | One label for most weeks cannot describe market states |
| Choose K-Means | 05 Cell 8: mean rank 1.2 (best DB, CH, stability, speed; 2nd silhouette); Cell 7: trained on 2006–19 gives largely the same labels for 2020–26 (ARI 0.84) | Best on most criteria, stable over time, has predict() |

## 06 · Interpretation

| Finding | Evidence |
|---|---|
| Regimes: Oversupply (glut) 10.8%, Softening 28.2%, Stable 43.4%, Shortage (spike) 17.6% | 06 Cell 2 (names given by fixed rules) |
| 81.8% of weeks in 6 known events fall in the expected regime (28.3% by chance) | 06 Cell 6 |
| MSP crops: glut 0.8% vs 16.8%, spike 2.9% vs 26.2%, chi-square p < 0.001 | 06 Cell 7 |
| Limitation: 56% of gluts follow a spike within 13 weeks (fall-back after a spike) | 06 Cell 11 |

## 07 · Farmer advisory

| Rule | Evidence |
|---|---|
| Never store into a glut | 07 Cell 2: storable crops fell a further 4.1% (median) in the 4 weeks after a glut |
| HOLD only storable crops during a spike, else SELL in the best market of the farmer's state | 07 Cell 6: rule learned on 2006–19, tested on 2020–26: +3.3% (mean, before storage costs) when HOLD advised vs +0.3% for storable crops in other weeks |
| Best markets searched within the farmer's state | 07 Cell 5: other-state premiums of 100%+ would be eaten by transport |
