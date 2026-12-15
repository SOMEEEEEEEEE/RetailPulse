
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load datasets
stores = pd.read_csv(DATA_DIR / "stores.csv")
sales = pd.read_csv(DATA_DIR / "weekly_sales.csv")
promotions = pd.read_csv(DATA_DIR / "promotions.csv")
stock_checks = pd.read_csv(DATA_DIR / "stock_checks.csv")

# Convert date columns
sales["week_start"] = pd.to_datetime(sales["week_start"])

promotions["start_week"] = pd.to_datetime(promotions["start_week"])
promotions["end_week"] = pd.to_datetime(promotions["end_week"])

stock_checks["checked_on"] = pd.to_datetime(stock_checks["checked_on"])

# Check resulting data types
datasets = {
    "STORES": stores,
    "SALES": sales,
    "PROMOTIONS": promotions,
    "STOCK_CHECKS": stock_checks
}

for name, df in datasets.items():
    print(f"\n--- {name} ---")
    print(df.dtypes)

# Check missing values
print("\n========== MISSING VALUES ==========")

for name, df in datasets.items():
    print(f"\n{name}")
    print(df.isnull().sum())

# Standardise inventory status

stock_checks["status"] = (
    stock_checks["status"]
    .str.strip()
    .str.lower()
    .replace({
        "in stock": "In stock",
        "out of stock": "Out of stock",
        "oos": "Out of stock"
    })
)

# Verify standardised values
print("\n========== STANDARDISED STATUS ==========")
print(stock_checks["status"].value_counts(dropna=False))


# Primary key checks

print("\n========== PRIMARY KEY CHECKS ==========")

primary_keys = {
    "STORES": (stores, ["store_id"]),
    "SALES": (sales, ["store_id", "week_start", "category"]),
    "PROMOTIONS": (promotions, ["promo_id"]),
    "STOCK_CHECKS": (stock_checks, ["check_id"])
}

for name, (df, keys) in primary_keys.items():
    duplicate_count = df.duplicated(subset=keys).sum()
    missing_count = df[keys].isnull().any(axis=1).sum()

    print(f"\n{name}: {keys}")
    print(f"Duplicate keys: {duplicate_count}")
    print(f"Missing keys: {missing_count}")


# Foreign key checks

print("\n========== FOREIGN KEY CHECKS ==========")

store_ids = set(stores["store_id"])

for name, df in {
    "SALES": sales,
    "STOCK_CHECKS": stock_checks
}.items():

    invalid_count = (~df["store_id"].isin(store_ids)).sum()

    print(f"{name}: {invalid_count} invalid store_id references")

# Save cleaned datasets

for name, df in datasets.items():
    filename = name.lower() + ".csv"
    output_path = OUTPUT_DIR / filename

    df.to_csv(output_path, index=False)

    print(f"Saved: {output_path}")