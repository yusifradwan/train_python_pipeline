import sqlite3
import pandas as pd 

def transform_dup():
    conn = sqlite3.connect("staging.db")
    try:
        df = pd.read_sql("SELECT * FROM stg_todos", conn)

        print(df.info())
        print(df.isna().sum())

        print("Duplicate Rows:", df.duplicated().sum())
        print("Duplicate IDs:", df["id"].duplicated().sum())

        print("Completed Values:", df["completed"].unique())
        print(df.head())
    finally:
        conn.close()
        
if __name__ == "__main__":
    transform_dup()

