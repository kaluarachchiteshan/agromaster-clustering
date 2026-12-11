# Crop Selection — 24 of 389 commodities

## Criteria

| # | Criterion | Why |
|---|---|---|
| C1 | **Data sufficiency:** ≥ 10 markets reporting in ≥ 95 % of the 1,269 weeks (2002–2026) | rolling 26/52-week features and a national weekly median need a continuous, well-covered series |
| C2 | **Continuity:** longest run of thin weeks ≤ 16 (about 4 months) | a long gap breaks the rolling median and creates fake "crashes" |
| C3 | **Raw farm produce** — what a farmer sells at the mandi | processed goods (Rice, Gur, Sugar, Dal, Atta, oils) are priced by mills/traders, not by harvest supply |
| C4 | **One name per product** | avoids double-counting (Banana vs Banana - Green, Ginger (Green) vs Ginger (Dry), Green Chilli vs Dry Chillies) |
| C5 | **Diversity across crop groups**, incl. glut-prone perishables *and* stable MSP staples | lets clusters show that regimes differ by crop type (perishables crash, MSP crops are protected by a price floor) |
| C6 | **Manageable size** for Colab and for interpretation | 24 crops × ~1,240 weeks ≈ 30k national weekly rows; O(n²) models still run on a subsample |

## Why the other 365 are excluded

| Reason | Count / examples |
|---|---|
| Too sparse (< 50 % of weeks with ≥ 10 markets; median 2 markets) | **254** commodities |
| 50–95 % coverage — gaps too frequent for rolling features | 79 commodities (e.g. Spinach, Guava, Orange) |
| Coverage ≥ 95 % but long gaps (C2) | e.g. Carrot (29 wk), Bitter gourd (29), Pumpkin (43), Lemon (55) |
| Processed products (C3) | Rice, Gur (Jaggery), Sugar, Mustard Oil, Masur Dal, Wheat Atta |
| Not crops: livestock, fish, flowers | Cow, Goat, Sheep, She Buffalo, Fish, Rose, Marigold, Jasmine |
| Duplicate / secondary forms (C4) | Banana - Green, Ginger (Dry), Chili Red, Dry Chillies |
| Kept out to limit scope (pass C1–C4) | Cotton, Coconut, Barley, Sesamum, Pineapple, Arecanut |

**Paddy (Dhan)(Common)** passes coverage (97.6 %) but has a 24-week gap, likely
because some weeks use the name `Paddy (Common)`. It can be added after merging
the two names in preprocessing.

## The 24 crops

| Group | Crops | Weekly coverage (≥10 markets) | Median markets/week |
|---|---|---|---|
| Vegetables (10) | Potato, Onion, Tomato, Cauliflower, Cabbage, Brinjal, Green Chilli, Bhindi, Garlic, Ginger (Green) | 97.4–99.8 % | 141–579 |
| Fruits (3) | Banana, Apple, Grapes | 96.6–98.8 % | 52–268 |
| Cereals (4) | Wheat, Maize, Jowar, Bajra | 98.7–99.5 % | 184–596 |
| Pulses (4) | Bengal Gram, Arhar, Black Gram, Green Gram | 98.4–99.3 % | 177–290 |
| Oilseeds (3) | Groundnut, Mustard, Soyabean | 98.4–99.3 % | 153–321 |
