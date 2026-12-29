# SKU-Level Demand Forecasting Model

## 1. Project Overview

A SKU-level demand forecasting project for a quick-commerce business. It uses synthetic historical sales data to support inventory planning and replenishment decisions.

The project uses Python, pandas, SQLite and statistical methods to clean sales data, calculate festive demand uplift, forecast SKU-level demand, evaluate accuracy and estimate uncertainty.

All sales data is synthetic and does not represent actual Zepto sales.

## 2. Data Cleaning Log (A3)

### A1 – Cleaning Rules and Verification

| Cleaning rule | Rows affected / result | Verification |
|---|---:|---|
| Remove exact duplicates | 50 rows removed | 30,374 to 30,324 rows |
| Standardise SKU IDs | 96 raw ID variations standardised to 33 IDs | 33 distinct IDs remain |
| Convert selling prices | 30,324 prices converted to integer INR | `price_inr` contains numeric whole-number values |
| Blank units_sold above 1,000 | 12 invalid entries blanked | 12 entry errors removed |
| Preserve other blank units_sold | 242 pre-existing missing values retained; 254 blanks in total | No missing units were filled with zero |

The `units_sold` column is required to calculate weekly demand. A blank means that sales were not recorded; it does not mean zero sales. Filling blanks would invent information, so they remain missing.

### A2 – Weekly Demand Table

The cleaned daily sales table is joined to the calendar using the sale date and aggregated by SKU and week.

- Output: `data/weekly_demand.csv`
- Total weekly rows: 4,332
- Total SKUs: 33
- SKU031, SKU032 and SKU033 each have four weeks of history.

## 3. Model Card (E2)

**Purpose:** Forecast weekly SKU-level demand and estimated sales value for inventory planning.

**Forecast origin:** Week 144.  
**Forecast horizon:** Weeks 145–148 (6 October to 2 November 2025).  
**Data:** 144 historical weeks, 33 SKUs (30 core and 3 cold-start).

### Method

1. Clean daily sales and aggregate demand into weekly SKU-level observations.
2. Calculate each core SKU's baseline using its previous 12 non-festive weeks, requiring at least four observations.
3. Calculate SKU-level festive ratios using each SKU's own historical baseline.
4. Calculate category-level festive multipliers using qualifying SKU ratios available up to the forecast origin.
5. Apply the relevant category multiplier to the next four weeks; forecast cold-start SKUs separately.

### C2 – Accuracy Results

| Metric | Baseline MAPE | Model MAPE |
|---|---:|---:|
| Overall | 16.33% | 8.78% |
| Festive | 28.30% | 10.17% |
| Non-festive | 7.78% | 7.78% |

| Category | Baseline MAPE | Model MAPE |
|---|---:|---:|
| Beverages | 11.31% | 8.07% |
| Diyas & Decor | 20.10% | 9.91% |
| Dry Fruits | 18.59% | 10.04% |
| Snacks | 16.42% | 8.64% |
| Staples | 9.31% | 8.14% |
| Sweets | 22.26% | 7.88% |

The model reduces overall MAPE from 16.33% to 8.78%, an improvement of 7.55 percentage points. Festive MAPE improves from 28.30% to 10.17%, while non-festive MAPE remains unchanged at 7.78%. The model achieves lower MAPE than the baseline in all six categories.

### C3 – Accuracy Bounds

- Mean relative error (μ): 0.0262
- Standard deviation (s): 0.1121
- Within 1 standard deviation: 67.50% (reference: 68%)
- Within 2 standard deviations: 97.22% (reference: 95%)
- Historical actuals inside the estimated 95% band: 96.11%

The 1 SD coverage is close to the 68% empirical reference, and the 2 SD coverage is slightly above 95%. Historical band coverage of 96.11% is close to the nominal 95% level, indicating reasonable backtest calibration.

### Drift Monitoring and Refit Triggers

- Overall rolling MAPE above 12% for four consecutive weeks.
- Festive MAPE above 15% after a completed festive period.
- Mean relative error outside ±0.05 for four consecutive weeks.
Drift metrics should be reviewed weekly, with refitting considered when any trigger is met.

### Limitations


1. The dataset is synthetic, so real-world performance is unproven.
2. Cold-start SKUs have only two non-festive observations.
3. Each festival has only about two or three historical occurrences, limiting the reliability of festive multipliers.
4. Forecast intervals are statistical estimates, not guarantees of actual demand.

## 4. Four-Week Forecast Output (B2)

Forecast origin: Week 144.

| Week | Forecast units | Forecast value (INR) |
|---|---:|---:|
| 145 | 17,632.31 | 6,912,605.46 |
| 146 | 23,765.87 | 9,585,417.95 |
| 147 | 29,855.44 | 12,206,244.46 |
| 148 | 16,535.73 | 6,253,747.13 |
| **Total** | **87,789.35** | **34,958,015.01** |

