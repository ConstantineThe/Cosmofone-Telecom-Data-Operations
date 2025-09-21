#!/usr/bin/env python3
"""
Database operations for Cosmofone Data Operations
"""

import os
import pandas as pd
from sqlalchemy import create_engine, text
from .config import Config

class DatabaseManager:
    def __init__(self, db_url=None):
        """Initialize database manager"""
        self.db_url = db_url or Config.get_db_url()
        self.engine = None
        
    def connect(self):
        """Create database connection with helpful diagnostics"""
        try:
            self.engine = create_engine(self.db_url, pool_pre_ping=True)
            # Test connection
            with self.engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            info = Config.get_db_info()
            print(f"✅ Database connection established (host={info['host']} port={info['port']} db={info['database']} user={info['user']})")
            return True
        except Exception as e:
            info = Config.get_db_info()
            print("❌ Database connection failed.")
            print(f"   → Host={info['host']} Port={info['port']} DB={info['database']} User={info['user']}")
            print(f"   → Error: {e}")
            print("   Troubleshooting:")
            # Targeted tips for common auth failures
            msg_lower = str(e).lower()
            if "password authentication failed" in msg_lower or "authentication failed" in msg_lower:
                print("   - Password authentication failed for the specified user.")
                print("   - Verify DB_USER and DB_PASSWORD in your environment or .env file match the actual Postgres role.")
                env_hint = ".env present" if os.path.exists('.env') else "no .env (using OS env vars)"
                print(f"   - Configuration source hint: {env_hint}")
                print("   - To reset the password in psql:")
                print("       ALTER USER cosmofone_user WITH PASSWORD 'your_actual_password';")
                print("     Or create the role/database using utils/setup_database.sql and then update .env accordingly.")
            else:
                print("   - Ensure PostgreSQL is running and reachable on the network (port 5432 by default).")
                print("   - Verify credentials in environment variables: DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD.")
                print("   - If using cloud Postgres, you may need SSL; set ?sslmode=require via SQLAlchemy URL or DB params.")
                print("   - Ensure psycopg2-binary is installed (see requirements.txt).")
            return False
    
    def create_schema(self):
        """Create database schema from SQL file, executing statements individually for robustness"""
        try:
            with open(Config.SCHEMA_FILE, 'r') as f:
                schema_sql = f.read()

            statements = [s.strip() for s in schema_sql.split(';') if s.strip()]
            if not statements:
                print("⚠️ Schema file is empty or malformed.")
                return False

            with self.engine.begin() as conn:  # transactional
                for stmt in statements:
                    # Skip SQL comments-only lines
                    if all(line.strip().startswith('--') or line.strip() == '' for line in stmt.splitlines()):
                        continue
                    conn.execute(text(stmt))

            print("✅ Database schema created successfully")
            return True
        except Exception as e:
            print(f"❌ Schema creation failed: {e}")
            # Try to hint at common cause if CREATE VIEW fails due to missing tables
            print("   Hint: If this failed on a CREATE VIEW, ensure base tables were created successfully.")
            return False

    # ---- Compatibility helpers used by DataLoader ----
    def initialize_schema(self):
        """Compatibility wrapper for schema initialization (calls create_schema)."""
        return self.create_schema()

    def load_csv_data(self):
        """Compatibility wrapper: load all configured CSVs into their tables in a safe order."""
        order = ['customers', 'usage', 'billing', 'support_tickets']
        success = True
        for table in order:
            csv_file = Config.CSV_FILES.get(table)
            if not csv_file:
                print(f"⚠️ No CSV configured for table '{table}', skipping")
                continue
            if not self.load_csv_to_table(table, csv_file):
                success = False
        return success
    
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

    def close(self):
        """Close database connection and dispose the SQLAlchemy engine"""
        try:
            if self.engine is not None:
                # Dispose of the connection pool and related resources
                self.engine.dispose()
                self.engine = None
                print("🔌 Database connection closed")
        except Exception as e:
            print(f"⚠️ Error while closing database connection: {e}")