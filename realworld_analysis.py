import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("finance_data.csv")

# Calculate Profit
df["Profit"] = df["Revenue"] - df["Expenses"]

# Display dataset
print("=== Finance Dataset ===")
print(df)

# Statistical Summary
print("\n=== Statistical Summary ===")
print(df.describe())

# Total Revenue, Expenses and Profit
print("\nTotal Revenue:", df["Revenue"].sum())
print("Total Expenses:", df["Expenses"].sum())
print("Total Profit:", df["Profit"].sum())

# Line Chart
plt.figure(figsize=(8,5))
plt.plot(df["Month"], df["Revenue"], marker="o", label="Revenue")
plt.plot(df["Month"], df["Expenses"], marker="o", label="Expenses")
plt.plot(df["Month"], df["Profit"], marker="o", label="Profit")

plt.title("Finance Analysis")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()

plt.savefig("finance_chart.png")
plt.show()