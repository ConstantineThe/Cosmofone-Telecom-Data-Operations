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
usage_segmented AS (
    SELECT
        u.customer_id,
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
),
billing_summary AS (
    SELECT
        customer_id,
        MIN(invoice_date) FILTER (WHERE payment_status = 'Unpaid') AS oldest_unpaid_bill,
        SUM(amount) FILTER (WHERE payment_status = 'Unpaid' AND invoice_date < '2025-06-01') AS unpaid_before_june,
        SUM(amount) FILTER (WHERE payment_status = 'Unpaid' AND invoice_date < '2025-03-01') AS unpaid_before_march
    FROM billing
    GROUP BY customer_id
),
support_summary AS (
    SELECT
        customer_id,
        MAX(ticket_date) AS newest_ticket_date,
        COUNT(*) AS total_tickets
    FROM support_tickets
    GROUP BY customer_id
)
SELECT
    c.customer_id,
    c.name,
    u.usage_segment,
    b.oldest_unpaid_bill,
    b.unpaid_before_june,
    b.unpaid_before_march,
    s.newest_ticket_date,
    s.total_tickets,

    -- Compute churn score (scaled 0–100)
    (
        -- usage factor (30 for Light, 10 for Medium, 0 for Heavy)
        (CASE u.usage_segment
            WHEN 'Light User' THEN 30
            WHEN 'Medium User' THEN 10
            WHEN 'Heavy User' THEN 0
         END)
        -- unpaid bill thresholds
        + (CASE WHEN b.oldest_unpaid_bill IS NOT NULL AND b.oldest_unpaid_bill < '2025-06-01' THEN 10 ELSE 0 END)
        + (CASE WHEN b.oldest_unpaid_bill IS NOT NULL AND b.oldest_unpaid_bill < '2025-03-01' THEN 10 ELSE 0 END)
        -- proportional unpaid amount
        + LEAST(COALESCE(b.unpaid_before_june,0)/200.0 * 20, 20)
        -- support tickets
        + (CASE WHEN s.total_tickets IS NOT NULL THEN LEAST(s.total_tickets,15)*2 ELSE 0 END)
        + (CASE WHEN s.newest_ticket_date IS NOT NULL AND s.newest_ticket_date > '2025-06-01' THEN 10 ELSE 0 END)
    ) AS churn_score

FROM customers c
LEFT JOIN usage_segmented u ON c.customer_id = u.customer_id
LEFT JOIN billing_summary b ON c.customer_id = b.customer_id
LEFT JOIN support_summary s ON c.customer_id = s.customer_id
ORDER BY churn_score DESC;