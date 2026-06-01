"""
FinSight Analytics — Loan Default Risk Analysis
Script: Run SQL Queries Against Neon PostgreSQL Database
Client: Northgate Microfinance Bank
"""

from sqlalchemy import create_engine, text
import pandas as pd

# ── Connection String (Instructor's Database) ──────────────────────────────────
CONNECTION_STRING = "postgresql://neondb_owner:npg_EvQh0ARsT7VJ@ep-dry-rain-anldx78b-pooler.c-6.us-east-1.aws.neon.tech/neondb?sslmode=require"

engine = create_engine(CONNECTION_STRING)

def run_query(title, sql):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")
    with engine.connect() as conn:
        result = pd.read_sql(text(sql), conn)
        print(result.to_string(index=False))

print("\nConnecting to Neon database...")
print("Running all SQL queries...\n")

# ── Query 1 — Overall Default Rate ────────────────────────────────────────────
run_query("Business Question 1 — Overall Loan Default Rate", """
SELECT
    COUNT(*)                                          AS total_loans,
    SUM(loan_status)                                  AS total_defaults,
    COUNT(*) - SUM(loan_status)                       AS total_non_defaults,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)         AS default_rate_pct
FROM mandela_loan_data
""")

# ── Query 2 — Typical Defaulter Profile ───────────────────────────────────────
run_query("Business Question 2 — Typical Defaulter Profile", """
SELECT
    CASE WHEN loan_status = 1 THEN 'Defaulted' ELSE 'No Default' END AS status_label,
    ROUND(AVG(age), 1)                    AS avg_age,
    ROUND(AVG(income), 2)                 AS avg_income,
    ROUND(AVG(loan_amount), 2)            AS avg_loan_amount,
    ROUND(AVG(employment_length)::NUMERIC, 1) AS avg_employment_years,
    ROUND(AVG(creditscore), 1)            AS avg_credit_score,
    ROUND(AVG(dtiratio::NUMERIC), 3)      AS avg_dti_ratio
FROM mandela_loan_data
GROUP BY loan_status
ORDER BY loan_status
""")

# ── Query 3 — Income Influence on Default ─────────────────────────────────────
run_query("Business Question 4 — Default Rate by Income Band", """
SELECT
    CASE
        WHEN income < 30000  THEN '1. Below 30K'
        WHEN income < 50000  THEN '2. 30K - 50K'
        WHEN income < 75000  THEN '3. 50K - 75K'
        WHEN income < 100000 THEN '4. 75K - 100K'
        ELSE                      '5. Above 100K'
    END                                               AS income_band,
    COUNT(*)                                          AS total_borrowers,
    SUM(loan_status)                                  AS total_defaults,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)         AS default_rate_pct
FROM mandela_loan_data
GROUP BY income_band
ORDER BY income_band
""")

# ── Query 4 — Default Rate by Loan Grade ──────────────────────────────────────
run_query("Business Question 5 — Default Rate by Loan Grade", """
SELECT
    loan_grade,
    COUNT(*)                                          AS total_borrowers,
    SUM(loan_status)                                  AS total_defaults,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)         AS default_rate_pct
FROM mandela_loan_data
GROUP BY loan_grade
ORDER BY default_rate_pct DESC
""")

# ── Query 5 — Default Rate by Loan Intent ─────────────────────────────────────
run_query("Business Question 6 — Default Rate by Loan Intent", """
SELECT
    loan_intent,
    COUNT(*)                                          AS total_borrowers,
    SUM(loan_status)                                  AS total_defaults,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)         AS default_rate_pct
FROM mandela_loan_data
GROUP BY loan_intent
ORDER BY default_rate_pct DESC
""")

# ── Query 6 — Historical Default ──────────────────────────────────────────────
run_query("Business Question 7 — Historical Default vs Current Default", """
SELECT
    historical_default,
    COUNT(*)                                          AS total_borrowers,
    SUM(loan_status)                                  AS total_defaults,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)         AS default_rate_pct
FROM mandela_loan_data
GROUP BY historical_default
ORDER BY historical_default
""")

# ── Query 7 — Loan Percent Income ─────────────────────────────────────────────
run_query("Business Question 8 — Default Rate by Loan-to-Income Band", """
SELECT
    CASE
        WHEN loan_percent_income < 0.5  THEN '1. Below 0.5x'
        WHEN loan_percent_income < 1.0  THEN '2. 0.5x - 1x'
        WHEN loan_percent_income < 2.0  THEN '3. 1x - 2x'
        WHEN loan_percent_income < 4.0  THEN '4. 2x - 4x'
        ELSE                                 '5. Above 4x'
    END                                               AS loan_to_income_band,
    COUNT(*)                                          AS total_borrowers,
    SUM(loan_status)                                  AS total_defaults,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)         AS default_rate_pct
FROM mandela_loan_data
GROUP BY loan_to_income_band
ORDER BY loan_to_income_band
""")

# ── Query 8 — Summary Stats by Loan Status ────────────────────────────────────
run_query("Summary — Income, Loan Amount and Interest Rate by Loan Status", """
SELECT
    CASE WHEN loan_status = 1 THEN 'Defaulted' ELSE 'No Default' END AS status_label,
    ROUND(AVG(income), 2)                 AS avg_income,
    ROUND(AVG(loan_amount), 2)            AS avg_loan_amount,
    ROUND(AVG(interest_rate::NUMERIC), 2) AS avg_interest_rate
FROM mandela_loan_data
GROUP BY loan_status
ORDER BY loan_status
""")

# ── Query 9 — Cross Tabulation: Loan Grade vs Loan Status ─────────────────────
run_query("Cross Tabulation — Loan Grade vs Loan Status", """
SELECT
    loan_grade,
    SUM(CASE WHEN loan_status = 0 THEN 1 ELSE 0 END)  AS no_default,
    SUM(CASE WHEN loan_status = 1 THEN 1 ELSE 0 END)  AS defaulted,
    COUNT(*)                                           AS total,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)          AS default_rate_pct
FROM mandela_loan_data
GROUP BY loan_grade
ORDER BY default_rate_pct DESC
""")

# ── Query 10 — Risk Flag ──────────────────────────────────────────────────────
run_query("High Risk Borrowers — Risk Flag Analysis", """
SELECT
    risk_flag,
    COUNT(*)                                          AS total_borrowers,
    SUM(loan_status)                                  AS total_defaults,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)         AS default_rate_pct,
    ROUND(AVG(income), 2)                             AS avg_income,
    ROUND(AVG(loan_amount), 2)                        AS avg_loan_amount
FROM mandela_loan_data
GROUP BY risk_flag
ORDER BY default_rate_pct DESC
""")

# ── Query 11 — Home Status ────────────────────────────────────────────────────
run_query("Home Status vs Default Rate", """
SELECT
    home_status,
    COUNT(*)                                          AS total_borrowers,
    SUM(loan_status)                                  AS total_defaults,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)         AS default_rate_pct
FROM mandela_loan_data
GROUP BY home_status
ORDER BY default_rate_pct DESC
""")

print(f"\n{'='*60}")
print("  All queries completed successfully!")
print("  FinSight Analytics Ltd — Northgate Microfinance Bank")
print(f"{'='*60}\n")
