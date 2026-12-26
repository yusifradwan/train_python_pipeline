import sqlite3
import pandas as pd 
def transform_csv(df):
    conn = sqlite3.connect("staging.db")
    try:
            df = pd.read_sql("select * from  stg_students",conn)
            print(df.info())
            print(df.describe())
            print(df.shape)
            print("Duplicate Rows:", df.duplicated().sum())
            print("Duplicate Student IDs:", df["student_id"].duplicated().sum())
            print("Duplicate Student Codes:", df["student_code"].duplicated().sum())
            df=df.rename(columns={"student_id":"id","student_code":"code"})
            print(df.head())
            return df
            
            
            
    finally:
        conn.close()

if __name__ == "__main__":
    from src.transform.stage import conn

    raw = pd.read_sql("SELECT * FROM stg_students", conn)
    transform_csv(raw)
    
    
    
    
# python -m src.transform.transform_sd_csv