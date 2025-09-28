-- Paid and Unpaid separately
SELECT
    DATE_TRUNC('month', invoice_date) AS month,
    payment_status,
    SUM(amount) AS total_revenue
FROM billing
GROUP BY DATE_TRUNC('month', invoice_date), payment_status

UNION ALL

-- Both combined
SELECT
    DATE_TRUNC('month', invoice_date) AS month,
    'Both' AS payment_status,
    SUM(amount) AS total_revenue
FROM billing
GROUP BY DATE_TRUNC('month', invoice_date)

ORDER BY month, payment_status;