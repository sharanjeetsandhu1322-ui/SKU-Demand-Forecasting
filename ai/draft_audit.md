# D2 – SQL Draft Audit

## 1. Original Draft Execution

The original SQL draft was executed against the raw dataset using:

`python run_sql.py ai/draft_raw.sql`

The query executed successfully and returned category-level uplift results.

## 2. Defects Identified and Fixes

### Defect 1 – Incorrect Diwali Target Week
- **Evidence:** Calendar output shows Week 95 as Diwali run-up and Week 96 as Diwali.
- **Original:** `WHERE week_no = 95`
- **Fix:** Use `WHERE week_no = 96`.

### Defect 2 – Incorrect Baseline Window
- **Evidence:** The calendar shows the original window includes weeks 86, 88, 92 and 93, which are festive weeks.
- **Original:** Weeks 83–94.
- **Fix:** Use the 12-week window 84–95 for origin week 96.

### Defect 3 – Festive Weeks Included in Baseline
- **Evidence:** Weeks 86 (Raksha Bandhan), 88 (Ganesh Chaturthi), 92–93 (Navratri) and 95 (Diwali run-up) are marked festive.
- **Original:** No festive-week exclusion.
- **Fix:** Add `is_festive_week = 0` to the baseline filter.

### Defect 4 – Category Totals Used Instead of SKU-Level Ratios
- **Evidence:** Original and corrected uplift results differ. For example, Diyas & Decor changes from 1.49 to 3.1683.
- **Original:** Aggregates category sales before calculating uplift.
- **Fix:** Calculate each qualifying SKU's baseline and festive ratio first, then average SKU ratios by category.

### Defect 5 – Raw Data Used Instead of Cleaned Data
- **Evidence:** Cleaning removed 50 duplicate rows, standardised SKU IDs and blanked 12 entry errors.
- **Original:** Uses `raw_daily_sales`.
- **Fix:** Use cleaned `weekly_demand` for the corrected calculation.

### Defect 6 – Minimum Historical Week Requirement Missing
- **Evidence:** R2 requires at least four non-festive observations for each SKU baseline.
- **Original:** No minimum observation check.
- **Fix:** Add `HAVING COUNT(*) >= 4`.

## 3. Original vs Corrected Results

| Category | Original Uplift | Corrected Uplift |
|---|---:|---:|
| Beverages | 1.12 | 1.1636 |
| Diyas & Decor | 1.49 | 3.1683 |
| Dry Fruits | 1.64 | 2.2919 |
| Snacks | 1.36 | 1.8689 |
| Staples | 1.02 | 1.2561 |
| Sweets | 1.48 | 2.3962 |

Each category has five qualifying SKUs in the corrected output.

## 4. Explanation

The original draft used the Diwali run-up week instead of the actual Diwali week, included festive weeks in its baseline, and calculated uplift from category totals rather than SKU-level ratios. The corrected query follows R2, R3 and R4 using cleaned weekly data and only qualifying SKUs. These methodological changes explain the differences in category uplift results.

## 5. Corrected SQL

The corrected query is saved in `ai/draft_corrected.sql` and can be executed using:

`python run_sql.py ai/draft_corrected.sql`
