SELECT
    DATE_TRUNC('month', ticket_date) AS month,
    AVG(resolution_time_hrs) AS avg_resolution_time,
    COUNT(*) AS total_tickets
FROM support_tickets
GROUP BY month
ORDER BY month;