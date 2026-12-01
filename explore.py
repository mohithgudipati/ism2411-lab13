#REFLECTION

#1. A boolean filter checks every row in the dataframe and will return only the rows that meet a specifc condition. Pandas will keep the rows that do fulfill this condition.
#2. df["revenue"] returns the revenue column as a Series. df[["revenue"]] returns the revenue column as a DataFrame. This matters because dependimg on your method you need to differentiate between the two. 
#3. It is just way less tedious, with pandas i can save every step in my script and run it gain as many times as I want and know I will always get the same result. Also it is way faster and less likley to screw up.






import os

import pandas as pd

# Build paths from this file's location so the script runs from any folder.
BASE = os.path.dirname(os.path.abspath(__file__))
CSV_IN = os.path.join(BASE, "data", "retail_sales.csv")
CSV_OUT = os.path.join(BASE, "data", "explored.csv")


# Exercise 1: Load it

print("=== Exercise 1: Load it ===")
df = pd.read_csv(CSV_IN)
print(df.head())
print("Shape:", df.shape)                  # expected (5000, 6)
print("Columns:", df.columns.tolist())
print(df.dtypes)


# Exercise 2: Filter by region

print("\n=== Exercise 2: Filter by region ===")
south = df[df["region"] == "South"]
print("South rows:", len(south))
print(south.head())                        # every region cell should say South



# Exercise 3: Top 5 by revenue

print("\n=== Exercise 3: Top 5 by revenue ===")
top5 = df.sort_values("revenue", ascending=False).head(5)
print(top5)
# Note: the index values are not 0-4 because I did not reset the index, so
# each row keeps its original row number from the full DataFrame.


# Exercise 4: Two-condition filter

print("\n=== Exercise 4: South AND revenue > 1000 ===")
# & (not "and") with parentheses around each condition.
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print("Big South rows:", len(big_south))   # fewer than South alone or >1000 alone
print(big_south.head())

# Exercise 5: A new column
print("\n=== Exercise 5: per_unit column ===")
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())                           # per_unit appears as the last column
print("Mean per-unit price:", df["per_unit"].mean())


# Exercise 6: Unique values
print("\n=== Exercise 6: Unique values ===")
print(df["region"].unique())
# dropna=False so the rows with a missing region show up as NaN in the counts.
print(df["region"].value_counts(dropna=False))


# Exercise 7: Select columns
print("\n=== Exercise 7: Select columns ===")
subset = df[["region", "product", "revenue"]]
print("Subset shape:", subset.shape)       # (5000, 3)
print(subset.head())

# Exercise 8: Save
print("\n=== Exercise 8: Save ===")
df.to_csv(CSV_OUT, index=False)
print("Saved:", CSV_OUT)
print("File exists:", os.path.exists(CSV_OUT))
with open(CSV_OUT) as f:
    print("Header row:", f.readline().strip())