# Test Cases and Acceptance Checklist
## Personal Expense Tracker and Budget Dashboard

### 1. Test Cases

| Test ID | Test Description | Expected Result | Status |
|---|---|---|---|
| TC01 | Read Kaggle CSV dataset | Dataset loads successfully | Pass |
| TC02 | Count transaction records | 277 records found | Pass |
| TC03 | Validate transaction records | 277 valid records and 0 skipped | Pass |
| TC04 | Separate income records | 46 income records identified | Pass |
| TC05 | Separate expense records | 231 expense records identified | Pass |
| TC06 | Calculate total income | ₹54,754.00 | Pass |
| TC07 | Calculate total expenses | ₹59,024.00 | Pass |
| TC08 | Calculate net savings | -₹4,270.00 | Pass |
| TC09 | Generate monthly summary | Monthly income, expenses and savings generated | Pass |
| TC10 | Generate category summary | Category-wise expense summary generated | Pass |
| TC11 | Generate SQL INSERT statements | 277 SQL statements generated | Pass |
| TC12 | Insert records into Oracle | 277 records inserted | Pass |
| TC13 | Verify Oracle record count | Query returns 277 records | Pass |
| TC14 | Power BI KPI cards | All three financial KPIs display correctly | Pass |
| TC15 | Category slicer | Dashboard visuals respond to category selection | Pass |
| TC16 | Date slicer | Dashboard visuals respond to date selection | Pass |
| TC17 | Type slicer | Dashboard visuals respond to income/expense selection | Pass |
| TC18 | Currency slicer | Dashboard visuals respond to currency selection | Pass |

### 2. Financial Validation

| Metric | Verified Result |
|---|---:|
| Total Records | 277 |
| Total Income | ₹54,754.00 |
| Total Expenses | ₹59,024.00 |
| Net Savings | -₹4,270.00 |
| Skipped Records | 0 |

### 3. Manual Verification

The following checks were performed:

1. Executed the Python analysis script and verified the financial totals.
2. Generated monthly, category-wise and account-wise summary CSV files.
3. Generated SQL INSERT statements from the Kaggle dataset.
4. Inserted transaction records into the Oracle `KAGGLE_TRANSACTIONS` table.
5. Verified the Oracle record count using a SQL COUNT query.
6. Created three KPI cards in Power BI.
7. Created category-wise, monthly and account-wise charts.
8. Tested all four dashboard slicers.
9. Saved the completed Power BI dashboard.

### 4. Acceptance Criteria

The project is considered functionally complete when:

- The Python script processes all 277 records successfully.
- Financial calculations match the verified results.
- Oracle contains all 277 transaction records.
- Power BI displays the three KPI cards and three charts.
- All four slicers work correctly.
- Project documentation and screenshots are updated.

### 5. Conclusion

The main Python, Oracle SQL and Power BI functionality has been tested successfully. The project meets the defined data analysis and dashboard requirements.
