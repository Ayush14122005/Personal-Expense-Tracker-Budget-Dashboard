# Personal Expense Tracker and Budget Dashboard
## Project Report — ABES B.Tech Data Analyst

### 1. Abstract
The Personal Expense Tracker and Budget Dashboard is a data analytics project that organises personal spending records, analyses expenses by category and month, and compares actual expenditure with planned budgets. Python and pandas are used for data cleaning and analysis, Oracle SQL is used for structured storage and budget queries, PL/SQL provides a budget-check procedure, and Power BI is used to present interactive insights.

### 2. Problem statement
People often record daily expenses in separate places and find it difficult to understand where their money is spent. This project provides a single analytical view of expenses, refunds, monthly trends and budget status.

### 3. Objectives
- Clean and standardise transaction data.
- Categorise expenses and retain uncategorised rows for review.
- Separate expenses and refunds.
- Calculate monthly and category-wise net spending.
- Compare actual spending against monthly category budgets.
- Present results using interactive charts and slicers.

### 4. Scope
The supplied dataset is a small illustrative sample created for demonstrating the workflow. It is not real bank data. The design can be extended to larger datasets and user-entered transactions.

### 5. Methodology
1. Collect transaction and budget CSV files.
2. Validate dates and numeric amounts.
3. Replace blank categories with `Uncategorised`.
4. Remove rows with missing essential fields and duplicate transaction IDs.
5. Export cleaned data and create monthly/category summaries.
6. Load cleaned transactions and budgets into Oracle tables.
7. Use SQL views and queries for monthly/category analysis.
8. Run the PL/SQL procedure to print budget status.
9. Build a Power BI report with KPI cards, category chart, trend chart and budget comparison.

### 6. Key performance indicators
- Total Expenses: total of positive transaction values.
- Total Refunds: absolute total of negative transaction values.
- Net Spend: expenses minus refunds.
- Transaction Count: number of valid transaction records.
- Budget Variance: actual net spend minus planned budget.
- Budget Status: exceeded when actual net spend is greater than budget.

### 7. Data quality handling
Blank categories are labelled `Uncategorised`; negative amounts are treated as refunds; invalid dates and missing amounts are excluded; duplicate expense IDs are removed. The sample intentionally includes a refund and an uncategorised row to demonstrate these cases.

### 8. Expected outputs
- Clean transaction CSV.
- Monthly and category summary CSV files.
- Oracle tables, views and SQL outputs.
- PL/SQL budget status messages.
- Power BI overview and budget-monitoring pages.

### 9. Limitations
The sample dataset is illustrative and relatively small. The PL/SQL procedure reports budget status but does not send external notifications. Power BI visuals and the `.pbix` file must be created and saved in Power BI Desktop.

### 10. Future scope
The project can be extended with a web/mobile entry form, recurring expense detection, user authentication, automatic bank statement import, and predictive monthly budget recommendations.

### 11. Conclusion
The project demonstrates an end-to-end data analytics workflow using Python, Oracle SQL/PLSQL and Power BI. It converts raw transaction data into structured summaries and actionable budget insights.
