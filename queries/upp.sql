SELECT
    plan_type,
    AVG(call_minutes) AS avg_call_minutes,
    AVG(data_usage_gb) AS avg_data_usage_gb,
    AVG(num_sms) AS avg_num_sms,
    AVG(amount) AS avg_billing
FROM customers c
JOIN usage u ON c.customer_id = u.customer_id
JOIN billing b ON c.customer_id = b.customer_id
GROUP BY plan_type
ORDER BY plan_type;