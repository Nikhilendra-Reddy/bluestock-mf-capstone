
"""
ETL Pipeline for Mutual Fund Analytics Platform
"""

import pandas as pd
import sqlite3
from pathlib import Path

# ----------------------------------
# Paths
# ----------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
DB_DIR = BASE_DIR / "data" / "db"

PROCESSED_DIR.mkdir(exist_ok=True)
DB_DIR.mkdir(exist_ok=True)

# ----------------------------------
# Load Datasets
# ----------------------------------

print("Loading datasets...")

fund_master = pd.read_csv(
    RAW_DIR / "01_fund_master.csv"
)

nav_history = pd.read_csv(
    RAW_DIR / "02_nav_history.csv"
)

investor_transactions = pd.read_csv(
    RAW_DIR / "08_investor_transactions.csv"
)

# ----------------------------------
# Basic Cleaning
# ----------------------------------

print("Cleaning data...")

fund_master = fund_master.drop_duplicates()

nav_history = nav_history.drop_duplicates()

investor_transactions = (
    investor_transactions
    .drop_duplicates()
)

# Remove missing values

fund_master = fund_master.dropna()

nav_history = nav_history.dropna()

investor_transactions = (
    investor_transactions
    .dropna()
)

# Date conversion

if 'date' in nav_history.columns:
    nav_history['date'] = pd.to_datetime(
        nav_history['date']
    )

if 'transaction_date' in investor_transactions.columns:
    investor_transactions[
        'transaction_date'
    ] = pd.to_datetime(
        investor_transactions[
            'transaction_date'
        ]
    )

# ----------------------------------
# Save Processed Files
# ----------------------------------

print("Saving cleaned files...")

fund_master.to_csv(
    PROCESSED_DIR /
    "fund_master_cleaned.csv",
    index=False
)

nav_history.to_csv(
    PROCESSED_DIR /
    "nav_history_cleaned.csv",
    index=False
)

investor_transactions.to_csv(
    PROCESSED_DIR /
    "investor_transactions_cleaned.csv",
    index=False
)

# ----------------------------------
# Load into SQLite
# ----------------------------------

print("Loading into SQLite...")

conn = sqlite3.connect(
    DB_DIR /
    "bluestock_mf.db"
)

fund_master.to_sql(
    "fund_master",
    conn,
    if_exists="replace",
    index=False
)

nav_history.to_sql(
    "nav_history",
    conn,
    if_exists="replace",
    index=False
)

investor_transactions.to_sql(
    "investor_transactions",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("ETL Pipeline Completed Successfully!")
print("Database Created: bluestock_mf.db")
