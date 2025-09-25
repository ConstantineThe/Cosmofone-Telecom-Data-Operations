#!/usr/bin/env python3
"""
Configuration settings for Cosmofone Data Operations
"""

import os
from urllib.parse import quote_plus

# Try to load .env file if python-dotenv is available
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    # python-dotenv not installed, continue with system environment variables
    pass

class Config:
    # Database Configuration
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = os.getenv('DB_PORT', '5432')
    DB_NAME = os.getenv('DB_NAME', 'cosmofone_db')
    DB_USER = os.getenv('DB_USER', 'cosmofone_user')
    DB_PASSWORD = os.getenv('DB_PASSWORD', 'your_password')
    
    @classmethod
    def get_db_url(cls):
        """Generate database URL with proper encoding"""
        password = quote_plus(cls.DB_PASSWORD)
        return f"postgresql://{cls.DB_USER}:{password}@{cls.DB_HOST}:{cls.DB_PORT}/{cls.DB_NAME}"
    
    # File paths
    DATA_DIR = 'data'
    CSV_FILES = {
        'customers': f'{DATA_DIR}/customers_clean.csv',
        'usage': f'{DATA_DIR}/usage_clean.csv',
        'billing': f'{DATA_DIR}/billing_clean.csv',
        'support_tickets': f'{DATA_DIR}/support_tickets_clean.csv'
    }

    ORIGINAL_CSV_FILES = {
        'customers_original': f'{DATA_DIR}/customers.csv',
        'billing_original': f'{DATA_DIR}/billing.csv',
        'usage_original': f'{DATA_DIR}/usage.csv',
        'support_tickets_original': f'{DATA_DIR}/support_tickets.csv',
    }
    
    SCHEMA_FILE = f'{DATA_DIR}/telecom_schema_and_views.sql'
    EXPORT_DIR = 'exports'
    
    # Business logic settings
    CHURN_RISK_DAYS = 90
    HIGH_USAGE_THRESHOLD = 30  # GB
    MEDIUM_USAGE_THRESHOLD = 10  # GB
    HIGH_RISK_TICKETS = 2
    HIGH_RISK_UNPAID_BILLS = 1