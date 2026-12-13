# Power BI Dashboard Build Guide

## Load data
1. Open Power BI Desktop → Get Data → Text/CSV.
2. Load `data/expenses_clean.csv` and `data/monthly_budgets.csv`.
3. In Power Query, confirm `expense_date` is Date and amount fields are Decimal Number.
4. Create a relationship only if you add a shared Month/Category dimension. For a simple first version, use the cleaned expenses table for expense visuals and budget table for budget values.

## Recommended report layout
**Page 1 — Overview**
- Card: Total Expenses = `SUM(expenses_clean[expense_amount])`
- Card: Total Refunds = `SUM(expenses_clean[refund_amount])`
- Card: Net Spend = `[Total Expenses] - [Total Refunds]`
- Donut chart: Legend = category; Values = expense_amount
- Line chart: X-axis = month; Y-axis = expense_amount
- Slicers: month, category, payment_method

**Page 2 — Budget monitoring**
- Clustered bar chart: category against actual net spend and budget amount
- Table: month, category, budget amount, actual net spend, budget status
- Slicers: budget_month and category

## Suggested DAX measures
```DAX
Total Expenses = SUM(expenses_clean[expense_amount])

Total Refunds = SUM(expenses_clean[refund_amount])

Net Spend = [Total Expenses] - [Total Refunds]

Transaction Count = COUNTROWS(expenses_clean)

Average Expense =
DIVIDE([Total Expenses],
       CALCULATE(COUNTROWS(expenses_clean),
                 expenses_clean[transaction_type] = "Expense"))
```

## Important modelling note
For an accurate budget comparison, create a combined key in both tables:
`MonthCategory = [month] & "|" & [category]` in expenses and
`MonthCategory = [budget_month] & "|" & [category]` in budgets.
Relate the budget table to a distinct MonthCategory dimension (recommended) or merge the monthly category aggregation with the budget table in Power Query. Avoid a many-to-many relationship directly between raw transactions and budgets.

## Submission evidence
Save the report as `Personal_Expense_Tracker.pbix`. Capture screenshots of Overview and Budget Monitoring pages. The `.pbix` must be created and saved in Power BI Desktop on your computer.
