import pandas as pd

df = pd.read_csv("data.csv")

# Basic Exploration
print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)

# Missing values
print(df.isnull().sum())

# Fill missing
df = df.fillna(method="ffill")

# Describe
print(df.describe())

# Categorical analysis
print(df.nunique())
print(df.value_counts())