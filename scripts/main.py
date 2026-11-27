
from clean_data import clean_data
from load_to_mysql import load_to_mysql

def main():

    print(" E-COMMERCE ETL PIPELINE STARTED")

    print("\nSTEP 1: DATA CLEANING")
    clean_data()

    print("\nSTEP 2: MYSQL DATA LOADING")
    load_to_mysql()

    print(" ETL PIPELINE COMPLETED SUCCESSFULLY")

if __name__ == "__main__":
    main()
