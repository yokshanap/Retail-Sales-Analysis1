
# ==========================================
# RETAIL SALES & BUSINESS INTELLIGENCE ANALYSIS
# ==========================================

# 1. IMPORT LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# 2. LOAD DATASET

df = pd.read_csv("data/superstore.csv", encoding="latin1")

print("\n========== RETAIL SALES ANALYSIS ==========")


# 3. DISPLAY FIRST 5 ROWS

print("\n1. FIRST 5 ROWS")
print(df.head())


# 4. DATASET DIMENSIONS

print("\n2. DATASET SHAPE")
print("Rows and Columns:", df.shape)


# 5. COLUMN NAMES

print("\n3. COLUMN NAMES")
print(df.columns.tolist())


# 6. DATASET INFORMATION

print("\n4. DATASET INFORMATION")
df.info()


# 7. STATISTICAL SUMMARY

print("\n5. STATISTICAL SUMMARY")
print(df.describe())


# 8. MISSING VALUES

print("\n6. MISSING VALUES")
print(df.isnull().sum())


# 9. DUPLICATE RECORDS

print("\n7. DUPLICATE RECORDS")
print("Total duplicates:", df.duplicated().sum())


# 10. BASIC BUSINESS SUMMARY

print("\n8. BUSINESS SUMMARY")

