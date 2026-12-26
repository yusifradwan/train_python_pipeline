
import pandas as pd
from sqlalchemy import create_engine
from src.logger import Setup_logging
from sqlalchemy.exc import OperationalError, ProgrammingError, SQLAlchemyError
logger = Setup_logging()

SERVER = r"JOO\KJ1"
DATABASE = "AdventureWorks2022"

engine = create_engine(
    f"mssql+pyodbc://@{SERVER}/{DATABASE}"
    "?driver=ODBC+Driver+18+for+SQL+Server"
    "&trusted_connection=yes"
    "&TrustServerCertificate=yes"
)


def read_sql(query, chunksize=10_000):
    total = 0

    try:
        for chunk in pd.read_sql(query, engine, chunksize=chunksize):
            total += len(chunk)
            logger.info("Loaded %d rows | total = %d", len(chunk), total)
            yield chunk

    except OperationalError:
        logger.exception("Connection problem: check SERVER and SQL Server service")
        raise

    except ProgrammingError:
        logger.exception("Query problem: check syntax, table and column names")
        raise

    except SQLAlchemyError:
        logger.exception("Database error after %d rows", total)
        raise


if __name__ == "__main__":
    for chunk in read_sql("SELECT * FROM Production.Product", chunksize=100):
        print(chunk.head())
