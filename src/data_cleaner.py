#!/usr/bin/env python3
"""
Data cleaning functionality for Cosmofone project
"""

import pandas as pd
from .config import Config
from .logger import get_logger

class DataCleaner:
    """Handle data cleaning operations"""

    def __init__(self):
        self.logger = get_logger()

    def clean_customers_csv(self):
        """Clean customers CSV file"""
        input_file = Config.ORIGINAL_CSV_FILES["customers_original"]
        output_file = Config.CSV_FILES["customers"]

        self.logger.info(f"Loading {input_file}...")
        df = pd.read_csv(input_file)
        self.logger.metric("Original rows", f"{len(df):,}")

        # Drop duplicates
        df = df.drop_duplicates(subset=["customer_id"], keep="first")
        self.logger.metric("After deduplication", f"{len(df):,}")

        # Normalize region
        df['region'] = df['region'].str.strip().str.capitalize()

        # Normalize plan type
        df['plan_type'] = df['plan_type'].str.strip().str.title()

        # Save cleaned data
        df.to_csv(output_file, index=False)
        self.logger.success(f"Cleaned customers data saved to {output_file}")
        return True

    def clean_billing_csv(self):
        """Clean billing CSV file"""
        input_file = Config.ORIGINAL_CSV_FILES["billing_original"]
        output_file = Config.CSV_FILES["billing"]

        self.logger.info(f"Loading {input_file}...")
        df = pd.read_csv(input_file)
        self.logger.metric("Original rows", f"{len(df):,}")

        # Drop duplicates using available identifiers
        if 'billing_id' in df.columns:
            dedup_subset = ['billing_id']
        else:
            dedup_subset = ['customer_id', 'invoice_date', 'amount']
        df = df.drop_duplicates(subset=dedup_subset, keep="first")
        self.logger.metric("After deduplication", f"{len(df):,}")

        # Normalize payment status
        df['payment_status'] = df['payment_status'].astype(str).str.strip().str.title()
        df['payment_status'] = df['payment_status'].replace({'Payed': 'Paid'})

        # Save cleaned data
        df.to_csv(output_file, index=False)
        self.logger.success(f"Cleaned billing data saved to {output_file}")
        return True

    def clean_all(self):
        """Clean all data files"""
        self.logger.header("CLEANING ALL DATA FILES", width=35)

        try:
            self.logger.step("Cleaning customers data", 'clean')
            self.clean_customers_csv()

            self.logger.step("Cleaning billing data", 'clean')
            self.clean_billing_csv()

            self.logger.celebrate("All data cleaning completed successfully!")
            return True
        except Exception as e:
            self.logger.error(f"Data cleaning failed: {e}")
            return False