print("Total Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())
print("Total Orders:", df["Order ID"].nunique())
print("Total Customers:", df["Customer ID"].nunique())


# ==========================================
# 11. DATA CLEANING
# ==========================================

print("\n9. DATA CLEANING")

# Convert date columns into datetime format

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

print("\nDate Data Types:")
print(df[["Order Date", "Ship Date"]].dtypes)

# Check missing values again

print("\nMissing Values After Date Conversion:")
print(df.isnull().sum())


# ==========================================
# 12. ADDITIONAL BUSINESS METRICS
# ==========================================

print("\n10. ADDITIONAL BUSINESS METRICS")

# Average sales per record
print("Average Sales:", df["Sales"].mean())

# Average profit per record
print("Average Profit:", df["Profit"].mean())

# Total quantity sold
print("Total Quantity Sold:", df["Quantity"].sum())

# Number of loss-making records
loss_records = df[df["Profit"] < 0]

print("Loss-Making Records:", len(loss_records))

# Profit margin
profit_margin = (df["Profit"].sum() / df["Sales"].sum()) * 100

print("Overall Profit Margin:", round(profit_margin, 2), "%")


# ==========================================
# 13. FINAL DATASET PREVIEW
# ==========================================

print("\n11. FINAL DATASET")
print(df.head())

print("\nFinal Shape:", df.shape)

print("\n========== ANALYSIS COMPLETED ==========")

# ==========================================
# 12. CATEGORY-WISE ANALYSIS
# ==========================================

category_analysis = df.groupby("Category")[["Sales", "Profit"]].sum()

print("\nCATEGORY-WISE SALES AND PROFIT")
print(category_analysis)

# CATEGORY-WISE PROFIT MARGIN

category_analysis["Profit Margin"] = (
    category_analysis["Profit"] / category_analysis["Sales"]
) * 100

print("\nCATEGORY-WISE PROFIT MARGIN")
print(category_analysis.round(2))
# CATEGORY-WISE PROFIT MARGIN

category_analysis["Profit Margin"] = (
    category_analysis["Profit"] / category_analysis["Sales"]
) * 100

print("\nCATEGORY-WISE PROFIT MARGIN")
print(category_analysis.round(2))
# ==========================================
# 13. REGION-WISE SALES AND PROFIT
# ==========================================

region_analysis = df.groupby("Region")[["Sales", "Profit"]].sum()

print("\nREGION-WISE SALES AND PROFIT")
print(region_analysis.round(2))


# ==========================================
# 14. SEGMENT-WISE SALES AND PROFIT
# ==========================================

segment_analysis = df.groupby("Segment")[["Sales", "Profit"]].sum()

print("\nSEGMENT-WISE SALES AND PROFIT")
print(segment_analysis.round(2))


# ==========================================
# 15. SUB-CATEGORY-WISE PROFIT
# ==========================================

subcategory_analysis = (
    df.groupby("Sub-Category")[["Sales", "Profit"]]
    .sum()
    .sort_values(by="Profit", ascending=False)
)

print("\nSUB-CATEGORY-WISE SALES AND PROFIT")
print(subcategory_analysis.round(2))
# ==========================================
# 16. MONTHLY SALES ANALYSIS
# ==========================================

df["Year-Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Year-Month")["Sales"].sum()

print("\nMONTHLY SALES")
print(monthly_sales)


# ==========================================
# 17. YEAR-WISE SALES AND PROFIT
# ==========================================

df["Year"] = df["Order Date"].dt.year

yearly_analysis = df.groupby("Year")[["Sales", "Profit"]].sum()

print("\nYEAR-WISE SALES AND PROFIT")
print(yearly_analysis.round(2))


# ==========================================
# 18. TOP 10 PRODUCTS BY SALES
# ==========================================

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP 10 PRODUCTS BY SALES")
print(top_products.round(2))


# ==========================================
# 19. TOP 10 CUSTOMERS BY SALES
# ==========================================

top_customers = (
    df.groupby("Customer Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP 10 CUSTOMERS BY SALES")
print(top_customers.round(2))
# ==========================================
# 20. DISCOUNT IMPACT ON PROFIT
# ==========================================

discount_analysis = df.groupby("Discount")[["Sales", "Profit"]].mean()

print("\nDISCOUNT IMPACT ON PROFIT")
print(discount_analysis.round(2))


# ==========================================
# 21. LOSS-MAKING PRODUCTS
# ==========================================

loss_products = (
    df.groupby("Product Name")["Profit"]
    .sum()
    .sort_values()
    .head(10)
)

print("\nTOP 10 LOSS-MAKING PRODUCTS")
print(loss_products.round(2))


# ==========================================
# 22. SHIPPING MODE ANALYSIS
# ==========================================

shipping_analysis = df.groupby("Ship Mode")[["Sales", "Profit"]].sum()

print("\nSHIPPING MODE ANALYSIS")
print(shipping_analysis.round(2))


# ==========================================
# 23. SHIPPING DAYS
# ==========================================

df["Shipping Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

print("\nAVERAGE SHIPPING DAYS")
print(df.groupby("Ship Mode")["Shipping Days"].mean().round(2))

# ==========================================
# 24. VISUALIZATION - CATEGORY-WISE SALES
# ==========================================

plt.figure(figsize=(8, 5))

sns.barplot(
    x=category_analysis.index,
    y=category_analysis["Sales"]
)

plt.title("Category-Wise Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualizations/category_sales.png")
plt.show()


# ==========================================
# 25. VISUALIZATION - CATEGORY-WISE PROFIT
# ==========================================

plt.figure(figsize=(8, 5))

sns.barplot(
    x=category_analysis.index,
    y=category_analysis["Profit"]
)

plt.title("Category-Wise Profit")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.tight_layout()
plt.savefig("visualizations/category_profit.png")
plt.show()


# ==========================================
# 26. VISUALIZATION - REGION-WISE SALES
# ==========================================

plt.figure(figsize=(8, 5))

sns.barplot(
    x=region_analysis.index,
    y=region_analysis["Sales"]
)

plt.title("Region-Wise Sales")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualizations/region_sales.png")
plt.show()


# ==========================================
# 27. VISUALIZATION - MONTHLY SALES TREND
# ==========================================

plt.figure(figsize=(12, 5))

monthly_sales.index = monthly_sales.index.astype(str)

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("visualizations/monthly_sales.png")
plt.show()
# ==========================================
# 28. VISUALIZATION - SEGMENT-WISE SALES
# ==========================================

plt.figure(figsize=(8, 5))

plt.pie(
    segment_analysis["Sales"],
    labels=segment_analysis.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Sales Distribution by Customer Segment")
plt.tight_layout()
plt.savefig("visualizations/segment_sales.png")
plt.show()


# ==========================================
# 29. VISUALIZATION - TOP 10 PRODUCTS
# ==========================================

plt.figure(figsize=(10, 6))

top_products.sort_values().plot(kind="barh")

plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("visualizations/top_products.png")
plt.show()


# ==========================================
# 30. VISUALIZATION - SUB-CATEGORY PROFIT
# ==========================================

plt.figure(figsize=(12, 6))

subcategory_analysis["Profit"].sort_values().plot(kind="barh")

plt.title("Profit by Sub-Category")
plt.xlabel("Profit")
plt.ylabel("Sub-Category")
plt.tight_layout()
plt.savefig("visualizations/subcategory_profit.png")
plt.show()


# ==========================================
# 31. VISUALIZATION - DISCOUNT VS PROFIT
# ==========================================

plt.figure(figsize=(8, 5))

sns.barplot(
    x=discount_analysis.index,
    y=discount_analysis["Profit"]
)

plt.title("Average Profit by Discount")
plt.xlabel("Discount")
plt.ylabel("Average Profit")
plt.tight_layout()
plt.savefig("visualizations/discount_profit.png")
plt.show()
# ==========================================
# 32. CORRELATION ANALYSIS
# ==========================================

numeric_df = df[["Sales", "Quantity", "Discount", "Profit"]]

correlation = numeric_df.corr()

print("\nCORRELATION MATRIX")
print(correlation.round(2))

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Between Numerical Features")
plt.tight_layout()
plt.savefig("visualizations/correlation_heatmap.png")
plt.show()


# ==========================================
# 33. SALES VS PROFIT
# ==========================================

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="Sales",
    y="Profit",
    hue="Category",
    alpha=0.6
)

plt.title("Sales vs Profit by Category")
plt.tight_layout()
plt.savefig("visualizations/sales_vs_profit.png")
plt.show()


# ==========================================
# 34. SAVE CLEANED DATASET
# ==========================================

df.to_csv("data/cleaned_superstore.csv", index=False)

print("\nCleaned dataset saved successfully!")
# ==========================================
# 35. STATE-WISE SALES ANALYSIS
# ==========================================

state_analysis = (
    df.groupby("State")[["Sales", "Profit"]]
    .sum()
    .sort_values("Sales", ascending=False)
)

print("\nTOP 10 STATES BY SALES")
print(state_analysis.head(10).round(2))


# ==========================================
# 36. CITY-WISE SALES ANALYSIS
# ==========================================

city_analysis = (
    df.groupby("City")[["Sales", "Profit"]]
    .sum()
    .sort_values("Sales", ascending=False)
)

print("\nTOP 10 CITIES BY SALES")
print(city_analysis.head(10).round(2))


# ==========================================
# 37. MONTHLY PROFIT TREND
# ==========================================

monthly_profit = df.groupby("Year-Month")["Profit"].sum()

plt.figure(figsize=(12, 5))

plt.plot(monthly_profit.index.astype(str), monthly_profit.values, marker="o")

plt.title("Monthly Profit Trend")
plt.xlabel("Month")
plt.ylabel("Total Profit")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("visualizations/monthly_profit.png")
plt.show()


# ==========================================
# 38. EXPORT ANALYSIS RESULTS
# ==========================================

category_analysis.to_csv("data/category_analysis.csv")
region_analysis.to_csv("data/region_analysis.csv")
segment_analysis.to_csv("data/segment_analysis.csv")
subcategory_analysis.to_csv("data/subcategory_analysis.csv")
state_analysis.to_csv("data/state_analysis.csv")
city_analysis.to_csv("data/city_analysis.csv")

print("\nALL ANALYSIS FILES EXPORTED SUCCESSFULLY!")
# ==========================================
# 39. CUSTOMER PURCHASE ANALYSIS
# ==========================================

customer_analysis = df.groupby("Customer ID").agg(
    Total_Orders=("Order ID", "nunique"),
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
)

print("\nTOP 10 CUSTOMERS BY PROFIT")
print(
    customer_analysis.sort_values(
        "Total_Profit", ascending=False
    ).head(10).round(2)
)


# ==========================================
# 40. REPEAT CUSTOMER ANALYSIS
# ==========================================

repeat_customers = customer_analysis[
    customer_analysis["Total_Orders"] > 1
]

print("\nCUSTOMER SUMMARY")
print("Total Customers:", len(customer_analysis))
print("Repeat Customers:", len(repeat_customers))

repeat_percentage = (
    len(repeat_customers) / len(customer_analysis)
) * 100

print("Repeat Customer Percentage:", round(repeat_percentage, 2), "%")


# ==========================================
# 41. CUSTOMER SEGMENT PROFIT MARGIN
# ==========================================

segment_analysis["Profit Margin"] = (
    segment_analysis["Profit"] / segment_analysis["Sales"]
) * 100

print("\nSEGMENT PROFIT MARGIN")
print(segment_analysis.round(2))


# ==========================================
# 42. CUSTOMER SALES DISTRIBUTION
# ==========================================

plt.figure(figsize=(8, 5))

sns.histplot(
    customer_analysis["Total_Sales"],
    bins=30,
    kde=True
)

plt.title("Customer Sales Distribution")
plt.xlabel("Total Customer Sales")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig("visualizations/customer_sales_distribution.png")
plt.show()
# ==========================================
# 43. CATEGORY-WISE DISCOUNT ANALYSIS
# ==========================================

category_discount = df.groupby("Category").agg(
    Average_Discount=("Discount", "mean"),
    Average_Profit=("Profit", "mean"),
    Total_Profit=("Profit", "sum")
)

print("\nCATEGORY-WISE DISCOUNT ANALYSIS")
print(category_discount.round(2))


# ==========================================
# 44. HIGH DISCOUNT LOSS ANALYSIS
# ==========================================

high_discount = df[df["Discount"] >= 0.3]

print("\nHIGH DISCOUNT ANALYSIS")
print("Records:", len(high_discount))
print("Total Sales:", round(high_discount["Sales"].sum(), 2))
print("Total Profit:", round(high_discount["Profit"].sum(), 2))
print("Average Profit:", round(high_discount["Profit"].mean(), 2))


# ==========================================
# 45. LOSS-MAKING CATEGORY ANALYSIS
# ==========================================

loss_category = (
    df[df["Profit"] < 0]
    .groupby("Category")
    .agg(
        Loss_Records=("Profit", "count"),
        Total_Loss=("Profit", "sum")
    )
)

print("\nLOSS-MAKING RECORDS BY CATEGORY")
print(loss_category.round(2))


# ==========================================
# 46. VISUALIZE DISCOUNT VS PROFIT
# ==========================================

plt.figure(figsize=(9, 5))

sns.scatterplot(
    data=df,
    x="Discount",
    y="Profit",
    hue="Category",
    alpha=0.5
)

plt.title("Discount vs Profit by Category")
plt.tight_layout()
plt.savefig("visualizations/discount_vs_profit.png")
plt.show()


# ==========================================
# 47. SAVE DISCOUNT ANALYSIS
# ==========================================

category_discount.to_csv("data/category_discount.csv")
loss_category.to_csv("data/loss_category.csv")

print("\nDISCOUNT ANALYSIS COMPLETED!")
# ==========================================
# 48. EXECUTIVE BUSINESS SUMMARY
# ==========================================

print("\n========== EXECUTIVE SUMMARY ==========")

print("Total Revenue:", round(df["Sales"].sum(), 2))
print("Total Profit:", round(df["Profit"].sum(), 2))
print("Profit Margin:", round(
    (df["Profit"].sum() / df["Sales"].sum()) * 100, 2
), "%")

print("Total Orders:", df["Order ID"].nunique())
print("Total Customers:", df["Customer ID"].nunique())

print("\nHighest Revenue Category:")
print(category_analysis["Sales"].idxmax())

print("\nHighest Profit Category:")
print(category_analysis["Profit"].idxmax())

print("\nMost Profitable Region:")
print(region_analysis["Profit"].idxmax())

print("\nLeast Profitable Sub-Category:")
print(subcategory_analysis["Profit"].idxmin())


# ==========================================
# 49. FINAL PROJECT OUTPUT
# ==========================================

print("\n========== PROJECT COMPLETED ==========")

print("Dataset Records:", len(df))
print("Dataset Columns:", len(df.columns))
print("Visualizations saved in: visualizations/")
print("Analysis files saved in: data/")