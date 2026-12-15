
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

datasets = {
    "STORES": pd.read_csv(DATA_DIR / "stores.csv"),
    "SALES": pd.read_csv(DATA_DIR / "weekly_sales.csv"),
    "PROMOTIONS": pd.read_csv(DATA_DIR / "promotions.csv"),
    "STOCK_CHECKS": pd.read_csv(DATA_DIR / "stock_checks.csv")
}

for name, df in datasets.items():

    print(f"\n========== {name} ==========")

    # 1. Missing values
    print("\nMissing values:")
    print(df.isnull().sum())

    # 2. Duplicate rows
    print("\nDuplicate rows:")
    print(df.duplicated().sum())

    # 3. Unique values in text columns
    print("\nUnique values:")
    for col in df.select_dtypes(include="str").columns:
        print(f"{col}: {df[col].nunique()} unique values")

    print("\nStatus value counts:")
    print(datasets["STOCK_CHECKS"]["status"].value_counts(dropna=False))
