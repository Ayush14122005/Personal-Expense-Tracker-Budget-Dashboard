from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "expenses_raw.csv"
OUT = ROOT / "data" / "expenses_clean.csv"
BUDGET = ROOT / "data" / "monthly_budgets.csv"

def clean_expenses():
    df = pd.read_csv(RAW)
    df["expense_date"] = pd.to_datetime(df["expense_date"], errors="coerce")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    # A blank category is explicitly retained as "Uncategorised" for review.
    df["category"] = df["category"].fillna("").astype(str).str.strip()
    df.loc[df["category"].eq(""), "category"] = "Uncategorised"
    df["subcategory"] = df["subcategory"].fillna("Other").astype(str).str.strip()
    df["merchant"] = df["merchant"].fillna("Unknown").astype(str).str.strip()
    df["month"] = df["expense_date"].dt.strftime("%Y-%m")
    df["transaction_type"] = df["amount"].apply(lambda x: "Refund" if x < 0 else "Expense")
    df["expense_amount"] = df["amount"].clip(lower=0)
    df["refund_amount"] = (-df["amount"]).clip(lower=0)
    # Remove unusable rows and duplicate transaction IDs.
    before = len(df)
    df = df.dropna(subset=["expense_id", "expense_date", "amount"])
    df = df.drop_duplicates(subset=["expense_id"])
    df.to_csv(OUT, index=False, date_format="%Y-%m-%d")
    print(f"Rows read: {before}; rows exported: {len(df)}")
    print(f"Duplicate IDs removed: {before - len(df)}")
    print(f"Uncategorised rows: {(df['category'] == 'Uncategorised').sum()}")
    print(f"Refund rows: {(df['transaction_type'] == 'Refund').sum()}")
    print(f"Clean file: {OUT}")
    return df

def create_summary(df):
    # Net spend = positive expenses less refunds.
    monthly = df.groupby("month", as_index=False).agg(
        total_expenses=("expense_amount", "sum"),
        total_refunds=("refund_amount", "sum")
    )
    monthly["net_spend"] = monthly["total_expenses"] - monthly["total_refunds"]
    category = df.groupby("category", as_index=False).agg(
        total_expenses=("expense_amount", "sum"),
        total_refunds=("refund_amount", "sum")
    )
    category["net_spend"] = category["total_expenses"] - category["total_refunds"]
    monthly.to_csv(ROOT / "data" / "monthly_summary.csv", index=False)
    category.to_csv(ROOT / "data" / "category_summary.csv", index=False)
    print("\\nMONTHLY SUMMARY\\n", monthly.to_string(index=False))
    print("\\nCATEGORY SUMMARY\\n", category.to_string(index=False))

if __name__ == "__main__":
    clean = clean_expenses()
    create_summary(clean)
