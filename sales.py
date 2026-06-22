import pandas as pd

df = pd.read_csv("data_1000.csv")

print(df.head())
print(df["Revenue"].sum())
print(df.groupby("City")["Revenue"].sum().sort_values(ascending=False))
print(df.groupby("Restaurant")["Revenue"].sum().sort_values(ascending=False))
print(df.groupby("Item")["Orders"].sum().sort_values(ascending=False))
print(df.groupby("Restaurant")["Rating"].mean().sort_values(ascending=False))
print(df[df["Revenue"] > 1000])