WITH sku_base AS (
    SELECT
        wd.sku_id,
        sm.category,
        AVG(wd.weekly_units) AS baseline_units,
        COUNT(*) AS n_non_festive_weeks
    FROM weekly_demand wd
    JOIN sku_master sm
        ON wd.sku_id = sm.sku_id
    WHERE wd.week_no BETWEEN 84 AND 95
      AND wd.is_festive_week = 0
    GROUP BY wd.sku_id, sm.category
    HAVING COUNT(*) >= 4
),

diwali AS (
    SELECT
        sku_id,
        weekly_units
    FROM weekly_demand
    WHERE week_no = 96
      AND is_festive_week = 1
      AND festival_label = 'Diwali'
),

sku_ratios AS (
    SELECT
        b.category,
        d.sku_id,
        d.weekly_units / b.baseline_units AS uplift
    FROM sku_base b
    JOIN diwali d
        ON b.sku_id = d.sku_id
)

SELECT
    category,
    COUNT(*) AS qualifying_skus,
    ROUND(AVG(uplift), 4) AS corrected_uplift
FROM sku_ratios
GROUP BY category
ORDER BY category;
