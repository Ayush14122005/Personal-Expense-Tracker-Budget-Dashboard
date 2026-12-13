
import csv
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent
INPUT = ROOT / "data" / "kaggle_expenses.csv"
OUTPUT = ROOT / "sql" / "kaggle_inserts.sql"

def sql_text(value):
    value = value.strip()
    return "NULL" if not value else "'" + value.replace("'", "''") + "'"

statements = []

with open(INPUT, encoding="utf-8-sig", newline="") as file:
    reader = csv.reader(file)
    next(reader)

    for row in reader:
        date = datetime.strptime(row[0].strip(), "%m/%d/%Y %H:%M")
        date_sql = date.strftime("%m/%d/%Y %H:%M")

        amount = float(row[5])
        original_amount = float(row[8])

        statement = f"""
INSERT INTO kaggle_transactions
(transaction_date, account_name, category, subcategory,
 description, amount_inr, transaction_type, original_amount, currency)
VALUES (
TO_TIMESTAMP('{date_sql}', 'MM/DD/YYYY HH24:MI'),
{sql_text(row[1])},
{sql_text(row[2])},
{sql_text(row[3])},
{sql_text(row[4])},
{amount},
{sql_text(row[6])},
{original_amount},
{sql_text(row[9])}
);"""
        statements.append(statement.strip())

OUTPUT.parent.mkdir(exist_ok=True)
OUTPUT.write_text("\n\n".join(statements) + "\n", encoding="utf-8")

print("SQL statements generated:", len(statements))
print("Saved at:", OUTPUT)
