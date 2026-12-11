# Dataset Profile — AGMARKNET Daily Commodity Prices (Kaggle, version of 2026-04-23)

Profiled on the full Parquet files (2026-12-11). Use these facts in the report's
*Dataset* and *Preprocessing* sections.

## Size and coverage

| Item | Value |
|---|---|
| Rows | **75,984,017** |
| Commodities | 389 (description says 374) |
| States | 34 (incl. spelling duplicates such as `Uttarakhand` / `Uttrakhand`) |
| Markets | 6,863 raw names (inflated by the 2025 naming change below) |
| Date range | 2001-01-10 → 2026-04-21 |
| Unit | INR per quintal (100 kg) |
| Columns | State, District, Market, Commodity, Variety, Grade, Arrival_Date, Min_Price, Max_Price, Modal_Price, Commodity_Code |
| Quantity / arrivals | **Not available** → oversupply must be inferred from price behaviour |

Rows per year grow from 0.3M (2002) to 5.8M (2025). 2001 is partial (11.6k rows).

## Data quality issues found

| Issue | Evidence | Handling |
|---|---|---|
| Mixed dtypes between files | `2001.parquet` stores Min/Modal as int64, others double → `pd.read_parquet(folder)` raises `ArrowInvalid` | read file by file, cast to float64 (`src/data_loader.py`) |
| Market renaming in 2025 | e.g. `Akola` → `Akola APMC`; 2,252 "APMC" names in 2025, 0 in 2024 | strip `" APMC"` suffix |
| Missing period | no rows 2025-11-07 → 2025-11-28 and 2025-12-31; Oct-2025 partial | weekly grid with NaN gaps, rolling windows with `min_periods` |
| Modal outside [Min, Max] | 1,786,196 rows (2.4 %) | drop |
| Min > Max | 37,686 rows | drop |
| Extreme prices | Modal from 0.29 to 9.2×10⁸ INR/qtl | drop rows > 4× away from commodity-month median (log scale) |
| Exact duplicate rows | 7,454 in 2024 | drop |
| Several rows per market-day | 203,539 key duplicates in 2024 (Variety / Grade) | aggregate with median |
| Commodity naming | `Paddy (Dhan)(Common)` vs `Paddy (Common)`; `Onion` vs `Onion Green` | use exact names; do not merge different products |
| Fewer Sunday reports | Sunday 8 % of rows vs ~15 % other days | weekly aggregation removes the effect |

For Onion, Tomato, Potato and Wheat, cleaning keeps **95.3 %** of 12.49M rows.

## Most-reported commodities (rows, years, states, markets)

| Commodity | Rows | Years | States | Markets |
|---|---|---|---|---|
| Paddy (Dhan)(Common) | 3.32M | 25 | 31 | 2,262 |
| Wheat | 3.26M | 26 | 28 | 3,178 |
| Potato | 3.25M | 26 | 33 | 2,946 |
| Onion | 3.17M | 26 | 32 | 3,180 |
| Tomato | 2.82M | 26 | 32 | 3,033 |
| Brinjal | 2.45M | 26 | 31 | 2,862 |
| Green Chilli | 2.11M | 26 | 31 | 2,803 |
| Rice | 1.83M | 26 | 29 | 1,524 |
| Banana | 1.75M | 26 | 32 | 2,248 |
| Cauliflower | 1.70M | 26 | 33 | 2,370 |

## Feasibility test of regime clustering (Onion, Tomato, Potato, Wheat — national weekly)

- 4,950 weekly rows (≈1,238 weeks per crop, 2002–2026) with 10 relative features.
- K-Means silhouette 0.22–0.26 for K = 2…7; GMM BIC keeps falling → regimes overlap
  (expected for continuous market states; report this honestly).
- K = 4 gives interpretable regimes:

| Regime (K=4) | rel_med26 | ret4 | drawdown13 | vol8 | Share |
|---|---|---|---|---|---|
| Stable normal | +0.06 | +0.01 | −0.03 | 0.015 | 31 % |
| Volatile normal | +0.02 | +0.03 | −0.13 | 0.044 | 35 % |
| **Crash / Glut** | **−0.44** | **−0.27** | **−0.68** | 0.081 | 19 % |
| **Spike / Shortage** | **+0.60** | +0.30 | −0.06 | 0.095 | 14 % |

- External sanity check against known events:
  - Tomato Jun–Aug 2023 price spike → *Shortage* every week.
  - Onion Sep 2019 – Jan 2020 price spike → *Shortage*.
  - Tomato Dec 2017 – Mar 2018 price collapse → *Glut* every week.
- Caveat: the fall right after a spike (Tomato late Aug 2023, price still above
  normal) is also labelled *Glut*; momentum features dominate there. Consider a
  separate *Correction* regime or weighting level features.
- `mkt_ratio` (markets reporting) does not separate regimes at national level.
