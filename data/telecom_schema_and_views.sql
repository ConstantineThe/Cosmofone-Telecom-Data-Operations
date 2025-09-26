
-- Schema and Table Creation

DROP TABLE IF EXISTS support_tickets, billing, usage, customers CASCADE;

CREATE TABLE customers (
    customer_id VARCHAR PRIMARY KEY,
    name VARCHAR,
    region VARCHAR,
    age INT,
    plan_type VARCHAR,
    signup_date DATE
);

CREATE TABLE usage (
    customer_id VARCHAR REFERENCES customers(customer_id),
    usage_month DATE,
    call_minutes NUMERIC,
    data_usage_gb NUMERIC,
    num_sms INT
);

CREATE TABLE billing (
    customer_id VARCHAR REFERENCES customers(customer_id),
    invoice_date DATE,
    amount NUMERIC,
    payment_status VARCHAR
);

CREATE TABLE support_tickets (
    customer_id VARCHAR REFERENCES customers(customer_id),
    ticket_date DATE,
    issue_type VARCHAR,
    resolution_time_hrs INT
);

-- View: Customer Summary
CREATE OR REPLACE VIEW customer_summary AS
WITH
  usage_stats AS (
    SELECT
      customer_id,
      AVG(call_minutes) AS avg_call_minutes,
      AVG(data_usage_gb) AS avg_data_usage_gb
    FROM
      usage
    GROUP BY
      customer_id
  ),
  billing_stats AS (
    SELECT
      customer_id,
      COUNT(*) AS bills_count,
      SUM(amount) AS total_billed,
      SUM(
        CASE
          WHEN LOWER(payment_status) = 'unpaid' THEN 1
          ELSE 0
        END
      ) AS unpaid_bills
    FROM
      billing
    GROUP BY
      customer_id
  ),
  ticket_stats AS (
    SELECT
      customer_id,
      COUNT(*) AS support_tickets
    FROM
      support_tickets
    GROUP BY
      customer_id
  )
SELECT
  c.customer_id,
  c.name,
  c.region,
  c.plan_type,
  u.avg_call_minutes,
  u.avg_data_usage_gb,
  b.bills_count,
  b.total_billed,
  b.unpaid_bills,
  s.support_tickets
FROM
  customers c
  LEFT JOIN usage_stats u ON c.customer_id = u.customer_id
  LEFT JOIN billing_stats b ON c.customer_id = b.customer_id
  LEFT JOIN ticket_stats s ON c.customer_id = s.customer_id;

-- View: Monthly KPIs
CREATE OR REPLACE VIEW monthly_kpis AS
SELECT
    DATE_TRUNC('month', u.usage_month) AS month,
    COUNT(DISTINCT u.customer_id) AS active_users,
    AVG(u.data_usage_gb) AS avg_data_usage,
    SUM(b.amount) AS total_revenue
FROM usage u
JOIN billing b ON u.customer_id = b.customer_id AND DATE_TRUNC('month', u.usage_month) = DATE_TRUNC('month', b.invoice_date)
GROUP BY month
ORDER BY month;

-- View: Churn Risk Indicators
CREATE OR REPLACE VIEW churn_risk_indicators AS
SELECT
  c.customer_id,
  c.name,
  c.region,
  COALESCE(t.recent_tickets, 0) AS recent_tickets,
  COALESCE(b.unpaid_bills, 0) AS unpaid_bills
FROM
  customers c
  LEFT JOIN (
    SELECT
      customer_id,
      COUNT(*) AS recent_tickets
    FROM
      support_tickets
    WHERE
      ticket_date > CURRENT_DATE - INTERVAL '180 days'
    GROUP BY
      customer_id
  ) t ON c.customer_id = t.customer_id
  LEFT JOIN (
    SELECT
      customer_id,
      SUM(
        CASE
          WHEN LOWER(payment_status) = 'unpaid' THEN 1
          ELSE 0
        END
      ) AS unpaid_bills
    FROM
      billing
    GROUP BY
      customer_id
  ) b ON c.customer_id = b.customer_id
WHERE
  COALESCE(t.recent_tickets, 0) > 2
  OR COALESCE(b.unpaid_bills, 0) > 1;