Four-week aggregate estimated band: 70,801.90–109,374.35 units.

Week 147, labelled Diwali, is the peak forecast week. It has 29,855.44 forecast units and an estimated value of INR 12,206,244.46. Its estimated 95% band is 24,078.34–37,196.08 units.

Cold-start SKUs SKU031, SKU032 and SKU033 are excluded from the core forecast. Their separate four-week forecast value is INR 4,043,766.28.

## 5. B3 – Top 3 SKUs per Category

Ranked by four-week forecast INR value. Category share is each SKU's share of its category's total forecast value.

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

## 6. Cold-Start Extension (E3)

The three newly launched SKUs do not meet the four-week non-festive history requirement.

### Cold-Start Identification

| SKU | Non-festive weeks in weeks 133–144 |
|---|---:|
| SKU031 | 2 |
| SKU032 | 2 |
| SKU033 | 2 |

The cold-start forecast uses each SKU's own non-festive baseline and the category festive multipliers from the core model.

- Output: `outputs/forecast_cold_start.csv`
- Total rows: 12 (3 SKUs × 4 weeks)
- Separate four-week forecast value: INR 4,043,766.28

### Navratri Reality Check

Output: `outputs/navratri_reality_check.csv`

The file contains six validation rows for weeks 143 and 144. Mean APE is 14.72%.

This check is not fully independent because the category multipliers already include observations from the 30 core SKUs in these same Navratri weeks.

### Cold-Start Trust Note

The three cold-start SKUs have only n=2 non-festive observations, compared with at least four for core SKUs. Their intervals use the sample standard deviation and are therefore less reliable. With n=2, a t-multiplier of 12.71 rather than 1.96 would make each interval about 6.5 times wider, so the current intervals are optimistic.

## 7. Script Verification Output

The project scripts were executed successfully from the project root.

```text
generate_data.py:
30374 raw rows written

clean_data.py:
Rows: 30374 -> 30324
Distinct SKU IDs: 96 -> 33
Entry errors blanked: 12
Total blank units_sold: 254

forecast.py:
Core forecast rows: 120
Cold-start SKUs excluded: SKU031, SKU032, SKU033

backtest.py:
Backtesting completed!
Total rows: 360

confidence_bands.py:
Mean error: 0.0262
Standard deviation: 0.1121
Within 1 SD: 67.50 %
Within 2 SD: 97.22 %
Historical actuals inside 95% band: 96.11 %

cold_start_forecast.py:
Cold-start forecast rows: 12
Cold-start SKUs: 3
Navratri reality-check rows: 6
Navratri mean APE: 14.72 %
```

Generated outputs include:

- `data/clean_daily_sales.csv`
- `data/weekly_demand.csv`
- `outputs/forecast_next4w.csv`
- `outputs/top3_skus.csv`
- `outputs/backtest.csv`
- `outputs/cold_start_skus.csv`
- `outputs/forecast_cold_start.csv`
- `outputs/navratri_reality_check.csv`

## 8. Reproduction Instructions (E5)

Run all commands from the project root in this order:

1. `python generate_data.py`
2. `python clean_data.py`
3. `python run_sql.py sql/01_weekly_demand.sql data/weekly_demand.csv`
4. `python forecast.py`
5. `python run_sql.py sql/02_rank_forecast.sql outputs/top3_skus.csv`
6. `python backtest.py`
7. `python confidence_bands.py`
8. `python run_sql.py sql/03_cold_start.sql outputs/cold_start_skus.csv`
9. `python cold_start_forecast.py`

The final cold-start script also generates the Navratri reality-check output.

### SQL Audit Commands

Run the AI draft and corrected query checks:

- `python run_sql.py ai/draft_raw.sql`
- `python run_sql.py ai/draft_corrected.sql`

## 9. Key Files

- `generate_data.py` – Supplied synthetic data generator.
- `run_sql.py` – Supplied SQLite execution helper.
- `clean_data.py` – Daily sales cleaning.
- `forecast.py` – Baseline, festive multipliers and core forecasts.
- `backtest.py` – Historical forecast evaluation.
- `confidence_bands.py` – Relative error and uncertainty bands.
- `cold_start_forecast.py` – Cold-start forecast and Navratri validation.
- `data/` – Raw, cleaned and weekly datasets.
- `sql/` – Weekly aggregation, ranking and cold-start queries.
- `outputs/` – Forecast, backtest, ranking and cold-start results.
- `ai/` – Prompt library and SQL draft audit.
- `docs/decision_memo.md` – Inventory planning recommendation.
- `AI_LOG.md` – AI assistance, verification and analysis limitations.