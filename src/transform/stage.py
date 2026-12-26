import sqlite3
import pandas as pd
from src.logger import Setup_logging

logger = Setup_logging()
conn = sqlite3.connect("staging.db")

def stage(data, table):
    chunks = [data] if isinstance(data, pd.DataFrame) else data
    mode = "replace"
    total = 0

    for chunk in chunks:
        chunk.to_sql(table, conn, if_exists=mode, index=False)
        mode = "append"
        total += len(chunk)
        logger.info("%s: staged %d rows", table, total)