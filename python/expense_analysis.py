
import csv
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# Project folders
ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = ROOT / "data" / "kaggle_expenses.csv"
OUTPUT_DIR = ROOT / "python" / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

income_total = 0.0
expense_total = 0.0
valid_records = 0
skipped_records = 0

monthly = defaultdict(lambda: {"Income": 0.0, "Expense": 0.0})
categories = defaultdict(float)
accounts = defaultdict(float)

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.reader(file)
    headers = next(reader)

    for row in reader:
        if len(row) < 11:
            skipped_records += 1
            continue

        try:
            date_text = row[0].strip()
            try:
                transaction_date = datetime.strptime(
                    date_text, "%m/%d/%Y %H:%M"
                )
            except ValueError:
                transaction_date = datetime.strptime(
                    date_text, "%m/%d/%Y"
                )

            amount_inr = float(row[5])
            transaction_type = row[6].strip().title()
            category = row[2].strip() or "Uncategorised"
            account = row[1].strip() or "Unknown"

            if transaction_type not in ("Income", "Expense"):
                skipped_records += 1
                continue

            valid_records += 1
            month = transaction_date.strftime("%Y-%m")
            monthly[month][transaction_type] += amount_inr

            if transaction_type == "Income":
                income_total += amount_inr
            else:
                expense_total += amount_inr
                categories[category] += amount_inr
                accounts[account] += amount_inr

        except (ValueError, IndexError):
            skipped_records += 1

net_savings = income_total - expense_total

print("===== PERSONAL EXPENSE TRACKER =====")
print("Valid records:", valid_records)
print("Skipped records:", skipped_records)
print(f"Total Income: Rs. {income_total:.2f}")
print(f"Total Expenses: Rs. {expense_total:.2f}")
print(f"Net Savings: Rs. {net_savings:.2f}")

print("\n===== MONTHLY SUMMARY =====")
for month in sorted(monthly):
    income = monthly[month]["Income"]
    expense = monthly[month]["Expense"]
    print(
        f"{month}: Income Rs. {income:.2f}, "
        f"Expenses Rs. {expense:.2f}, "
        f"Savings Rs. {income - expense:.2f}"
    )

def save_csv(filename, headers, rows):
    with open(OUTPUT_DIR / filename, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(rows)

save_csv(
    "monthly_summary.csv",
    ["Month", "Income", "Expenses", "Net Savings"],
    [
        [month, values["Income"], values["Expense"],
         values["Income"] - values["Expense"]]
        for month, values in sorted(monthly.items())
    ]
)

save_csv(
    "category_expenses.csv",
    ["Category", "Total Expenses"],
    sorted(categories.items(), key=lambda item: item[1], reverse=True)
)

save_csv(
    "account_summary.csv",
    ["Account", "Total Expenses"],
    sorted(accounts.items(), key=lambda item: item[1], reverse=True)
)

print("\nReports saved in:", OUTPUT_DIR)
print("Created: monthly_summary.csv")
print("Created: category_expenses.csv")
print("Created: account_summary.csv")
