import pandas as pd

df = pd.read_csv("data.csv")

# Filtering
filtered = df[(df["column1"] > 50) & (df["column2"] < 100)]

# New column
df["new_col"] = df["column1"] * 2

# Sorting
df_sorted = df.sort_values(by="column1")

# Grouping
grouped = df.groupby("category")["column1"].mean()

print(grouped)