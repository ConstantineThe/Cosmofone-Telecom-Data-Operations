# Cosmofone Telecom Data Operations

Welcome to the Cosmofone data ops project! This repository contains everything you need to analyze telecom customer data, usage patterns, and business KPIs.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- PostgreSQL 12+
- Git

### One-Command Setup
```bash
# Complete pipeline
python cosmofone.py all

# Or step by step:
python cosmofone.py setup    # Environment setup
python cosmofone.py test     # Verify setup
python cosmofone.py load     # Load data
python cosmofone.py analyze  # Run analysis
python cosmofone.py export   # Export dashboards
```

### Manual Setup (if needed)

1. **Environment Setup**
```bash
python utils/setup_environment.py
```

2. **Database Setup**
Run the SQL commands in `data/telecom_schema_and_views.sql` in your PostgreSQL client to create tables and views.

3. **Update Configuration (.env)**
Create a `.env` file in the project root with your PostgreSQL credentials (used by src/config.py):
```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=cosmofone_db
DB_USER=cosmofone_user
DB_PASSWORD=your_password
```

4. **Test Setup**
```bash
python utils/test_setup.py
```

## 📊 Data Model

### Star Schema Design
- **Fact Table**: Usage data (central table)
- **Dimension Tables**: Customers, Billing, Support Tickets

### Key Relationships
- `customers.customer_id` → Primary key
- All other tables reference `customers.customer_id` as foreign key

## 🔍 SQL Views

### customer_summary
Combines customer, usage, and billing data for comprehensive customer analysis.

### monthly_kpis  
Aggregates usage and revenue data by month for trend analysis.

### churn_risk_indicators
Identifies customers with high support ticket frequency and missed payments.

## 📈 Dashboard Sections

### Executive Overview
- Total active customers
- Monthly revenue trends  
- Top 5 regions by ARPU

### Customer Insights
- Usage behavior segmentation
- Churn risk identification
- Support ticket performance

### Plan Performance
- Usage and billing by plan type (upp.sql)
- Regional performance comparison

## 📊 SQL Queries

The `queries/` directory contains specialized SQL queries for specific business metrics:

- **cri.sql**: Customer Risk Indicators - Identifies customers at risk of churning
- **cric.sql**: Customer Risk Indicators Count - Aggregates customers by risk level
- **mau.sql**: Monthly Active Users - Tracks active customers by month
- **mrt.sql**: Monthly Revenue Trend - Analyzes revenue changes over time
- **ncpy.sql**: New Customers Per Year - Tracks customer acquisition
- **soc.sql**: Segmentation of Customers - Categorizes users by usage patterns
- **strt.sql**: Support Response Time - Measures support efficiency
- **strtpt.sql**: Support Response Time by Plan Type - Compares support across plans
- **upp.sql**: User Plan Performance - Analyzes plan effectiveness

## 🛠 Dashboard Tools

### Recommended: Tableau Public
1. Import CSV files from `exports/`
2. Create data connections
3. Build visualizations using provided data structure

### Alternative: Metabase
Follow these steps to connect Metabase to your PostgreSQL database and use the provided views:

1. Launch Metabase and go to Admin Settings → Databases → Add database.
2. Choose PostgreSQL and enter the credentials from your .env:
   - Host: DB_HOST (e.g., localhost)
   - Port: DB_PORT (default 5432)
   - Database name: DB_NAME (e.g., cosmofone_db)
   - Username: DB_USER
   - Password: DB_PASSWORD
3. Save, then click Sync database schema now to detect tables and views.
4. Navigate to the new database in Metabase and verify the following appear under Views:
   - customer_summary
   - monthly_kpis
   - churn_risk_indicators
5. Create questions and dashboards using these views. Example starter questions:
   - Monthly revenue trend → from monthly_kpis: sum(total_revenue) by month
   - Churn risk list → from churn_risk_indicators: filter high-risk flags
   - ARPU by region → from customer_summary: avg(arpu) by region
6. (Optional) Set up dashboard auto-refresh under Dashboard → ••• → Auto-refresh.

Troubleshooting Metabase connection:
- Ensure PostgreSQL is reachable from the Metabase host (network/firewall).
- Confirm the user has SELECT on tables and views (GRANT USAGE ON SCHEMA public; GRANT SELECT ON ALL TABLES IN SCHEMA public TO cosmofone_user;).

### Alternative: Apache Superset
1. Add PostgreSQL as data source
2. Create charts using SQL Lab with queries from `queries/` directory
3. Build comprehensive dashboards using both views and custom queries

### Using SQL Queries Directly
You can also run the SQL queries directly:
```bash
# Run a specific query
psql -d cosmofone_db -f queries/cri.sql

# Or execute query directly
psql -d cosmofone_db -c "SELECT * FROM (queries/cri.sql)"
```

## 📁 Project Structure
```
├── cosmofone.py           # Main entry point
├── load_data.py           # Data loading script
├── run_analysis.py        # Business analysis script
├── export_dashboards.py   # Dashboard export script
├── data/                  # Raw data files
│   ├── customers.csv
│   ├── usage.csv
│   ├── billing.csv
│   ├── support_tickets.csv
│   └── telecom_schema_and_views.sql
├── queries/               # SQL query files
│   ├── cri.sql            # Customer Risk Indicators
│   ├── cric.sql           # Customer Risk Indicators Count
│   ├── mau.sql            # Monthly Active Users
│   ├── mrt.sql            # Monthly Revenue Trend
│   ├── ncpy.sql           # New Customers Per Year
│   ├── soc.sql            # Segment of Customers
│   ├── strt.sql           # Support Response Time
│   ├── strtpt.sql         # Support Response Time by Plan Type
│   └── upp.sql            # User Plan Performance
├── src/                   # Core business logic
├── tests/                 # Test suite
│   ├── unit/              # Unit tests
│   │   ├── test_config.py
│   │   ├── test_analytics.py
│   │   ├── test_database.py
│   │   └── test_exporters.py
│   ├── integration/       # Integration tests
│   │   ├── test_data_pipeline.py
│   │   └── test_database_operations.py
│   ├── config/            # Test configuration
│   │   └── test_config.py
│   └── utils/             # Test utilities
│       └── test_data.py
├── utils/                 # Setup and testing utilities
│   ├── config.py          # Configuration settings
│   ├── database.py        # Database operations
│   ├── analytics.py       # Business analytics
│   └── exporters.py       # Data export utilities
├── utils/                 # Setup and testing utilities
│   ├── setup_environment.py
│   ├── test_setup.py
│   └── setup_database.sql
└── exports/               # Dashboard CSV exports
```

## 🎯 Key Metrics to Track

### Business KPIs
- Monthly Recurring Revenue (MRR)
- Average Revenue Per User (ARPU)
- Customer Acquisition Cost (CAC)
- Churn Rate

### Operational Metrics
- Support ticket resolution time
- Payment collection rate
- Network usage patterns
- Plan conversion rates

## 🔧 Troubleshooting

### Database Connection Issues
- Verify PostgreSQL is running
- Check connection string format
- Ensure database and user exist

### Data Loading Problems
- Check CSV file formats
- Verify date formats are consistent
- Ensure no duplicate primary keys

### Testing Issues
- Ensure all test dependencies are installed: `pip install -r requirements.txt`
- Check that test database is properly configured in test configurations
- Run tests with verbose output for detailed error information: `pytest -v`
- Generate coverage report: `pytest --cov=src --cov-report=html`

## 🤝 Contributors
- cktistak
- medvall