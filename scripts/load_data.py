import pandas as pd

file_path = "data/raw/online_retail_II.xlsx"

df = pd.read_excel(file_path, sheet_name="Year 2009-2010")

print(df.head())
print("Shape:", df.shape)
print(df.info())