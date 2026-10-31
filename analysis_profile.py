import pandas as pd
from pathlib import Path
import sys

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("Superstore Sales Dataset.csv")
df = pd.read_csv(path)
print("Shape:", df.shape)
print("Columns:", list(df.columns))
print("\nMissing values:\n", df.isna().sum())
print("\nFully duplicated rows:", df.duplicated().sum())
print("Distinct orders:", df["Order ID"].nunique())
print("Distinct customers:", df["Customer ID"].nunique())
print("Distinct products:", df["Product Name"].nunique())
print("Total sales:", round(df["Sales"].sum(), 2))
for col in ["Order Date", "Ship Date"]:
    parsed = pd.to_datetime(df[col], dayfirst=True, errors="coerce")
    print(f"{col} parsed range:", parsed.min(), "to", parsed.max(),
          "| parse failures:", int(parsed.isna().sum()))
