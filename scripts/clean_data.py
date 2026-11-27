
import pandas as pd
from pathlib import Path

def clean_data():

    file_path = "data/raw/online_retail_II.xlsx"

    print("Loading raw dataset...")

    # Read both Excel sheets
    df1 = pd.read_excel(file_path, sheet_name=0)
    df2 = pd.read_excel(file_path, sheet_name=1)

    # Combine datasets
    df = pd.concat([df1, df2], ignore_index=True)

    print("Original records:", len(df))

    # Remove duplicates
    df = df.drop_duplicates()

    # Remove cancelled invoices
    df = df[
        ~df["Invoice"].astype("string").str.startswith("C", na=False)
    ]

    # Remove invalid quantities
    df = df[df["Quantity"] > 0]

    # Remove invalid prices
    df = df[df["Price"] > 0]

    # Remove missing descriptions
    df = df.dropna(subset=["Description"])

    # Convert dates
    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"], errors="coerce"
    )

    df = df.dropna(subset=["InvoiceDate"])

    # Calculate revenue
    df["Revenue"] = df["Quantity"] * df["Price"]

    # Save cleaned data
    output_folder = Path("data/processed")
    output_folder.mkdir(parents=True, exist_ok=True)

    output_file = output_folder / "online_retail_cleaned.csv"

    df.to_csv(output_file, index=False)

    print("\nCleaning completed!")
    print("Remaining records:", len(df))
    print("Cleaned file:", output_file)

    return output_file


# Run independently when this file is executed
if __name__ == "__main__":
    clean_data()
