#!/usr/bin/env python3
"""
Data cleaning script for Cosmofone project
"""

import pandas as pd
import sys

sys.path.append('src')
from config import Config

def clean_customers_csv():
    input_file = Config.CSV_FILES["customers_original"]
    output_file = f"{Config.DATA_DIR}/customers_clean.csv"

    print(f"Loading {input_file}...")
    df = pd.read_csv(input_file)

    print(f"Original rows: {len(df)}")

    # Drop duplicates
    df = df.drop_duplicates(subset=["customer_id"], keep="first")

    print(f"Rows after removing duplicates: {len(df)}")

    # Normailze region
    df['region'] = df['region'].str.strip().str.capitalize()

    # Normalize plan type
    df['plan_type'] = df['plan_type'].str.strip().str.capitalize()

    df.to_csv(output_file, index=False)
    print(f"Cleaned file saved as {output_file}")

if __name__ == "__main__":
    clean_customers_csv()
