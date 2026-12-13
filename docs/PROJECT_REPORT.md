# Personal Expense Tracker and Budget Dashboard
## Project Report — ABES B.Tech Data Analytics Project

### 1. Abstract
The Personal Expense Tracker and Budget Dashboard is a data analytics project developed to analyse personal income and expenses. It uses a Kaggle dataset containing 277 transaction records. Python is used for data processing and analysis, Oracle SQL is used for structured data storage and queries, and Microsoft Power BI is used to create an interactive dashboard.

The project provides insights into total income, total expenses, net savings, category-wise spending, monthly financial trends, and account-wise expenses.

### 2. Problem Statement
Managing personal finances can be difficult when income and expense records are stored in different places. People may not easily identify their major spending categories or understand how their expenses change over time.

This project provides a centralised analytical dashboard to help users understand their financial activities and make better spending decisions.

### 3. Objectives
- Analyse personal income and expense records.
- Clean and validate transaction data using Python.
- Calculate total income, total expenses and net savings.
- Analyse expenses by category.
- Compare monthly income and expenses.
- Analyse expenses by account.
- Store transaction records in an Oracle SQL database.
- Build an interactive Power BI dashboard using slicers and visualisations.

### 4. Dataset Description
The project uses the Kaggle dataset **My Expenses Data**.

Dataset source: https://www.kaggle.com/datasets/tharunprabu/my-expenses-data

Dataset details:
- Total records: 277
- Expense records: 231
- Income records: 46
- INR records: 276
- USD records: 1
- Date range: November 2021 to March 2022

The dataset contains fields such as Date, Account, Category, Subcategory, Note, INR, Income/Expense, Amount and Currency.

The INR column is used as the standardised amount for financial calculations.

### 5. Tools and Technologies
- **Python:** Data cleaning, validation and financial analysis.
- **Pandas / CSV:** Data handling and processing.
- **Oracle SQL:** Database creation, transaction storage and SQL queries.
- **PL/SQL:** Database programming and procedure implementation.
- **Microsoft Power BI:** Interactive dashboard development.
- **Visual Studio Code:** Writing and managing project files.
- **GitHub:** Project version control and code hosting.

### 6. Methodology
1. Download the expense dataset from Kaggle.
2. Import the CSV file into the project data folder.
3. Inspect the dataset structure and column names.
4. Validate transaction dates and financial amounts using Python.
5. Separate income and expense records.
6. Calculate total income, total expenses and net savings.
7. Generate monthly, category-wise and account-wise summaries.
8. Generate SQL INSERT statements using Python.
9. Create an Oracle database table and insert the 277 transaction records.
10. Verify the database records using SQL queries.
11. Import the dataset into Power BI.
12. Create KPI cards, charts and interactive slicers.
13. Arrange and format the dashboard and test its interactions.

### 7. Python Analysis Results

The Python analysis successfully processed all 277 records.

| Metric | Result |
|---|---:|
| Valid records | 277 |
| Skipped records | 0 |
| Total Income | ₹54,754.00 |
| Total Expenses | ₹59,024.00 |
| Net Savings | -₹4,270.00 |

**Net Savings Formula:**

Net Savings = Total Income - Total Expenses

A negative net savings value indicates that total expenses were greater than total income during the dataset period.

### 8. Monthly Financial Summary

| Month | Income (₹) | Expenses (₹) | Savings (₹) |
|---|---:|---:|---:|
| November 2021 | 4,003.00 | 3,620.40 | 382.60 |
| December 2021 | 12,310.00 | 16,334.44 | -4,024.44 |
| January 2022 | 19,641.00 | 20,679.51 | -1,038.51 |
| February 2022 | 18,200.00 | 17,864.65 | 335.35 |
| March 2022 | 600.00 | 525.00 | 75.00 |

The monthly analysis helps identify periods when expenses were higher or lower than income.

### 9. Oracle SQL Implementation

Oracle Live SQL was used to create a transaction table named `kaggle_transactions`.

The table stores:
- Transaction ID
- Transaction Date
- Account Name
- Category
- Subcategory
- Description
- Amount in INR
- Transaction Type
- Original Amount
- Currency

Python was used to generate SQL INSERT statements from the Kaggle dataset.

**Database verification:**
- Total records inserted: 277
- Income and expense records were verified using SQL GROUP BY queries.
- Transaction amounts were stored in the Oracle database.

### 10. Power BI Dashboard

An interactive dashboard was created in Microsoft Power BI using the Kaggle expense dataset.

**A. KPI Cards**
1. Total Income — ₹54,754
2. Total Expenses — ₹59,024
3. Net Savings — -₹4,270

**B. Charts**
1. Category-wise Expenses — Displays spending across different categories.
2. Monthly Income vs Expenses — Compares monthly income and expenses.
3. Account-wise Expenses — Displays expenses for different accounts.

**C. Interactive Slicers**
- Category
- Date
- Income/Expense Type
- Currency

The slicers were tested, and the dashboard visuals update when selections are changed.

### 11. Data Quality and Validation
- All 277 transaction records were successfully processed.
- No records were skipped during Python analysis.
- Income and expense records were separated using the transaction type.
- INR values were used for consistent financial calculations.
- The original currency and amount fields were retained for reference.
- Oracle SQL record count was verified against the source dataset.
- Power BI slicers were tested for interactive filtering.

### 12. Limitations
- The dataset contains a limited number of historical transactions.
- The dataset covers November 2021 to March 2022.
- The dashboard analyses recorded financial transactions and does not connect directly to bank accounts.
- The current dashboard focuses on income and expense analysis; automated budget alerts are not implemented.
- Financial insights depend on the accuracy and completeness of the source dataset.

### 13. Future Scope
The project can be extended with:
- Monthly budget creation and budget-versus-expense analysis.
- Automatic expense tracking.
- User authentication.
- Bank statement import.
- Expense prediction using machine learning.
- Monthly financial reports and notifications.
- A web or mobile application.

### 14. Conclusion
The Personal Expense Tracker and Budget Dashboard demonstrates an end-to-end data analytics workflow using Python, Oracle SQL and Microsoft Power BI.

The project successfully processes 277 Kaggle transaction records, calculates important financial indicators, stores the records in an Oracle database and presents interactive financial insights through a Power BI dashboard.

It helps users understand their income, expenses, savings and spending patterns through clear data visualisations.
