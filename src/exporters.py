#!/usr/bin/env python3
"""
Data export utilities for dashboard tools
"""

import os
import pandas as pd
from .database import DatabaseManager
from .config import Config

class DashboardExporter:
    def __init__(self, db_manager=None):
        """Initialize dashboard exporter"""
        self.db = db_manager or DatabaseManager()
        if not self.db.engine:
            self.db.connect()
        
        # Ensure export directory exists
        os.makedirs(Config.EXPORT_DIR, exist_ok=True)
    
    def export_executive_data(self):
        """Export executive dashboard data"""
        queries = {
            'customer_overview': """
                SELECT 
                    COUNT(DISTINCT customer_id) as total_customers,
                    COUNT(DISTINCT CASE WHEN plan_type = 'Postpaid' THEN customer_id END) as postpaid,
                    COUNT(DISTINCT CASE WHEN plan_type = 'Prepaid' THEN customer_id END) as prepaid,
                    COUNT(DISTINCT region) as total_regions
                FROM customers
            """,
            
            'revenue_trends': """
                SELECT 
                    DATE_TRUNC('month', invoice_date) as month,
                    SUM(CASE WHEN payment_status = 'Paid' THEN amount ELSE 0 END) as revenue,
                    SUM(CASE WHEN payment_status = 'Unpaid' THEN amount ELSE 0 END) as outstanding,
                    COUNT(DISTINCT customer_id) as active_customers
                FROM billing 
                GROUP BY month 
                ORDER BY month
            """,
            
            'regional_metrics': """
                SELECT 
                    region,
                    COUNT(*) as customers,
                    AVG(total_billed) as arpu,
                    SUM(unpaid_bills) as risk_customers
                FROM customer_summary 
                GROUP BY region
                ORDER BY arpu DESC
            """
        }
        
        for name, query in queries.items():
            df = self.db.execute_query(query)
            filepath = f"{Config.EXPORT_DIR}/executive_{name}.csv"
            df.to_csv(filepath, index=False)
            print(f"✅ Exported {filepath}")
    
    def export_customer_data(self):
        """Export customer analysis data"""
        queries = {
            'customer_profiles': """
                SELECT 
                    customer_id, name, region, plan_type,
                    avg_data_usage_gb, total_billed, support_tickets, unpaid_bills,
                    CASE 
                        WHEN avg_data_usage_gb < 10 THEN 'Light'
                        WHEN avg_data_usage_gb < 30 THEN 'Medium'
                        ELSE 'Heavy'
                    END as usage_tier,
                    CASE 
                        WHEN support_tickets > 2 OR unpaid_bills > 1 THEN 'High Risk'
                        WHEN support_tickets > 0 OR unpaid_bills > 0 THEN 'Medium Risk'
                        ELSE 'Low Risk'
                    END as churn_risk
                FROM customer_summary
            """,
            
            'support_analysis': """
                SELECT 
                    s.customer_id, c.region, c.plan_type,
                    s.issue_type, s.ticket_date, s.resolution_time_hrs,
                    EXTRACT(month FROM s.ticket_date) as month,
                    EXTRACT(year FROM s.ticket_date) as year
                FROM support_tickets s
                JOIN customers c ON s.customer_id = c.customer_id
            """,
            
            'usage_patterns': """
                SELECT 
                    u.customer_id, c.region, c.plan_type,
                    u.usage_month, u.call_minutes, u.data_usage_gb, u.num_sms,
                    EXTRACT(month FROM u.usage_month) as month,
                    EXTRACT(year FROM u.usage_month) as year
                FROM usage u
                JOIN customers c ON u.customer_id = c.customer_id
            """
        }
        
        for name, query in queries.items():
            df = self.db.execute_query(query)
            filepath = f"{Config.EXPORT_DIR}/customer_{name}.csv"
            df.to_csv(filepath, index=False)
            print(f"✅ Exported {filepath}")
    
    def export_operational_data(self):
        """Export operational metrics"""
        queries = {
            'plan_performance': """
                SELECT 
                    plan_type, region,
                    COUNT(*) as customers,
                    AVG(avg_data_usage_gb) as avg_usage,
                    AVG(total_billed) as avg_revenue,
                    SUM(support_tickets) as total_tickets,
                    SUM(unpaid_bills) as unpaid_bills
                FROM customer_summary 
                GROUP BY plan_type, region
            """,
            
            'monthly_kpis': "SELECT * FROM monthly_kpis",
            'churn_indicators': "SELECT * FROM churn_risk_indicators"
        }
        
        for name, query in queries.items():
            df = self.db.execute_query(query)
            filepath = f"{Config.EXPORT_DIR}/operational_{name}.csv"
            df.to_csv(filepath, index=False)
            print(f"✅ Exported {filepath}")
    
    def export_all(self):
        """Export all dashboard data"""
        print("📊 Exporting dashboard data...")
        
        self.export_executive_data()
        self.export_customer_data() 
        self.export_operational_data()
        
        print(f"\n🎉 All exports complete! Files in '{Config.EXPORT_DIR}/' directory")
        print("\nReady for:")
        print("- Tableau Public")
        print("- Metabase") 
        print("- Apache Superset")
        print("- Any BI tool that accepts CSV")