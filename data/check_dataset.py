
import csv
from pathlib import Path
from collections import Counter

file_path = Path(__file__).parent / "kaggle_expenses.csv"

with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.reader(file)
    headers = next(reader)
    rows = list(reader)

print("HEADERS:", headers)
print("TOTAL RECORDS:", len(rows))

print("\nINCOME / EXPENSE:")
print(Counter(row[6] for row in rows if len(row) > 6))

print("\nCURRENCIES:")
print(Counter(row[9] for row in rows if len(row) > 9))

print("\nCATEGORIES:")
print(Counter(row[2] for row in rows if len(row) > 2))

print("\nSAMPLE INCOME RECORDS:")
for row in rows:
    if len(row) > 6 and row[6].strip().lower() == "income":
        print(row)
        break

print("\nNON-INR RECORDS:")
for row in rows:
    if len(row) > 9 and row[9].strip().upper() != "INR":
        print(row)
        break
