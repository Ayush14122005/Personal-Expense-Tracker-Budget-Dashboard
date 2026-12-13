# Personal Expense Tracker and Budget Dashboard
**ABES 2nd Year B.Tech Data Analytics Project — Project No. 9**

## 1. Project Overview
The Personal Expense Tracker and Budget Dashboard is a data analytics project that analyses personal income and expenses using Python, Oracle SQL and Microsoft Power BI.

The project uses a Kaggle dataset containing 277 transaction records. It provides insights into total income, total expenses, net savings, monthly financial trends, category-wise expenses and account-wise expenses.

## 2. Dataset
**Source:** [Kaggle – My Expenses Data](https://www.kaggle.com/datasets/tharunprabu/my-expenses-data)

Dataset statistics:
- Total records: 277
- Income records: 46
- Expense records: 231
- Currency: 276 INR records and 1 USD record
- Period: November 2021 – March 2022

The `INR` column is used for standardised financial calculations.

## 3. Tools and Technologies
- Python 3
- Pandas and CSV
- Oracle Live SQL
- SQL and PL/SQL
- Microsoft Power BI Desktop
- Visual Studio Code
- Git and GitHub

## 4. Project Folder Structure
- `data/kaggle_expenses.csv` — Kaggle transaction dataset
- `python/expense_analysis.py` — Python data analysis
- `python/create_sql_inserts.py` — SQL INSERT statement generator
- `python/output/monthly_summary.csv` — Monthly financial summary
- `python/output/category_expenses.csv` — Category-wise expense summary
- `python/output/account_summary.csv` — Account-wise summary
- `sql/kaggle_inserts.sql` — Generated SQL INSERT statements
- `powerbi/Personal_Expense_Tracker_Dashboard.pbix` — Power BI dashboard
- `docs/PROJECT_REPORT.md` — Detailed project report

## 5. Python Analysis

Install the required package:
```bash
python -m pip install pandas
```

Run the analysis:
```bash
python python/expense_analysis.py
```

The script validates the transaction records and calculates income, expenses, net savings and monthly/category/account summaries.

### Analysis Results

| Metric | Result |
|---|---:|
| Valid Records | 277 |
| Skipped Records | 0 |
| Total Income | ₹54,754 |
| Total Expenses | ₹59,024 |
| Net Savings | -₹4,270 |

## 6. Oracle SQL Implementation

The project uses Oracle Live SQL to store and analyse transaction records.

Main database table:
`KAGGLE_TRANSACTIONS`

The table stores transaction date, account, category, subcategory, description, amount in INR, transaction type, original amount and currency.

Generate SQL statements:
```bash
python python/create_sql_inserts.py
```

The generated SQL file is:
`sql/kaggle_inserts.sql`

Execute the generated SQL statements in Oracle Live SQL.

Verify the inserted records:
```sql
SELECT COUNT(*) AS total_records
FROM kaggle_transactions;
```

Expected result: **277 records**.

## 7. Power BI Dashboard

Open:
`powerbi/Personal_Expense_Tracker_Dashboard.pbix`

The dashboard contains:

### KPI Cards
- Total Income
- Total Expenses
- Net Savings

### Charts
- Category-wise Expenses
- Monthly Income vs Expenses
- Account-wise Expenses

### Interactive Slicers
- Category
- Date
- Income/Expense Type
- Currency

All four slicers were tested, and the dashboard visuals respond to the selected filters.

## 8. Important Financial Formula

**Net Savings = Total Income − Total Expenses**

A negative value indicates that expenses exceeded income during the analysed period.

## 9. Limitations
- The dataset contains historical transactions from November 2021 to March 2022.
- The project does not directly connect to bank accounts.
- Automated budget alerts and expense predictions are not currently implemented.
- Analysis depends on the quality and completeness of the source dataset.

## 10. Future Scope
- Monthly budget planning
- Budget-versus-expense analysis
- Automatic expense tracking
- Bank statement integration
- Machine learning-based expense prediction
- Monthly reports and notifications
- Web or mobile application

## 11. Conclusion
This project demonstrates an end-to-end data analytics workflow using Python, Oracle SQL and Power BI. It successfully processes 277 transaction records, stores them in an Oracle database and presents useful financial insights through an interactive dashboard.

The project helps users understand their spending behaviour and financial position through data-driven analysis.
