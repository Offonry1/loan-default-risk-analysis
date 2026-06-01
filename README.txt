PROJECT HANDOVER NOTE
=====================
Project Title  : Loan Default Risk Analysis
Client         : Northgate Microfinance Bank
Prepared by    : FinSight Analytics Ltd
Dataset        : 255,347 loan records (Loan_default.csv)

PROJECT SUMMARY
---------------
This project analysed 255,347 historical loan records provided by Northgate Microfinance Bank
to identify the key factors that predict loan default. The overall default rate in the dataset
was found to be 11.61%, meaning approximately 1 in every 9 borrowers failed to repay their loan.

The analysis found that borrowers who defaulted earned on average USD 12,054 less annually,
borrowed USD 19,162 more, and were charged higher interest rates than those who repaid
successfully. Statistical testing confirmed that these differences are significant and not
the result of random variation in the data.

Based on the full analysis, three variables are recommended as the bank's primary risk
indicators: Income, Loan-Percent-Income (loan amount relative to annual income), and
Credit Score. Monitoring these three variables at the point of application would allow
the bank to identify high-risk borrowers before loans are approved.

TOOLS USED
----------
- Python 3 (Jupyter Notebook)
- pandas, numpy — data loading, cleaning and transformation
- matplotlib, seaborn — data visualisation
- scipy.stats — statistical testing (t-tests and chi-square)
- Microsoft PowerPoint — presentation of findings

FILES INCLUDED
--------------
analysis.ipynb     — Complete Jupyter Notebook with all code, outputs and markdown explanations
presentation.pptx  — 7-slide summary deck prepared for the bank's risk management team
README.txt         — This handover note

All five project phases have been completed: Data Loading, Data Cleaning, Exploratory
Data Analysis, Visualisation, and Statistical Testing. The notebook runs fully from top
to bottom without errors. All charts are saved to the outputs folder.

FinSight Analytics Ltd — prepared for Northgate Microfinance Bank
