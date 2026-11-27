
import pandas as pd
import mysql.connector

def load_to_mysql():

    file_path = "data/processed/online_retail_cleaned.csv"

    print("Reading cleaned dataset...")

    df = pd.read_csv(file_path)

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="user123",
        database="ecommerce_db"
    )

    cursor = connection.cursor()

    try:
        # Clear previous records for a full refresh
        cursor.execute("TRUNCATE TABLE transactions")
        connection.commit()

        # Handle missing values
        df = df.astype(object).where(pd.notna(df), None)

        query = """
        INSERT INTO transactions
        (Invoice, StockCode, Description, Quantity,
         InvoiceDate, Price, Customer_ID, Country, Revenue)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        batch_size = 5000

        for start in range(0, len(df), batch_size):

            batch = df.iloc[start:start + batch_size]

            records = list(
                batch[[
                    "Invoice", "StockCode", "Description",
                    "Quantity", "InvoiceDate", "Price",
                    "Customer ID", "Country", "Revenue"
                ]].itertuples(index=False, name=None)
            )

            cursor.executemany(query, records)
            connection.commit()

            print("Inserted:", min(start + batch_size, len(df)))

        cursor.execute("SELECT COUNT(*) FROM transactions")

        total = cursor.fetchone()[0]

        print("\nData loading completed!")
        print("Total records in MySQL:", total)

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    load_to_mysql()
