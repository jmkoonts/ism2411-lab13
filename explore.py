#Reflection Questions:
#1. A boolean filter tests a if something is either true or false on every row and will only keep the rows that are true
#2. The diference between the one bracket and the two brackets is the single brackets pass a string and return a 1D series while the double pass  a list and return a 2d dataframe. This matters when you need dataframe methods and want to keep the structure of the dataframe.
#3. Pandas is better than excel because they can reproduce results faster and more predictably. They can run thousands of rows of data without manual clicking or accidental edits.

import pandas as pd

print("--- Exercise 1 ---")
df = pd.read_csv("data/retail_sales.csv")

print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Dtypes:\n", df.dtypes)

# Exercise 2
south = df[df["region"] == "South"]
print("--- Exercise 2 ---")
print("South Count:", len(south))
print(south.head())

#Exercise 3
print("--- Exercise 3 ---")
top5_revenue = df.sort_values("revenue", ascending=False).head(5)
print(top5_revenue)

#Exercise 4
print("--- Exercise 4 ---")
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print("Big South Count:", len(big_south))
print(big_south.head())

#Exercise 5
print("--- Exercise 5 ---")
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print("Mean per unit price: ", df["per_unit"].mean())

#Exercise 6
print("--- Exercise 6 ---")
print(df["region"].unique())
print(df["region"].value_counts())

#Exercise 7
print("--- Exercise 7 ---")
subset = df[["region", "product", "revenue"]]
print("Subset shape:", subset.shape)
print(subset.head())

#Exercise 8 
df.to_csv("data/explored.csv", index=False)
print("\n--- Exercise 8: Saved data, explored.csv ---")