import pandas as pd 
import sqlite3
from pathlib import Path
from src.logger import Setup_logging

logger = Setup_logging()

WOR_PATH = Path(__file__).resolve().parents[1] / "warehouse_20.db"
def get_watermark(table,col='id'):
    conn = sqlite3.connect(WOR_PATH)
    try:
        value = conn.execute(f"SELECT MAX {col} FROM {table}").fetchone()[0]
        return value or 0
    
    except sqlite3.OperationalError as e:
        if "no such table" in str(e):    # أول تشغيل
            return 0
    finally:
        conn.close()
        

def load(df,table,key='id'):
    conn = sqlite3.connect(WOR_PATH)
    try:
        df.to_sql(table, conn, if_exists="append", index=False)
        conn.execute(
            f"CREATE UNIQUE INDEX IF NOT EXISTS ux_{table} ON {table}({key})"
        )
        conn.commit()
        logger.info("%s: loaded %d new rows", table, len(df))
    finally:
        conn.close()
    