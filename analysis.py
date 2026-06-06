import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
pd.options.display.float_format = lambda x: f"${x:,.2f}"

# -----------------------------
# 1. LOAD THE DATA
# -----------------------------
df = pd.read_csv("data/superstore.csv", encoding="latin1")

print("Dataset loaded successfully.")
print(df.head())
print(df.info())


# -----------------------------
# 2. CLEAN & PREPARE THE DATA
# -----------------------------

# Convert Order Date to datetime
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Extract month name and month number
df["Month"] = df["Order Date"].dt.month_name()
df["Month_Num"] = df["Order Date"].dt.month

# Calculate revenue (Sales is already revenue in this dataset)
df["Revenue"] = df["Sales"]


# -----------------------------
# 3. QUESTION 1:
# Which product category generates the most revenue?
# -----------------------------
category_revenue = (
    df.groupby("Category")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n=== Revenue by Category ===")
print(category_revenue)


# -----------------------------
# 4. QUESTION 2:
# Which month has the highest number of sales?
# -----------------------------
monthly_sales = (
    df.groupby("Month_Num")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n=== Total Sales by Month ===")
print(monthly_sales)


# -----------------------------
# 5. OPTIONAL QUESTION 3:
# Which region has the highest average profit?
# -----------------------------
region_profit = (
    df.groupby("Region")["Profit"]
    .mean()
    .sort_values(ascending=False)
)

print("\n=== Average Profit by Region ===")
print(region_profit)


# -----------------------------
# 6. GRAPH: Revenue by Category
# -----------------------------
plt.figure(figsize=(8, 5))
category_revenue.plot(kind="bar", color=["#4C72B0", "#55A868", "#C44E52"])
plt.title("Total Revenue by Product Category")
plt.xlabel("Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=0)

# Format y-axis with $ and commas
fmt = '${x:,.0f}'
tick = mtick.StrMethodFormatter(fmt)
plt.gca().yaxis.set_major_formatter(tick)

plt.tight_layout()
plt.show()
