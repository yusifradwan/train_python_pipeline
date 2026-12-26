import pandas as pd

from src.load.load_data import load, get_watermark
from src.validation.validation import validate
from src.transform.transform_sd_csv import transform_csv
from src.transform.stage import stage, conn
from src.extract.extract_csv import read_csv
from src.extract.extract_json import read_json, read_complix_json
from src.extract.extract_api import get_all_data
from src.extract.extract_sql import read_sql


def run(name, staging, transform, src_key="id", key="id"):
    last_id = get_watermark(name, key)
    raw = pd.read_sql(
        f"SELECT * FROM {staging} WHERE {src_key} > ?",
        conn,                          # staging.db
        params=(int(last_id),),
    )
    if raw.empty:
        print(name, "- no new data")
        return

    df = transform(raw)
    validate(df, name)
    load(df, name, key)                # warehouse.db


def main():
    # 1. extract + staging
    stage(read_csv(), "stg_students")
    stage(read_sql("SELECT * FROM Production.Product"), "stg_products")
    stage(read_json(), "stg_todos_json")
    stage(read_complix_json(), "stg_reviews")
    stage(get_all_data(), "stg_todos_api")

    # 2. transform + validation + load
    run("students", "stg_students", transform_csv, src_key="student_id")


if __name__ == "__main__":
    main()