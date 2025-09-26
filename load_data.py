#!/usr/bin/env python3
"""
Main script to load Cosmofone data into PostgreSQL
Usage: python load_data.py
"""

import sys
import os
sys.path.append('src')

from src.database import DatabaseManager
from src.config import Config

def main():
    """Load all CSV data into PostgreSQL database"""
    print("🚀 COSMOFONE DATA LOADER")
    print("=" * 40)
    
    # Initialize database manager
    db = DatabaseManager()
    
    # Connect to database
    if not db.connect():
        print("❌ Cannot proceed without database connection")
        return False
    
    # Create schema
    if not db.create_schema():
        print("❌ Schema creation failed")
        return False
    
    # Load all CSV files
    success_count = 0
    for table_name, csv_file in Config.CSV_FILES.items():
        if os.path.exists(csv_file):
            if db.load_csv_to_table(table_name, csv_file):
                success_count += 1
        else:
            print(f"❌ File not found: {csv_file}")
    
    # Verify data loading
    print(f"\n📊 DATA VERIFICATION")
    total_records = 0
    for table_name in Config.CSV_FILES.keys():
        try:
            count = db.get_table_count(table_name)
            print(f"{table_name}: {count:,} records")
            total_records += count
        except Exception as e:
            print(f"❌ Error checking {table_name}: {e}")
    
    print(f"\n✅ Successfully loaded {success_count}/{len(Config.CSV_FILES)} tables")
    print(f"📈 Total records: {total_records:,}")
    print("\n🎉 Data loading complete! Ready for analysis.")
    
    return success_count == len(Config.CSV_FILES)

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)