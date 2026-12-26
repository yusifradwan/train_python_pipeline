import pandas as pd
from src.logger import Setup_logging

logger = Setup_logging()

rules = {
    "students": {
        "key": "id",
        "code": "code"
    },
    "todos": {
        "key": "id",
        "completed": "completed"
    },
}


def validate(df, name):

    if name not in rules:
        raise ValueError(f"No rules found for {name}")

    key = rules[name]

    # Check required columns
    for col in key.values():
        if col not in df.columns:
            raise ValueError(f"{name}: missing column {col}")

    # Check duplicate IDs
    if df[key["key"]].duplicated().any():
        logger.error("%s: duplicated IDs", name)
        raise ValueError(f"{name}: duplicated IDs")

    # Check code data type
    if "code" in key:
        col = key["code"]

        if not pd.api.types.is_string_dtype(df[col]):
            logger.error("%s: %s must be String", name, col)
            raise TypeError(f"{name}: {col} must be String")

    # Check completed values
    if "completed" in key:
        col = key["completed"]
        valid = df[col].isin([0, 1])

        if not valid.all():
            logger.error("%s: invalid completed values", name)
            raise ValueError(f"{name}: invalid completed values")

    logger.info("%s passed validation", name)
    return df