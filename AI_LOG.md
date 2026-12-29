# AI Usage Log – SKU-Level Demand Forecasting

## 1. Purpose

ChatGPT was used as a supporting development and learning assistant to understand Python, SQL, forecasting concepts, debugging and project documentation.

## 2. AI-Assisted Tasks

### Task 1 – Data Cleaning
- **Tool:** ChatGPT
- **Asked:** How to remove duplicates, standardise SKU identifiers, clean selling prices and handle invalid or missing values.
- **Checked:** Before and after row counts, distinct SKU counts and cleaning output.
- **Changed:** Implemented cleaning rules in `clean_data.py`. Verified that 50 duplicate rows were removed and 12 entry errors were blanked.

### Task 2 – Weekly Demand Aggregation
- **Tool:** ChatGPT
- **Asked:** How to aggregate daily sales into weekly SKU-level demand using SQL.
- **Checked:** SQL execution, output row count and SKU coverage.
- **Changed:** Implemented the aggregation query in `sql/01_weekly_demand.sql`.

### Task 3 – Forecasting and Festive Multipliers
- **Tool:** ChatGPT
- **Asked:** How to implement SKU baselines, festive ratios and category-level multipliers.
- **Checked:** Forecast rows, qualifying SKUs and forecast weeks.
- **Changed:** Implemented forecasting logic in `forecast.py`.

### Task 4 – SQL Draft Audit
- **Tool:** ChatGPT
- **Asked:** How to identify defects in the original festive uplift SQL draft and correct them according to R2, R3 and R4.
- **Checked:** Raw SQL output, calendar weeks, festive-week flags and corrected category uplift results.
- **Changed:** Created `ai/draft_audit.md` and `ai/draft_corrected.sql`.

### Task 5 – Backtesting and Confidence Bands
- **Tool:** ChatGPT
- **Asked:** How to calculate MAPE, compare baseline and festive forecasts, and calculate confidence bands.
- **Checked:** 360 backtesting rows, overall and period-wise MAPE, and historical coverage.
- **Changed:** Implemented evaluation scripts and generated lower and upper forecast bounds.

### Task 6 – Cold-Start Forecasting
- **Tool:** ChatGPT
- **Asked:** How to forecast newly launched SKUs with limited historical observations and validate their forecasts.
- **Checked:** Three cold-start SKUs, 12 forecast rows, six Navratri validation rows and mean APE of 14.72%.
- **Changed:** Implemented separate cold-start forecasting logic, generated `outputs/forecast_cold_start.csv` and `outputs/navratri_reality_check.csv`, and documented uncertainty in `cold_start_trust_note.md`.

### Task 7 – Documentation
- **Tool:** ChatGPT
- **Asked:** How to structure and review the README, decision memo, AI prompt library and AI usage log.
- **Checked:** Word limits, required sections, project results, D2 defect coverage and repository file structure.
- **Changed:** Updated `README.md`, `docs/decision_memo.md` and `ai/prompt_library.md` to improve requirement coverage, document project results and add reusable SQL review checks.

## 3. Human Verification

The following checks were performed by executing the project scripts and SQL queries:

- Verified cleaning row counts and SKU identifiers.
- Executed weekly aggregation and ranking queries.
- Checked forecast output and forecast horizon.
- Compared baseline and festive model MAPE.
- Verified confidence-band coverage.
- Checked cold-start forecast outputs.
- Executed the original and corrected SQL drafts.

## 4. Limitations of AI Assistance

AI suggestions were treated as guidance and were checked through actual project execution. The dataset is synthetic, historical festival observations are limited, and cold-start SKUs have only two non-festive historical weeks. Category multipliers may not represent future market conditions. Forecasts and confidence intervals are estimates, not guarantees of actual demand.

## 5. Analysis Limitations

The dataset is synthetic, historical festival observations are limited, and cold-start SKUs have only two non-festive historical weeks. Category multipliers may not represent future market conditions. The Navratri validation is not fully independent because category multipliers include core-SKU observations from weeks 143–144. Forecasts and confidence intervals are estimates, not guarantees of actual demand.