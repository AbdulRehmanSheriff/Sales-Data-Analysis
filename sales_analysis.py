
# Sales Data Analysis & Business Intelligence
# Dataset: Sample Superstore

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load Dataset
DATASET_PATH = "Sample - Superstore.csv"

df = pd.read_csv(DATASET_PATH, encoding="latin1")

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

# 2. Data Cleaning
df.columns = df.columns.str.strip()

df["Order Date"] = pd.to_datetime(
    df["Order Date"], errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], errors="coerce"
)

df = df.drop_duplicates()

df = df.dropna(
    subset=["Order Date", "Sales", "Profit"]
)

# 3. Exploratory Data Analysis
print("\nDATASET INFORMATION")
print(df.info())

print("\nSTATISTICAL SUMMARY")
print(df.describe())

print("\nMISSING VALUES")
print(df.isnull().sum())

# 4. Key Business KPIs
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
total_quantity = df["Quantity"].sum()

average_order_value = total_sales / total_orders
profit_margin = (total_profit / total_sales) * 100

print("\n===== SALES PERFORMANCE KPIs =====")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Total Quantity:", total_quantity)
print("Average Order Value:", round(average_order_value, 2))
print("Profit Margin:", round(profit_margin, 2), "%")

# 5. Category Analysis
category_sales = df.groupby(
    "Category"
)["Sales"].sum().sort_values(ascending=False)

category_profit = df.groupby(
    "Category"
)["Profit"].sum().sort_values(ascending=False)

print("\nCATEGORY SALES")
print(category_sales)

print("\nCATEGORY PROFIT")
print(category_profit)

# 6. Regional Analysis
region_analysis = df.groupby("Region").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Orders=("Order ID", "nunique")
).sort_values(
    by="Total_Sales", ascending=False
)

print("\nREGIONAL PERFORMANCE")
print(region_analysis)

# 7. Monthly Sales Trend
df["YearMonth"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby(
    "YearMonth"
)["Sales"].sum()

print("\nMONTHLY SALES")
print(monthly_sales)

# 8. Top 10 Products
top_products = df.groupby(
    "Product Name"
)["Sales"].sum().sort_values(
    ascending=False
).head(10)

print("\nTOP 10 PRODUCTS")
print(top_products)

# 9. Customer Segment Analysis
segment_analysis = df.groupby("Segment").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Orders=("Order ID", "nunique")
)

print("\nCUSTOMER SEGMENT ANALYSIS")
print(segment_analysis)

# 10. Create Output Folder
os.makedirs("outputs", exist_ok=True)

# 11. Category Sales Chart
plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")
plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("outputs/category_sales.png")
plt.close()

# 12. Regional Sales Chart
plt.figure(figsize=(8, 5))
region_analysis["Total_Sales"].plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("outputs/regional_sales.png")
plt.close()

# 13. Monthly Sales Trend
plt.figure(figsize=(12, 5))
monthly_sales.astype(float).plot(kind="line")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("outputs/monthly_sales.png")
plt.close()

# 14. Export Analysis Results
category_sales.to_csv("outputs/category_sales.csv")
region_analysis.to_csv("outputs/regional_performance.csv")
monthly_sales.to_csv("outputs/monthly_sales.csv")
top_products.to_csv("outputs/top_products.csv")
segment_analysis.to_csv("outputs/segment_analysis.csv")

# 15. Final Message
print("\nSales analysis completed successfully!")
print("Charts and reports saved in outputs folder.")
