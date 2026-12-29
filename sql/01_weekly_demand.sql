SELECT
    sku_id,
    week_no,
    week_start,
    is_festive_week,
    festival_label,
    7.0 * AVG(units_sold) AS weekly_units,
    MAX(price_inr) AS price_inr
FROM clean_daily_sales
JOIN calendar
    ON clean_daily_sales.sale_date = calendar.date
GROUP BY
    sku_id,
    week_no,
    week_start,
    is_festive_week,
    festival_label
ORDER BY
    sku_id,
    week_no;