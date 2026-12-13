# Personal Expense Tracker and Budget Dashboard
**ABES 2nd Year B.Tech Data Analyst Project — Project No. 9**

## 1. Project overview
This project analyses personal expenses by month and category, compares actual spending with planned budgets, identifies refunds and uncategorised entries, and presents the results in a Power BI dashboard.

## 2. Tools
- Python 3
- pandas
- Oracle Database / Oracle SQL Developer
- Power BI Desktop

## 3. Folder structure
- `data/expenses_raw.csv` — sample input transactions
- `data/monthly_budgets.csv` — monthly category budgets
- `python/expense_analysis.py` — cleaning and analysis
- `sql/expense_tracker.sql` — Oracle DDL, views, queries and PL/SQL procedure
- `powerbi/POWER_BI_GUIDE.md` — dashboard build instructions
- `docs/PROJECT_REPORT.md` — report content
- `docs/TEST_CASES.md` — validation plan

## 4. Run Python analysis
Open a terminal in this project folder:
```bash
python -m pip install pandas
python python/expense_analysis.py
```
The script creates `expenses_clean.csv`, `monthly_summary.csv`, and `category_summary.csv` in `data/`.

## 5. Oracle setup
1. Open Oracle SQL Developer and connect to your schema.
2. Run `sql/expense_tracker.sql` to create the tables, views and procedure.
3. Use **Import Data** on `EXPENSES` and import `data/expenses_clean.csv`.
4. Import `data/monthly_budgets.csv` into `MONTHLY_BUDGETS`.
5. Enable DBMS Output and run:
```sql
SET SERVEROUTPUT ON;
EXEC check_monthly_budget('2026-03');
```
If your SQL Developer import wizard maps date columns differently, use `TO_DATE` in the import mapping or load through an external table/SQL*Loader.

## 6. Power BI
Follow `powerbi/POWER_BI_GUIDE.md`. Connect to the cleaned CSV and budget CSV. A native `.pbix` file must be saved from Power BI Desktop; it cannot be authored by this Python package.

## 7. Important definitions
- Total Expenses: sum of positive transaction amounts.
- Total Refunds: absolute value of negative transaction amounts.
- Net Spend: Total Expenses minus Total Refunds (equivalent to sum of signed amounts).
- Budget Status: `BUDGET EXCEEDED` when net spend is greater than the budget.
- Uncategorised: blank category retained as `Uncategorised` for manual review.

## 8. Before HCL submission
Replace the sample dataset with your own permitted dataset if required by your course, run all scripts, capture screenshots of actual output, save your own `.pbix`, and ensure the report reflects your final results. Do not claim screenshots or a dashboard file that you have not created and tested.
