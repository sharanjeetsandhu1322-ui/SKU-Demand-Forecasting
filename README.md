
# SKU-Level Demand Forecasting Model

## 1. Project Overview

A SKU-level demand forecasting project for a quick-commerce business. It uses synthetic historical sales data to support inventory planning and replenishment decisions.

## 2. Data Cleaning Log (A3)

| Cleaning rule | Result | Verification |
|---|---:|---|
| Remove exact duplicates | 50 rows removed | 30,374 to 30,324 rows |
| Standardise SKU IDs | 96 to 33 distinct IDs | 33 unique IDs remain |
| Clean selling prices | Convert to integer INR | `price_inr` field checked |
| Blank units_sold above 1,000 | 12 invalid entries blanked | 254 total blank unit values |

Blank units are preserved because missing demand is unknown. Filling them with assumed values would invent sales information.

## 3. Model Card (E2)

**Purpose:** Forecast weekly demand and estimated sales value for inventory planning.

**Forecast origin:** Week 144.  
**Forecast horizon:** Weeks 145–148.  
**Data:** 144 historical weeks, 33 SKUs (30 core and 3 cold-start).

**Method:**
1. Clean daily sales and aggregate demand weekly.
2. Calculate each core SKU's baseline from the previous 12 non-festive weeks, requiring at least four observations.
3. Calculate category-level festive multipliers from historical SKU-level festive ratios.
4. Apply the multiplier to the next four weeks.
5. Forecast cold-start SKUs separately using their available non-festive history.

**C2 Performance:**

| Metric | Baseline | Model |
|---|---:|---:|
| Overall MAPE | 16.33% | 8.78% |
| Festive MAPE | 28.30% | 10.17% |
| Non-festive MAPE | 7.78% | 7.78% |

Category model MAPE: Beverages 8.07%, Diyas & Decor 9.91%, Dry Fruits 10.04%, Snacks 8.64%, Staples 8.14%, Sweets 7.88%.

**C3 Uncertainty:** Mean relative error 0.0262; standard deviation 0.1121; 67.50% within 1 SD, 97.22% within 2 SD, and 96.11% historical actuals inside the estimated 95% band.

**Drift monitoring and refit triggers:**
- Overall rolling MAPE above 12% for four weeks.
- Festive MAPE above 15% after a completed festive period.
- Mean relative error outside ±0.05 for four consecutive weeks.

**Limitations:** Data is synthetic, so real-world performance is unproven. Cold-start SKUs have only two non-festive observations. Festival multipliers rely on only a few historical occurrences (about 2–3 per festival). Forecast intervals are estimates, not guarantees.

## 4. Four-Week Forecast Output

| Week | Forecast units | Forecast value (INR) |
|---|---:|---:|
| 145 | 17,632.31 | 6,912,605.46 |
| 146 | 23,765.87 | 9,585,417.95 |
| 147 | 29,855.44 | 12,206,244.46 |
| 148 | 16,535.73 | 6,253,747.13 |
| **Total** | **87,789.35** | **34,958,015.01** |

Four-week estimated band: 70,801.90–109,374.35 units.

Cold-start SKUs 031–033 are excluded from the core forecast. Their separate four-week forecast value is INR 4,043,766.28.

## 5. B3 – Top 3 SKUs per Category

| SKU | Category | Rank | Value (INR) | Category share |
|---|---|---:|---:|---:|
| SKU025 | Beverages | 1 | 1,003,448.87 | 30.29% |
| SKU024 | Beverages | 2 | 850,582.74 | 25.68% |
| SKU022 | Beverages | 3 | 777,232.47 | 23.46% |
| SKU012 | Diyas & Decor | 1 | 1,072,211.42 | 37.22% |
| SKU011 | Diyas & Decor | 2 | 873,251.44 | 30.31% |
| SKU015 | Diyas & Decor | 3 | 358,120.50 | 12.43% |
| SKU006 | Dry Fruits | 1 | 1,927,430.25 | 24.62% |
| SKU007 | Dry Fruits | 2 | 1,853,970.39 | 23.68% |
| SKU008 | Dry Fruits | 3 | 1,590,467.91 | 20.31% |
| SKU016 | Snacks | 1 | 1,112,378.88 | 36.43% |
| SKU020 | Snacks | 2 | 592,990.58 | 19.42% |
| SKU018 | Snacks | 3 | 474,469.34 | 15.54% |
| SKU029 | Staples | 1 | 3,466,883.40 | 28.34% |
| SKU026 | Staples | 2 | 3,036,332.50 | 24.82% |
| SKU030 | Staples | 3 | 2,807,735.49 | 22.95% |
| SKU005 | Sweets | 1 | 1,600,874.23 | 28.34% |
| SKU002 | Sweets | 2 | 1,247,971.55 | 22.09% |
| SKU004 | Sweets | 3 | 1,242,422.01 | 21.99% |

## 6. Script Verification Output

- Backtesting completed: 360 rows.
- Forecast generated: 120 core-SKU rows.
- Cold-start forecast generated: 12 rows for 3 SKUs.
- Confidence bands added to `forecast_next4w.csv`.

## 7. Reproduction Instructions

Run commands from the project root in this order:

1. `python generate_data.py`
2. `python clean_data.py`
3. `python run_sql.py sql/01_weekly_demand.sql data/weekly_demand.csv`
4. `python forecast.py`
5. `python run_sql.py sql/02_rank_forecast.sql outputs/top3_skus.csv`
6. `python backtest.py`
7. `python confidence_bands.py`
8. `python run_sql.py sql/03_cold_start.sql outputs/cold_start_skus.csv`
9. `python cold_start_forecast.py`

SQL audit commands:
- `python run_sql.py ai/draft_raw.sql`
- `python run_sql.py ai/draft_corrected.sql`

## 8. Key Files

- `data/` – Raw, cleaned and weekly datasets.
- `sql/` – Weekly aggregation, ranking and cold-start queries.
- `outputs/` – Forecast, backtest, ranking and cold-start results.
- `ai/` – Prompt library and SQL draft audit.
- `docs/decision_memo.md` – Inventory planning recommendation.
- `AI_LOG.md` – AI assistance and verification record.
