#!/usr/bin/env python3
"""
Data cleaning script for Cosmofone project
"""

import pandas as pd
import sys

sys.path.append('src')
from config import Config

def clean_customers_csv():
    input_file = Config.ORIGINAL_CSV_FILES["customers_original"]
    output_file = Config.CSV_FILES["customers"]

    print(f"Loading {input_file}...")
    df = pd.read_csv(input_file)

    print(f"Original rows: {len(df)}")

    # Drop duplicates
    df = df.drop_duplicates(subset=["customer_id"], keep="first")

    print(f"Rows after removing duplicates: {len(df)}")

    # Normalize region
    df['region'] = df['region'].str.strip().str.capitalize()

    # Normalize plan type
    df['plan_type'] = df['plan_type'].str.strip().str.capitalize()

    df.to_csv(output_file, index=False)
    print(f"Cleaned file saved as {output_file}")

def clean_billing_csv():
    input_file = Config.ORIGINAL_CSV_FILES["billing_original"]
    output_file = Config.CSV_FILES["billing"]

    print(f"Loading {input_file}...")
    df = pd.read_csv(input_file)

    print(f"Original rows: {len(df)}")

    # Drop duplicates
    df = df.drop_duplicates(keep="first")

    print(f"Rows after removing duplicates: {len(df)}")

    # Show all rows with ANY missing value
    na_amount_rows = df[df["amount"].isna()]
    print(na_amount_rows)

    rows = len(df)

    df = df.dropna(subset=['amount'])

    print(f"Dropped {rows - len(df)} rows due to missing amount.")

    # Normalize region
    df['payment_status'] = df['payment_status'].str.strip().str.capitalize()

    df.to_csv(output_file, index=False)
    print(f"Cleaned file saved as {output_file}")

if __name__ == "__main__":
    clean_customers_csv()
    clean_billing_csv()
