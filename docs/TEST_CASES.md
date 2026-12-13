# Test Cases and Acceptance Checklist

| Test | Input / condition | Expected result |
|---|---|---|
| Blank category | One transaction has empty category | Category becomes `Uncategorised` |
| Refund | Amount is negative | Refund amount is positive; net spend is reduced |
| Invalid date | Date cannot be parsed | Row excluded from cleaned data |
| Missing amount | Amount is blank/non-numeric | Row excluded from cleaned data |
| Duplicate ID | Same expense_id occurs twice | Only first row retained |
| Month boundary | Date is last day of month | Transaction belongs to that calendar month |
| Budget check | Actual net spend > budget | PL/SQL prints `BUDGET EXCEEDED` |
| Within budget | Actual net spend <= budget | PL/SQL prints `WITHIN BUDGET` |
| Reconciliation | Compare CSV monthly sum with Oracle view | Totals should match exactly for imported sample |

## Manual verification
After running the Python script:
1. Compare `monthly_summary.csv` against a pivot table of `expenses_clean.csv`.
2. Compare Oracle `vw_monthly_spend` with `monthly_summary.csv`.
3. Check at least one refund and the uncategorised transaction.
4. Record actual results and screenshots in your final submission.
