import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load data
df = pd.read_csv("data_1000.csv")

# Step 2: Plot
df.groupby("City")["Revenue"].sum().plot(kind="bar")

df.groupby("Restaurant")["Revenue"].sum().sort_values().plot(kind="barh")
plt.title("Restaurant Revenue")
plt.show()

# Step 3: Show graph
plt.title("Revenue by City")
plt.xlabel("City")
plt.ylabel("Revenue")
plt.show()