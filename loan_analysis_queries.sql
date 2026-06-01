-- ============================================================
-- FinSight Analytics Ltd
-- Client: Northgate Microfinance Bank
-- Project: Loan Default Risk Analysis
-- File: loan_analysis_queries.sql
-- Description: SQL queries answering all 10 business questions
-- ============================================================


-- ── QUERY 1 ─────────────────────────────────────────────────
-- Business Question 1: What is the overall loan default rate?
-- ────────────────────────────────────────────────────────────
SELECT
    COUNT(*)                                              AS total_loans,
    SUM(loan_status)                                      AS total_defaults,
    COUNT(*) - SUM(loan_status)                           AS total_non_defaults,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)             AS default_rate_pct
FROM mandela_loan_data;


-- ── QUERY 2 ─────────────────────────────────────────────────
-- Business Question 2: What does the typical defaulting
-- borrower look like?
-- ────────────────────────────────────────────────────────────
SELECT
    loan_status,
    CASE WHEN loan_status = 1 THEN 'Defaulted' ELSE 'No Default' END AS status_label,
    ROUND(AVG(age), 1)                    AS avg_age,
    ROUND(AVG(income), 2)                 AS avg_income,
    ROUND(AVG(loan_amount), 2)            AS avg_loan_amount,
    ROUND(AVG(employment_length), 1)      AS avg_employment_years,
    ROUND(AVG(creditscore), 1)            AS avg_credit_score,
    ROUND(AVG(dtiratio::NUMERIC), 3)      AS avg_dti_ratio
FROM mandela_loan_data
GROUP BY loan_status
ORDER BY loan_status;


-- ── QUERY 3 ─────────────────────────────────────────────────
-- Business Question 4: Does income level influence default?
-- ────────────────────────────────────────────────────────────
SELECT
    CASE
        WHEN income < 30000  THEN '1. Below 30K'
        WHEN income < 50000  THEN '2. 30K - 50K'
        WHEN income < 75000  THEN '3. 50K - 75K'
        WHEN income < 100000 THEN '4. 75K - 100K'
        ELSE                      '5. Above 100K'
    END                                                   AS income_band,
    COUNT(*)                                              AS total_borrowers,
    SUM(loan_status)                                      AS total_defaults,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)             AS default_rate_pct
FROM mandela_loan_data
GROUP BY income_band
ORDER BY income_band;


-- ── QUERY 4 ─────────────────────────────────────────────────
-- Business Question 5: Does loan grade affect default rate?
-- ────────────────────────────────────────────────────────────
SELECT
    loan_grade,
    COUNT(*)                                              AS total_borrowers,
    SUM(loan_status)                                      AS total_defaults,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)             AS default_rate_pct
FROM mandela_loan_data
GROUP BY loan_grade
ORDER BY default_rate_pct DESC;


-- ── QUERY 5 ─────────────────────────────────────────────────
-- Business Question 6: Is there a relationship between
-- loan intent and default status?
-- ────────────────────────────────────────────────────────────
SELECT
    loan_intent,
    COUNT(*)                                              AS total_borrowers,
    SUM(loan_status)                                      AS total_defaults,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)             AS default_rate_pct
FROM mandela_loan_data
GROUP BY loan_intent
ORDER BY default_rate_pct DESC;


-- ── QUERY 6 ─────────────────────────────────────────────────
-- Business Question 7: Do borrowers with a historical
-- default record default again at a higher rate?
-- ────────────────────────────────────────────────────────────
SELECT
    historical_default,
    COUNT(*)                                              AS total_borrowers,
    SUM(loan_status)                                      AS total_defaults,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)             AS default_rate_pct
FROM mandela_loan_data
GROUP BY historical_default
ORDER BY historical_default;


-- ── QUERY 7 ─────────────────────────────────────────────────
-- Business Question 8: Does loan amount as a percentage
-- of income affect default risk?
-- ────────────────────────────────────────────────────────────
SELECT
    CASE
        WHEN loan_percent_income < 0.5  THEN '1. Below 0.5x'
        WHEN loan_percent_income < 1.0  THEN '2. 0.5x - 1x'
        WHEN loan_percent_income < 2.0  THEN '3. 1x - 2x'
        WHEN loan_percent_income < 4.0  THEN '4. 2x - 4x'
        ELSE                                 '5. Above 4x'
    END                                                   AS loan_to_income_band,
    COUNT(*)                                              AS total_borrowers,
    SUM(loan_status)                                      AS total_defaults,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)             AS default_rate_pct
FROM mandela_loan_data
GROUP BY loan_to_income_band
ORDER BY loan_to_income_band;


-- ── QUERY 8 ─────────────────────────────────────────────────
-- Summary statistics of Income, Loan Amount and Interest Rate
-- grouped by Loan Status
-- ────────────────────────────────────────────────────────────
SELECT
    CASE WHEN loan_status = 1 THEN 'Defaulted' ELSE 'No Default' END AS status_label,
    ROUND(AVG(income), 2)                 AS avg_income,
    ROUND(AVG(loan_amount), 2)            AS avg_loan_amount,
    ROUND(AVG(interest_rate::NUMERIC), 2) AS avg_interest_rate,
    ROUND(MIN(income), 2)                 AS min_income,
    ROUND(MAX(income), 2)                 AS max_income
FROM mandela_loan_data
GROUP BY loan_status
ORDER BY loan_status;


-- ── QUERY 9 ─────────────────────────────────────────────────
-- Cross tabulation: Loan Grade vs Loan Status
-- ────────────────────────────────────────────────────────────
SELECT
    loan_grade,
    SUM(CASE WHEN loan_status = 0 THEN 1 ELSE 0 END)     AS no_default,
    SUM(CASE WHEN loan_status = 1 THEN 1 ELSE 0 END)     AS defaulted,
    COUNT(*)                                              AS total,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)             AS default_rate_pct
FROM mandela_loan_data
GROUP BY loan_grade
ORDER BY default_rate_pct DESC;


-- ── QUERY 10 ────────────────────────────────────────────────
-- High Risk Borrowers — filter using Risk_Flag
-- ────────────────────────────────────────────────────────────
SELECT
    risk_flag,
    COUNT(*)                                              AS total_borrowers,
    SUM(loan_status)                                      AS total_defaults,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)             AS default_rate_pct,
    ROUND(AVG(income), 2)                                 AS avg_income,
    ROUND(AVG(loan_amount), 2)                            AS avg_loan_amount
FROM mandela_loan_data
GROUP BY risk_flag
ORDER BY default_rate_pct DESC;


-- ── QUERY 11 ────────────────────────────────────────────────
-- Home Status vs Default Rate
-- ────────────────────────────────────────────────────────────
SELECT
    home_status,
    COUNT(*)                                              AS total_borrowers,
    SUM(loan_status)                                      AS total_defaults,
    ROUND(AVG(loan_status::NUMERIC) * 100, 2)             AS default_rate_pct
FROM mandela_loan_data
GROUP BY home_status
ORDER BY default_rate_pct DESC;
