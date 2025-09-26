#!/usr/bin/env python3
"""
Business analytics and KPI calculations for Cosmofone
"""

import pandas as pd
from .database import DatabaseManager
from .config import Config

class CosmofoneAnalytics:
    def __init__(self, db_manager=None):
        """Initialize analytics engine"""
        self.db = db_manager or DatabaseManager()
        if not self.db.engine:
            self.db.connect()
    
    def get_executive_kpis(self):
        """Calculate executive-level KPIs"""
        queries = {
            'customer_metrics': """
                SELECT 
                    COUNT(DISTINCT customer_id) as total_customers,
                    COUNT(DISTINCT CASE WHEN plan_type = 'Postpaid' THEN customer_id END) as postpaid_customers,
                    COUNT(DISTINCT CASE WHEN plan_type = 'Prepaid' THEN customer_id END) as prepaid_customers
                FROM customers
            """,
            
            'revenue_metrics': """
                SELECT 
                    SUM(CASE WHEN payment_status = 'Paid' THEN amount ELSE 0 END) as total_revenue,
                    SUM(CASE WHEN payment_status = 'Unpaid' THEN amount ELSE 0 END) as outstanding_revenue,
                    AVG(CASE WHEN payment_status = 'Paid' THEN amount END) as avg_payment
                FROM billing
            """,
            
            'regional_arpu': """
                SELECT region, AVG(total_billed) as arpu 
                FROM customer_summary 
                GROUP BY region 
                ORDER BY arpu DESC 
                LIMIT 5
            """
        }
        
        results = {}
        for key, query in queries.items():
            results[key] = self.db.execute_query(query)
        
        return results
    
    def get_customer_segmentation(self):
        """Analyze customer behavior segments"""
        query = """
            SELECT 
                CASE 
                    WHEN avg_data_usage_gb < {low} THEN 'Light User'
                    WHEN avg_data_usage_gb < {high} THEN 'Medium User'
                    ELSE 'Heavy User'
                END as usage_segment,
                COUNT(*) as customer_count,
                AVG(total_billed) as avg_revenue,
                AVG(support_tickets) as avg_support_tickets
            FROM customer_summary 
            GROUP BY usage_segment
            ORDER BY avg_revenue DESC
        """.format(
            low=Config.MEDIUM_USAGE_THRESHOLD,
            high=Config.HIGH_USAGE_THRESHOLD
        )
        
        return self.db.execute_query(query)
    
    def get_churn_risk_analysis(self):
        """Identify and analyze churn risk customers"""
        query = """
            SELECT 
                customer_id,
                name,
                region,
                plan_type,
                support_tickets,
                unpaid_bills,
                total_billed,
                CASE 
                    WHEN support_tickets > {tickets} AND unpaid_bills > {bills} THEN 'Critical Risk'
                    WHEN support_tickets > {tickets} OR unpaid_bills > {bills} THEN 'High Risk'
                    WHEN support_tickets > 0 OR unpaid_bills > 0 THEN 'Medium Risk'
                    ELSE 'Low Risk'
                END as risk_level
            FROM customer_summary
            ORDER BY support_tickets DESC, unpaid_bills DESC
        """.format(
            tickets=Config.HIGH_RISK_TICKETS,
            bills=Config.HIGH_RISK_UNPAID_BILLS
        )
        
        return self.db.execute_query(query)
    
    def get_plan_performance(self):
        """Analyze plan type performance"""
        query = """
            SELECT 
                plan_type,
                region,
                COUNT(*) as customer_count,
                AVG(avg_data_usage_gb) as avg_data_usage,
                AVG(total_billed) as avg_revenue,
                AVG(support_tickets) as avg_support_tickets,
                SUM(unpaid_bills) as total_unpaid_bills
            FROM customer_summary 
            GROUP BY plan_type, region
            ORDER BY plan_type, avg_revenue DESC
        """
        
        return self.db.execute_query(query)
    
    def get_monthly_trends(self):
        """Get monthly business trends"""
        return self.db.execute_query("SELECT * FROM monthly_kpis ORDER BY month")
    
    def generate_business_report(self):
        """Generate comprehensive business intelligence report"""
        print("📊 COSMOFONE BUSINESS INTELLIGENCE REPORT")
        print("=" * 60)
        
        # Executive KPIs
        exec_kpis = self.get_executive_kpis()
        print("\n🎯 EXECUTIVE DASHBOARD")
        
        customer_metrics = exec_kpis['customer_metrics'].iloc[0]
        print(f"Total Customers: {customer_metrics['total_customers']:,}")
        print(f"Postpaid: {customer_metrics['postpaid_customers']:,}")
        print(f"Prepaid: {customer_metrics['prepaid_customers']:,}")
        
        revenue_metrics = exec_kpis['revenue_metrics'].iloc[0]
        print(f"\nTotal Revenue: ${revenue_metrics['total_revenue']:,.2f}")
        print(f"Outstanding: ${revenue_metrics['outstanding_revenue']:,.2f}")
        print(f"Avg Payment: ${revenue_metrics['avg_payment']:,.2f}")
        
        print("\nTop Regions by ARPU:")
        print(exec_kpis['regional_arpu'].to_string(index=False))
        
        # Customer Segmentation
        print("\n👥 CUSTOMER INSIGHTS")
        segments = self.get_customer_segmentation()
        print("\nUsage Segmentation:")
        print(segments.to_string(index=False))
        
        # Churn Risk
        churn_data = self.get_churn_risk_analysis()
        risk_summary = churn_data['risk_level'].value_counts()
        print(f"\nChurn Risk Summary:")
        for risk_level, count in risk_summary.items():
            print(f"{risk_level}: {count} customers")
        
        # Plan Performance
        print("\n📋 PLAN PERFORMANCE")
        plan_data = self.get_plan_performance()
        print(plan_data.to_string(index=False))
        
        return {
            'executive_kpis': exec_kpis,
            'customer_segments': segments,
            'churn_analysis': churn_data,
            'plan_performance': plan_data
        }