SELECT
    churn_flag,
    COUNT(*) AS num_customers
FROM (
    SELECT
        c.customer_id,
        CASE
            WHEN COALESCE(t.recent_tickets, 0) > 2
              OR COALESCE(b.unpaid_bills, 0) > 1
            THEN 'Churn Risk'
            ELSE 'Not Churn Risk'
        END AS churn_flag
    FROM customers c
    LEFT JOIN (
        SELECT
            customer_id,
            COUNT(*) AS recent_tickets
        FROM support_tickets
        WHERE ticket_date > CURRENT_DATE - INTERVAL '180 days'
        GROUP BY customer_id
    ) t ON c.customer_id = t.customer_id
    LEFT JOIN (
        SELECT
            customer_id,
            SUM(CASE WHEN LOWER(payment_status) = 'unpaid' THEN 1 ELSE 0 END) AS unpaid_bills
        FROM billing
        GROUP BY customer_id
    ) b ON c.customer_id = b.customer_id
) sub
GROUP BY churn_flag;