SELECT
    week_no,
    week_start,
    festival_label,
    is_festive_week
FROM calendar
WHERE week_no IN (95, 96)
GROUP BY
    week_no,
    week_start,
    festival_label,
    is_festive_week
ORDER BY week_no, week_start;
