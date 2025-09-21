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
    DB_PASSWORD = os.getenv('DB_PASSWORD')  # No default - must be set explicitly

    @classmethod
    def validate_config(cls):
        """Validate that required configuration is present"""
        missing = []
        if not cls.DB_PASSWORD:
            missing.append('DB_PASSWORD')
        if not cls.DB_USER:
            missing.append('DB_USER')
        if not cls.DB_NAME:
            missing.append('DB_NAME')

        if missing:
            raise ValueError(f"Missing required environment variables: {', '.join(missing)}")

        return True
    
    @classmethod
    def get_db_url(cls):
        """Generate database URL with proper encoding"""
        password = quote_plus(cls.DB_PASSWORD)
        return f"postgresql+psycopg2://{cls.DB_USER}:{password}@{cls.DB_HOST}:{cls.DB_PORT}/{cls.DB_NAME}"

    @classmethod
    def get_db_info(cls, mask_password=True):
        """Return dict with effective DB connection info (password masked by default)."""
        pwd = cls.DB_PASSWORD
        if mask_password and pwd is not None:
            if len(pwd) <= 2:
                masked = '*' * len(pwd)
            else:
                masked = pwd[:1] + '*' * max(2, len(pwd) - 2) + pwd[-1:]
        else:
            masked = pwd
        return {
            'host': cls.DB_HOST,
            'port': cls.DB_PORT,
            'database': cls.DB_NAME,
            'user': cls.DB_USER,
            'password': masked,
        }
    
    # File paths
    DATA_DIR = 'data'
    CSV_FILES = {
        'customers': f'{DATA_DIR}/customers_clean.csv',
        'usage': f'{DATA_DIR}/usage.csv',
        'billing': f'{DATA_DIR}/billing_clean.csv',
        'support_tickets': f'{DATA_DIR}/support_tickets.csv'
    }

    ORIGINAL_CSV_FILES = {
        'customers_original': f'{DATA_DIR}/customers.csv',
        'billing_original': f'{DATA_DIR}/billing.csv',
    }
    
    SCHEMA_FILE = f'{DATA_DIR}/telecom_schema_and_views.sql'
    EXPORT_DIR = 'exports'
    
    # Business logic settings
    CHURN_RISK_DAYS = 90
    HIGH_USAGE_THRESHOLD = 30  # GB
    MEDIUM_USAGE_THRESHOLD = 10  # GB
    HIGH_RISK_TICKETS = 2
    HIGH_RISK_UNPAID_BILLS = 1

    # Logging settings
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = os.getenv('LOG_FILE', 'logs/cosmofone.log')
    CONSOLE_ONLY = os.getenv('CONSOLE_ONLY', 'false').lower() == 'true'