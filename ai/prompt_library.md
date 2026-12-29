# AI Prompt Library – SKU Demand Forecasting

## D1 – R3/R4 Festive Multiplier Prompt

### Task
Calculate category-level festive multipliers using SKU-level historical demand ratios.

### Context
I am building a SKU-level demand forecasting model. The multiplier must follow the R3 and R4 definitions.

**Available tables and columns:**

1. `weekly_demand`
   - `sku_id` – text
   - `week_no` – integer
   - `week_start` – date
   - `is_festive_week` – integer (0 or 1)
   - `festival_label` – text
   - `weekly_units` – numeric
   - `price_inr` – numeric

2. `sku_master`
   - `sku_id` – text
   - `category` – text

### Constraints
- Use only the columns listed above.
- For each festive observation week W, calculate that SKU's baseline as the average `weekly_units` from non-festive weeks W-12 through W-1.
- A SKU qualifies for that festive observation only if it has at least four non-festive observations in that 12-week window.
- A SKU qualifies only if it has at least four non-festive observations.
- Calculate the SKU festive ratio as festive-week demand divided by its baseline.
- Calculate each category and festival multiplier as the mean of qualifying SKU festive ratios.
- Include only festive observations with `week_no` less than or equal to the forecast origin.
- Do not calculate ratios using category-level sales totals.
- List assumptions instead of guessing.
- Follow the R2, R3 and R4 definitions exactly.

### Format
Return:
1. SQL query using readable CTEs.
2. Explanation of each calculation step.
3. Qualifying SKU count by category.
4. Validation checks and assumptions.

---

## D3 – Reusable AI Prompt

### Name
SQL Query Review and Validation

### Use When
Use this prompt to review SQL queries for weekly demand aggregation, festive multipliers, forecasting or category-level analysis.

### Inputs
- SQL query: `{sql_query}`
- Source tables: `{source_tables}`
- Expected output: `{expected_output}`
- Business rules: `{business_rules}`

### Prompt
Review the supplied SQL query for correctness, data quality and alignment with the stated business rules.

Use only the provided table names and columns. Check joins, filters, grouping, aggregations, NULL handling and duplicate handling.

Compare the query logic with the expected output and business rules. Identify errors and explain why they matter.

Do not invent missing columns, data or assumptions. List any assumptions separately.

Provide:
1. Identified issues.
2. Evidence or validation queries.
3. Corrected SQL query.
4. Explanation of changes.
5. Recommended validation checks.

### Check Before Sending

- Confirm that the target festive week is correct (Week 96 for the Diwali analysis), not Week 95.
- Confirm that the baseline uses the correct 12 non-festive weeks (Weeks 84–95), not Weeks 83–94.
- Exclude all festive weeks from baseline calculations.
- Calculate festive ratios at SKU level first; do not divide category-level festive sales by category-level baseline sales.
- Use cleaned `weekly_demand` data, not raw daily sales data. Check that duplicate rows, inconsistent SKU IDs and invalid sales values have been handled.
- Require at least four non-festive observations for each qualifying SKU.
- Confirm all table and column names.
- Confirm join conditions and filters.
- Check NULL handling and aggregation logic.
- Compare actual and expected results.
- Verify that the corrected query runs successfully.

### Last Updated
26 December 2026
