
import pandas as pd

file_path = "data/raw/online_retail_II.xlsx"

print("Loading Excel sheets...")

# Load both sheets
df1 = pd.read_excel(file_path, sheet_name=0)
df2 = pd.read_excel(file_path, sheet_name=1)

# Combine both years
df = pd.concat([df1, df2], ignore_index=True)

print("\n DATASET OVERVIEW ")

print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMISSING VALUES")

print(df.isnull().sum())

print("\nDUPLICATE RECORDS")

print("Duplicate Rows:", df.duplicated().sum())

print("\nDATA TYPES")

print(df.dtypes)

print("\nNUMERICAL SUMMARY")

print(df.describe())

print("\nData Quality Assessment Completed!")
