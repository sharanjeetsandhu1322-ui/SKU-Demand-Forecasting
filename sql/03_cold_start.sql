
SELECT
    sku_id,
    COUNT(
        DISTINCT CASE
            WHEN is_festive_week = 0 THEN week_no
        END
    ) AS non_festive_weeks
FROM weekly_demand
WHERE week_no BETWEEN 133 AND 144
GROUP BY sku_id
HAVING COUNT(
    DISTINCT CASE
        WHEN is_festive_week = 0 THEN week_no
    END
) < 4
ORDER BY sku_id;
