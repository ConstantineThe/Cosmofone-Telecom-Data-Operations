WITH usage_summary AS (
    SELECT
        customer_id,
        AVG(call_minutes) AS avg_call_minutes,
        AVG(data_usage_gb) AS avg_data_usage_gb,
        AVG(num_sms) AS avg_num_sms
    FROM usage
    GROUP BY customer_id
),
overall_avg AS (
    SELECT
        AVG(avg_call_minutes) AS overall_call_avg,
        AVG(avg_data_usage_gb) AS overall_data_avg,
        AVG(avg_num_sms) AS overall_sms_avg
    FROM usage_summary
),
usage_scored AS (
    SELECT
        u.customer_id,
        (u.avg_call_minutes / o.overall_call_avg
         + u.avg_data_usage_gb / o.overall_data_avg
         + u.avg_num_sms / o.overall_sms_avg) AS usage_score,
        CASE
            WHEN (u.avg_call_minutes / o.overall_call_avg
                  + u.avg_data_usage_gb / o.overall_data_avg
                  + u.avg_num_sms / o.overall_sms_avg) < 2.5
                THEN 'Light User'
            WHEN (u.avg_call_minutes / o.overall_call_avg
                  + u.avg_data_usage_gb / o.overall_data_avg
                  + u.avg_num_sms / o.overall_sms_avg) < 3.5
                THEN 'Medium User'
            ELSE 'Heavy User'
        END AS usage_segment
    FROM usage_summary u, overall_avg o
)
SELECT
    usage_segment,
    COUNT(*) AS num_customers
FROM usage_scored
GROUP BY usage_segment
ORDER BY usage_segment;