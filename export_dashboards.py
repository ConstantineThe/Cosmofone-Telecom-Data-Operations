#!/usr/bin/env python3
"""
Main script to export data for dashboard tools
Usage: python export_dashboards.py
"""

import sys
sys.path.append('src')

from src.exporters import DashboardExporter
from src.database import DatabaseManager

def main():
    """Export all dashboard data"""
    print("📊 COSMOFONE DASHBOARD EXPORTER")
    print("=" * 45)
    
    try:
        # Initialize exporter
        db = DatabaseManager()
        if not db.connect():
            print("❌ Cannot connect to database")
            return False
        
        exporter = DashboardExporter(db)
        
        # Export all dashboard data
        exporter.export_all()
        
        print("\n" + "=" * 45)
        print("✅ Dashboard export complete!")
        print("\nNext Steps:")
        print("1. Import CSV files into your BI tool")
        print("2. Create visualizations using the exported data")
        print("3. Build executive, customer, and operational dashboards")
        
        return True
        
    except Exception as e:
        print(f"❌ Export failed: {e}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)