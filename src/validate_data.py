
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/processed")

datasets = {
    "STORES": "stores.csv",
    "SALES": "sales.csv",
    "PROMOTIONS": "promotions.csv",
    "STOCK_CHECKS": "stock_checks.csv"
}

expected_rows = {
    "STORES": 12,
    "SALES": 775,
    "PROMOTIONS": 8,
    "STOCK_CHECKS": 406
}

print("========== PROCESSED DATA VALIDATION ==========")

for name, filename in datasets.items():

    df = pd.read_csv(DATA_DIR / filename)

    print(f"\n--- {name} ---")

    # Row count validation
    print(f"Expected rows: {expected_rows[name]}")
    print(f"Actual rows: {len(df)}")
    print(f"Row count valid: {len(df) == expected_rows[name]}")

    # Missing values
    print("\nMissing values:")
    print(df.isnull().sum())

    # Duplicate records
    print(f"\nDuplicate rows: {df.duplicated().sum()}")


# Inventory status validation
stock = pd.read_csv(DATA_DIR / "stock_checks.csv")

print("\n========== INVENTORY STATUS ==========")

print(stock["status"].value_counts(dropna=False))

print("\nExpected:")
print("In stock: 335")
print("Out of stock: 41")
print("Missing: 30")
