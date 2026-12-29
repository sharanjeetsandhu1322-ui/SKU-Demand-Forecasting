WITH sku_totals AS (
    SELECT
        sku_id,
        category,
        SUM(value_inr) AS total_value
    FROM forecast_next4w
    GROUP BY sku_id, category
),
ranked AS (
    SELECT
        sku_id,
        category,
        total_value,
        RANK() OVER (
            PARTITION BY category
            ORDER BY total_value DESC
        ) AS category_rank,
        SUM(total_value) OVER (
            PARTITION BY category
        ) AS category_total
    FROM sku_totals
)
SELECT
    sku_id,
    category,
    ROUND(total_value, 2) AS total_value_inr,
    category_rank,
    ROUND(total_value * 100.0 / category_total, 2) AS category_share_pct
FROM ranked
WHERE category_rank <= 3
ORDER BY category, category_rank;