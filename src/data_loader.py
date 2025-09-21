#!/usr/bin/env python3
"""
Data loading functionality for Cosmofone project
"""

import os
from .database import DatabaseManager
from .config import Config
from .logger import get_logger

class DataLoader:
    """Handle data loading operations"""

    def __init__(self):
        self.db = DatabaseManager()
        self.logger = get_logger()

    def print_effective_config(self):
        """Print current database configuration"""
        info = Config.get_db_info()
        self.logger.subheader("Database Configuration", 'database')
        self.logger.info(f"  Host: {info['host']}")
        self.logger.info(f"  Port: {info['port']}")
        self.logger.info(f"  Database: {info['database']}")
        self.logger.info(f"  User: {info['user']}")
        self.logger.info(f"  Password: {info['password']} (masked)")

    def check_csv_files(self):
        """Check if required CSV files exist"""
        missing_files = []
        for name, path in Config.CSV_FILES.items():
            if not os.path.exists(path):
                missing_files.append(path)

        if missing_files:
            self.logger.error("Missing required CSV files:")
            for file in missing_files:
                self.logger.info(f"   - {file}")
            self.logger.tip("Run data cleaning first: python cosmofone.py clean")
            return False

        self.logger.success("All required CSV files found")
        return True

    def load_all(self):
        """Load all CSV data into PostgreSQL database"""
        self.logger.header("COSMOFONE DATA LOADER", width=40)

        # Validate configuration first
        try:
            Config.validate_config()
        except ValueError as e:
            self.logger.error(f"Configuration error: {e}")
            self.logger.tip("Set required environment variables or create a .env file")
            return False

        # Check CSV files
        if not self.check_csv_files():
            return False

        # Print configuration
        self.print_effective_config()

        # Connect to database
        self.logger.step("Connecting to database", 'database')
        if not self.db.connect():
            self.logger.error("Failed to connect to database")
            return False

        # Initialize database schema
        self.logger.step("Setting up database schema", 'setup')
        if not self.db.initialize_schema():
            self.logger.error("Failed to initialize schema")
            return False

        # Load data
        self.logger.step("Loading data", 'load')
        if not self.db.load_csv_data():
            self.logger.error("Failed to load data")
            return False

        self.logger.celebrate("Data loading completed successfully!")
        return True
