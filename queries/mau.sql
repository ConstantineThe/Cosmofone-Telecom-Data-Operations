SELECT
  DATE_TRUNC('month', u.usage_month) AS MONTH,
  COUNT(DISTINCT u.customer_id) AS active_users
FROM
  usage u
  JOIN billing b ON u.customer_id = b.customer_id
  AND DATE_TRUNC('month', u.usage_month) = DATE_TRUNC('month', b.invoice_date)
GROUP BY
  MONTH
ORDER BY
  MONTH;