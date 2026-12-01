import os

import pandas as pd

# Build paths from this file's location so the script runs from any folder.
BASE = os.path.dirname(os.path.abspath(__file__))
CSV_IN = os.path.join(BASE, "data", "retail_sales.csv")
CSV_OUT = os.path.join(BASE, "data", "explored.csv")

# ---------------------------------------------------------------------------
# Exercise 1: Load it
# ---------------------------------------------------------------------------
print("=== Exercise 1: Load it ===")
df = pd.read_csv(CSV_IN)
print(df.head())
print("Shape:", df.shape)                  # expected (5000, 6)
print("Columns:", df.columns.tolist())
print(df.dtypes)

# ---------------------------------------------------------------------------
# Exercise 2: Filter by region
# ---------------------------------------------------------------------------
print("\n=== Exercise 2: Filter by region ===")
south = df[df["region"] == "South"]
print("South rows:", len(south))
print(south.head())                        # every region cell should say South