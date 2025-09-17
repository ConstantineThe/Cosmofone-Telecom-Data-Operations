#!/usr/bin/env python3
"""
Test script to verify the Cosmofone setup is working correctly
"""

import os
import sys
import pandas as pd

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from config import Config

def test_directory_structure():
    """Test that all required directories exist"""
    print("🧪 Testing directory structure...")
    
    required_dirs = ['src', 'data', 'utils']
    for directory in required_dirs:
        if os.path.exists(directory):
            print(f"✅ {directory}/ directory exists")
        else:
            print(f"❌ {directory}/ directory missing")

def test_csv_files():
    """Test that all CSV files exist and are readable"""
    print("\n🧪 Testing CSV files...")
    
    for table_name, filename in Config.CSV_FILES.items():
        if os.path.exists(filename):
            try:
                df = pd.read_csv(filename)
                print(f"✅ {filename}: {len(df)} rows, {len(df.columns)} columns")
            except Exception as e:
                print(f"❌ {filename}: Error reading - {e}")
        else:
            print(f"❌ {filename}: File not found")

def test_sql_schema():
    """Test that SQL schema file exists"""
    print("\n🧪 Testing SQL schema...")
    
    if os.path.exists(Config.SCHEMA_FILE):
        with open(Config.SCHEMA_FILE, 'r') as f:
            content = f.read()
            if 'CREATE TABLE' in content and 'CREATE OR REPLACE VIEW' in content:
                print("✅ SQL schema file looks good")
            else:
                print("⚠️  SQL schema file may be incomplete")
    else:
        print("❌ SQL schema file not found")

def test_data_quality():
    """Basic data quality checks"""
    print("\n🧪 Testing data quality...")
    
    # Check customers data
    customers_file = Config.CSV_FILES['customers']
    if os.path.exists(customers_file):
        df = pd.read_csv(customers_file)
        
        # Check for required columns
        required_cols = ['customer_id', 'name', 'region', 'plan_type']
        missing_cols = [col for col in required_cols if col not in df.columns]
        
        if not missing_cols:
            print("✅ Customer data has all required columns")
        else:
            print(f"❌ Customer data missing columns: {missing_cols}")
        
        # Check for duplicates
        if df['customer_id'].is_unique:
            print("✅ No duplicate customer IDs")
        else:
            print("❌ Duplicate customer IDs found")
    
    # Check data relationships
    customers_file = Config.CSV_FILES['customers']
    usage_file = Config.CSV_FILES['usage']
    
    if all(os.path.exists(f) for f in [customers_file, usage_file]):
        customers = pd.read_csv(customers_file)
        usage = pd.read_csv(usage_file)
        
        customer_ids = set(customers['customer_id'])
        usage_customer_ids = set(usage['customer_id'])
        
        orphaned = usage_customer_ids - customer_ids
        if not orphaned:
            print("✅ All usage records have valid customer IDs")
        else:
            print(f"⚠️  {len(orphaned)} usage records have invalid customer IDs")

def test_python_imports():
    """Test that all required Python modules can be imported"""
    print("\n🧪 Testing Python imports...")
    
    required_modules = [
        ('pandas', 'pd'),
        ('sqlalchemy', 'sa'),
        ('numpy', 'np')
    ]
    
    for module_name, alias in required_modules:
        try:
            __import__(module_name)
            print(f"✅ {module_name} import successful")
        except ImportError:
            print(f"❌ {module_name} import failed - run: pip install {module_name}")

def main():
    """Run all tests"""
    print("🔍 COSMOFONE SETUP VERIFICATION")
    print("=" * 50)
    
    test_directory_structure()
    test_python_imports()
    test_csv_files()
    test_sql_schema()
    test_data_quality()
    
    print("\n" + "=" * 50)
    print("✅ Setup verification complete!")
    print("\nIf all tests passed, you're ready to:")
    print("1. Set up PostgreSQL database")
    print("2. Run: python load_data.py")
    print("3. Run: python run_analysis.py")
    print("4. Run: python export_dashboards.py")

if __name__ == "__main__":
    main()