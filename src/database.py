#!/usr/bin/env python3
"""
Database operations for Cosmofone Data Operations
"""

import pandas as pd
from sqlalchemy import create_engine, text
from .config import Config

class DatabaseManager:
    def __init__(self, db_url=None):
        """Initialize database manager"""
        self.db_url = db_url or Config.get_db_url()
        self.engine = None
        
    def connect(self):
        """Create database connection"""
        try:
            self.engine = create_engine(self.db_url)
            # Test connection
            with self.engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            print("✅ Database connection established")
            return True
        except Exception as e:
            print(f"❌ Database connection failed: {e}")
            return False
    
    def create_schema(self):
        """Create database schema from SQL file"""
        try:
            with open(Config.SCHEMA_FILE, 'r') as f:
                schema_sql = f.read()
            
            with self.engine.connect() as conn:
                conn.execute(text(schema_sql))
                conn.commit()
            
            print("✅ Database schema created successfully")
            return True
        except Exception as e:
            print(f"❌ Schema creation failed: {e}")
            return False
    
    def load_csv_to_table(self, table_name, csv_file):
        """Load single CSV file to database table"""
        try:
            df = pd.read_csv(csv_file)
            
            # Data type conversions based on table
            if table_name == 'customers':
                df['signup_date'] = pd.to_datetime(df['signup_date'])
            elif table_name == 'usage':
                df['usage_month'] = pd.to_datetime(df['usage_month'])
            elif table_name == 'billing':
                df['invoice_date'] = pd.to_datetime(df['invoice_date'])
            elif table_name == 'support_tickets':
                df['ticket_date'] = pd.to_datetime(df['ticket_date'])
            
            df.to_sql(table_name, self.engine, if_exists='append', index=False)
            print(f"✅ Loaded {len(df)} records into {table_name}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to load {table_name}: {e}")
            return False
    
    def execute_query(self, query):
        """Execute SQL query and return DataFrame"""
        with self.engine.connect() as conn:
            return pd.read_sql(query, conn)
    
    def get_table_count(self, table_name):
        """Get record count for a table"""
        with self.engine.connect() as conn:
            result = conn.execute(text(f"SELECT COUNT(*) FROM {table_name}"))
            return result.scalar()