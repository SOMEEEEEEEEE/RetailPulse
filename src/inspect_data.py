
import pandas as pd
from pathlib import Path

# Define the raw data directory
DATA_DIR = Path("data/raw")

# Load CSV files
stores = pd.read_csv(DATA_DIR / "stores.csv")
sales = pd.read_csv(DATA_DIR / "weekly_sales.csv")
promotions = pd.read_csv(DATA_DIR / "promotions.csv")
stock_checks = pd.read_csv(DATA_DIR / "stock_checks.csv")

# Display basic information
datasets = {
    "STORES": stores,
    "SALES": sales,
    "PROMOTIONS": promotions,
    "STOCK_CHECKS": stock_checks
}

for name, df in datasets.items():
    print(f"\n--- {name} ---")
    print(df.info())
    print(df.head())
