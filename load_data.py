"""
FinSight Analytics — Loan Default Risk Analysis
Script: Load CSV data into Neon PostgreSQL Database
Client: Northgate Microfinance Bank
"""

import pandas as pd
import numpy as np
from sqlalchemy import create_engine, text

# ── Connection String ──────────────────────────────────────────────────────────
CONNECTION_STRING = "postgresql://neondb_owner:npg_EvQh0ARsT7VJ@ep-dry-rain-anldx78b-pooler.c-6.us-east-1.aws.neon.tech/neondb?sslmode=require"

# ── Load and Transform Data ────────────────────────────────────────────────────
print("Loading CSV file...")
df = pd.read_csv('../data/Loan_default.csv')

# Rename columns to match project brief
df = df.rename(columns={
    'LoanAmount'  : 'loan_amount',
    'InterestRate': 'interest_rate',
    'LoanPurpose' : 'loan_intent',
    'Default'     : 'loan_status'
})

# Standardise all column names to lowercase
df.columns = [c.lower() for c in df.columns]

# Engineer missing columns
df['employment_length']   = (df['monthsemployed'] / 12).round(1)
df['loan_percent_income'] = (df['loan_amount'] / df['income']).round(4)

bins   = [299, 449, 499, 574, 649, 699, 749, 850]
labels = ['G', 'F', 'E', 'D', 'C', 'B', 'A']
df['loan_grade'] = pd.cut(df['creditscore'], bins=bins, labels=labels).astype(str)

def assign_home_status(row):
    if row['hasmortgage'] == 'Yes':
        return 'Mortgage'
    elif row['maritalstatus'] == 'Married':
        return 'Own'
    else:
        return 'Rent'

df['home_status'] = df.apply(assign_home_status, axis=1)

df['historical_default'] = np.where(
    (df['creditscore'] < 500) & (df['dtiratio'] > 0.6), 'Y', 'N'
)

high_risk_grades = ['D', 'E', 'F', 'G']
df['risk_flag'] = np.where(
    (df['loan_percent_income'] > 0.3) & (df['loan_grade'].isin(high_risk_grades)),
    'High Risk', 'Normal'
)

print(f"Data prepared. Shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")

# ── Connect and Load ───────────────────────────────────────────────────────────
print("\nConnecting to Neon database...")
engine = create_engine(CONNECTION_STRING)

with engine.connect() as conn:
    print("Connected successfully!")

    # Drop table if it already exists
    conn.execute(text("DROP TABLE IF EXISTS mandela_loan_data"))
    conn.commit()
    print("Old table dropped (if existed).")

# Load dataframe into PostgreSQL table
print("\nLoading data into database — this may take a minute...")
df.to_sql('mandela_loan_data', engine, if_exists='replace', index=False, chunksize=5000)

print("\n✅ Data loaded successfully into table: mandela_loan_data")
print(f"   Total rows loaded: {len(df):,}")

# ── Verify ─────────────────────────────────────────────────────────────────────
with engine.connect() as conn:
    result = conn.execute(text("SELECT COUNT(*) FROM mandela_loan_data"))
    count = result.fetchone()[0]
    print(f"   Verified row count in database: {count:,}")

print("\nYou can now run the SQL query files in the sql/ folder.")
