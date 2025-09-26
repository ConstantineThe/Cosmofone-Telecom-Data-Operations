#!/usr/bin/env python3
"""
Cosmofone Quick Start - For Business Users
Simple script to get insights quickly without technical setup
"""

import os
import sys

def check_prerequisites():
    """Check if basic setup is complete"""
    required_files = [
        'data/customers.csv',
        'data/usage.csv', 
        'data/billing.csv',
        'data/support_tickets.csv'
    ]
    
    missing_files = [f for f in required_files if not os.path.exists(f)]
    
    if missing_files:
        print("❌ Missing data files:")
        for f in missing_files:
            print(f"   - {f}")
        return False
    
    print("✅ All data files found")
    return True

def quick_csv_analysis():
    """Run quick analysis using just CSV files (no database needed)"""
    try:
        import pandas as pd
        print("📊 Running quick CSV analysis...")
        
        # Load data
        customers = pd.read_csv('data/customers.csv')
        usage = pd.read_csv('data/usage.csv')
        billing = pd.read_csv('data/billing.csv')
        support = pd.read_csv('data/support_tickets.csv')
        
        print("\n🎯 QUICK BUSINESS INSIGHTS")
        print("=" * 40)
        
        # Basic metrics
        print(f"Total Customers: {len(customers):,}")
        print(f"Postpaid Customers: {len(customers[customers['plan_type'] == 'Postpaid']):,}")
        print(f"Prepaid Customers: {len(customers[customers['plan_type'] == 'Prepaid']):,}")
        
        # Revenue insights
        billing['amount'] = pd.to_numeric(billing['amount'], errors='coerce')
        total_revenue = billing[billing['payment_status'].str.lower() == 'paid']['amount'].sum()
        outstanding = billing[billing['payment_status'].str.lower() == 'unpaid']['amount'].sum()
        
        print(f"\nTotal Revenue: ${total_revenue:,.2f}")
        print(f"Outstanding: ${outstanding:,.2f}")
        print(f"Collection Rate: {(total_revenue/(total_revenue+outstanding)*100):.1f}%")
        
        # Regional breakdown
        print("\nCustomers by Region:")
        region_counts = customers['region'].value_counts()
        for region, count in region_counts.items():
            print(f"  {region}: {count:,}")
        
        # Support tickets
        print(f"\nTotal Support Tickets: {len(support):,}")
        ticket_types = support['issue_type'].value_counts()
        print("Top Issues:")
        for issue, count in ticket_types.head(3).items():
            print(f"  {issue}: {count}")
        
        # Usage insights
        usage['data_usage_gb'] = pd.to_numeric(usage['data_usage_gb'], errors='coerce')
        avg_usage = usage['data_usage_gb'].mean()
        print(f"\nAverage Data Usage: {avg_usage:.1f} GB")
        
        print("\n✅ Quick analysis complete!")
        print("For detailed analysis, run: python cosmofone.py all")
        
        return True
        
    except ImportError:
        print("❌ pandas not installed. Run: pip install pandas")
        return False
    except Exception as e:
        print(f"❌ Analysis failed: {e}")
        return False

def main():
    """Main quick start function"""
    print("🚀 COSMOFONE QUICK START")
    print("=" * 30)
    
    if not check_prerequisites():
        print("\n💡 To get the data files:")
        print("1. Make sure CSV files are in the data/ directory")
        print("2. Or run full setup: python cosmofone.py setup")
        return 1
    
    if not quick_csv_analysis():
        return 1
    
    print("\n🎯 Next Steps:")
    print("- For full database analysis: python cosmofone.py all")
    print("- For dashboard exports: python cosmofone.py export")
    print("- For help: python cosmofone.py help")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())