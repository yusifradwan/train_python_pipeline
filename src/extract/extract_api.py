import requests
import pandas as pd
from src.logger import Setup_logging

logger = Setup_logging()

def get_all_data(page=100):

    url = "https://dummyjson.com/todos"
    all_data = []
    skip = 0

    while True:
        try:
            params = {
                "limit": page,
                "skip": skip
            }

            r = requests.get(url, params=params, timeout=10)
            r.raise_for_status()

            data = r.json()["todos"]

            if not data:
                logger.warning("No more data")
                break

            all_data.extend(data)
            skip += len(data)

            logger.info(
                "Loaded %d rows | total = %d",
                len(data),
                len(all_data)
            )

        except requests.exceptions.Timeout:
            logger.exception("Timeout error")
            raise

        except requests.exceptions.ConnectionError:
            logger.exception("Connection error")
            raise

        except requests.exceptions.HTTPError:
            logger.exception("HTTP error")
            raise

    df = pd.DataFrame(all_data)
    return df


if __name__ == "__main__":
    print(get_all_data())