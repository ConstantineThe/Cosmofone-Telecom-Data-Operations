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
Run the SQL commands in `utils/setup_database.sql` in your PostgreSQL client

3. **Update Configuration**
Edit `.env` file with your database credentials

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
- Usage and billing by plan type
- Regional performance comparison

## 🛠 Dashboard Tools

### Recommended: Tableau Public
1. Import CSV files from `dashboard_exports/`
2. Create data connections
3. Build visualizations using provided data structure

### Alternative: Metabase
1. Connect directly to PostgreSQL
2. Use SQL views for quick dashboard creation
3. Set up automated refresh schedules

### Alternative: Apache Superset
1. Add PostgreSQL as data source
2. Create charts using SQL Lab
3. Build comprehensive dashboards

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
├── src/                   # Core business logic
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

## 📞 Support
For questions about this project, check the analysis outputs or review the SQL views for data validation.

---
*Built for Cosmofone's data operations team* 📡