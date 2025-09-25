#!/usr/bin/env python3
"""
Data cleaning script for Cosmofone project
"""

import pandas as pd
import sys

sys.path.append('src')
from src.config import Config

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


def clean_support_tickets_csv():
    input_file = Config.ORIGINAL_CSV_FILES["support_tickets_original"]
    output_file = Config.CSV_FILES["support_tickets"]

    print(f"Loading {input_file}...")
    df = pd.read_csv(input_file)

    print(f"Original rows: {len(df)}")

    # Drop duplicates based on key fields
    df = df.drop_duplicates(subset=["customer_id", "ticket_date", "issue_type"], keep="first")
    print(f"Rows after removing duplicates: {len(df)}")

    # Normalize text fields
    if 'issue_type' in df.columns:
        df['issue_type'] = df['issue_type'].astype(str).str.strip().str.capitalize()

    # Ensure resolution_time_hrs is numeric
    if 'resolution_time_hrs' in df.columns:
        df['resolution_time_hrs'] = pd.to_numeric(df['resolution_time_hrs'], errors='coerce')

    # Drop rows with missing critical fields
    before = len(df)
    df = df.dropna(subset=['customer_id', 'ticket_date', 'issue_type', 'resolution_time_hrs'])
    print(f"Dropped {before - len(df)} rows due to missing critical values.")

    # Save cleaned file
    df.to_csv(output_file, index=False)
    print(f"Cleaned file saved as {output_file}")

def clean_usage_csv():
    input_file = Config.ORIGINAL_CSV_FILES["usage_original"]
    output_file = Config.CSV_FILES["usage"]

    print(f"Loading {input_file}...")
    df = pd.read_csv(input_file)

    print(f"Original rows: {len(df)}")

    # Drop duplicates based on customer and month if available
    subset_cols = [col for col in ["customer_id", "usage_month"] if col in df.columns]
    if subset_cols:
        df = df.drop_duplicates(subset=subset_cols, keep="first")
        print(f"Rows after removing duplicates: {len(df)}")

    # Coerce numeric fields
    for col in ["call_minutes", "data_usage_gb", "num_sms"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')

    # Drop rows with missing critical fields
    critical_fields = [c for c in ["customer_id", "usage_month", "call_minutes", "data_usage_gb", "num_sms"] if c in df.columns]
    before = len(df)
    if critical_fields:
        df = df.dropna(subset=critical_fields)
    print(f"Dropped {before - len(df)} rows due to missing critical values.")

    # Save cleaned file
    df.to_csv(output_file, index=False)
    print(f"Cleaned file saved as {output_file}")

if __name__ == "__main__":
    clean_customers_csv()
    clean_billing_csv()
    clean_usage_csv()
    clean_support_tickets_csv()



def clean_support_tickets_csv():
    input_file = Config.ORIGINAL_CSV_FILES["support_tickets_original"]
    output_file = Config.CSV_FILES["support_tickets"]

    print(f"Loading {input_file}...")
    df = pd.read_csv(input_file)

    print(f"Original rows: {len(df)}")

    # Drop duplicates based on key fields
    df = df.drop_duplicates(subset=["customer_id", "ticket_date", "issue_type"], keep="first")
    print(f"Rows after removing duplicates: {len(df)}")

    # Normalize text fields
    if 'issue_type' in df.columns:
        df['issue_type'] = df['issue_type'].astype(str).str.strip().str.capitalize()

    # Ensure resolution_time_hrs is numeric
    if 'resolution_time_hrs' in df.columns:
        df['resolution_time_hrs'] = pd.to_numeric(df['resolution_time_hrs'], errors='coerce')

    # Drop rows with missing critical fields
    before = len(df)
    df = df.dropna(subset=['customer_id', 'ticket_date', 'issue_type', 'resolution_time_hrs'])
    print(f"Dropped {before - len(df)} rows due to missing critical values.")

    # Save cleaned file
    df.to_csv(output_file, index=False)
    print(f"Cleaned file saved as {output_file}")
