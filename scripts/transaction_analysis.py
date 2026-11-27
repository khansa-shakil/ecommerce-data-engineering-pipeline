
import pandas as pd

file_path = "data/raw/online_retail_II.xlsx"

# load both sheets
df1 = pd.read_excel(file_path, sheet_name=0)
df2 = pd.read_excel(file_path, sheet_name=1)

# combine transactions
df = pd.concat([df1, df2], ignore_index=True)

# calculate revenue
df["Revenue"] = df["Quantity"] * df["Price"]

print("\nTRANSACTION ANALYSIS")

print("\nTotal Transactions:", len(df))

print("Unique Customers:", df["Customer ID"].nunique())

print("Unique Products:", df["StockCode"].nunique())

print("Total Revenue:", round(df["Revenue"].sum(), 2))

print("\nTOP 10 COUNTRIES BY REVENUE")

print(
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP 10 PRODUCTS BY QUANTITY")

print(
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n MONTHLY SALES")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

df["Month"] = df["InvoiceDate"].dt.to_period("M")

print(df.groupby("Month")["Revenue"].sum().head(12))

print("\nAnalysis Completed!")
