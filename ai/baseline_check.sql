SELECT
    week_no,
    week_start,
    festival_label,
    is_festive_week
FROM calendar
WHERE week_no BETWEEN 83 AND 95
  AND is_festive_week = 1
GROUP BY
    week_no,
    week_start,
    festival_label,
    is_festive_week
ORDER BY week_no, week_start;
