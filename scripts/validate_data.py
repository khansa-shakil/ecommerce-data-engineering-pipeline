
import pandas as pd

file_path = "data/processed/online_retail_cleaned.csv"

print("Loading cleaned dataset...")

df = pd.read_csv(file_path)

print("\nDATA VALIDATION")

# 1 dataset size
print("\nTotal Records:", len(df))
print("Total Columns:", len(df.columns))

# 2 check duplicates
print("\nDuplicate Records:", df.duplicated().sum())

# 3 check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 4 check invalid quantities
print("\nInvalid Quantities:", (df["Quantity"] <= 0).sum())

# 5 check invalid prices
print("Invalid Prices:", (df["Price"] <= 0).sum())

# 6 validate revenue
expected_revenue = df["Quantity"] * df["Price"]

incorrect_revenue = (
    expected_revenue.round(2) != df["Revenue"].round(2)
).sum()

print("Incorrect Revenue Records:", incorrect_revenue)

print("\nDATA TYPES")
print(df.dtypes)

print("\nValidation Completed!")
