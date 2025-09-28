SELECT
    DATE_TRUNC('year', signup_date) AS signup_year,
    plan_type,
    COUNT(*) AS num_customers
FROM customers
GROUP BY signup_year, plan_type
ORDER BY signup_year;