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
