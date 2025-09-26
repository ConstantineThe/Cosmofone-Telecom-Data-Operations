#!/usr/bin/env python3
"""
Main script to run Cosmofone business analysis
Usage: python run_analysis.py
"""

import sys
sys.path.append('src')

from src.analytics import CosmofoneAnalytics
from src.database import DatabaseManager

def main():
    """Run comprehensive business analysis"""
    print("🔍 COSMOFONE BUSINESS ANALYSIS")
    print("=" * 50)
    
    try:
        # Initialize analytics engine
        db = DatabaseManager()
        if not db.connect():
            print("❌ Cannot connect to database")
            return False
        
        analytics = CosmofoneAnalytics(db)
        
        # Generate comprehensive report
        results = analytics.generate_business_report()
        
        print("\n" + "=" * 50)
        print("✅ Analysis complete!")
        print("\nKey Insights Generated:")
        print("- Executive KPIs and metrics")
        print("- Customer segmentation analysis") 
        print("- Churn risk assessment")
        print("- Plan performance comparison")
        
        return True
        
    except Exception as e:
        print(f"❌ Analysis failed: {e}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)