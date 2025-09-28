SELECT
    issue_type,
    AVG(resolution_time_hrs) AS avg_resolution_time,
    COUNT(*) AS ticket_count
FROM support_tickets
GROUP BY issue_type
ORDER BY avg_resolution_time;