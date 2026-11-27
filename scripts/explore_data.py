# exploring the type of data in data/raw 

import pandas as pd

# load the excel dataset
file_path = "data/raw/online_retail_II.xlsx"

# check available sheets
excel_file = pd.ExcelFile(file_path)

print("Available Sheets:")
print(excel_file.sheet_names)

# load both sheets
df1 = pd.read_excel(file_path, sheet_name=0)
df2 = pd.read_excel(file_path, sheet_name=1)

print("\nSheet 1 Information")
print("Shape:", df1.shape)
print(df1.head())

print("\nSheet 2 Information")
print("Shape:", df2.shape)
print(df2.head())
