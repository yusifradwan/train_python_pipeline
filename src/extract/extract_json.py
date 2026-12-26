import pandas as pd 
import json
from pathlib import Path
from src.logger import Setup_logging

logger = Setup_logging()
BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
JSON_PATH = DATA_DIR / "assignments_backup.json"
JSON_PATH_2 = DATA_DIR / "course_reviews.json"

def read_json(path=JSON_PATH , key="todos"):
    try:
        logger.info(f"Start load json data from : {path}")
        with open(path,encoding='utf-8') as f:
            data = json.load(f)
            
    except FileNotFoundError:
        logger.error(f"Error Please Help the file to Run : {path}")
        raise
    
    except pd.errors.EmptyDataError:
        logger.error(f"This file Is Empity : {path.name}")
        raise
        
    df = pd.json_normalize(data[key])    
    logger.info("Loaded %d rows from %s", len(df), path.name)
    return df


def read_complix_json(path=JSON_PATH_2, key='courses',key2='reviews'):
    try:
        logger.info(f"Start load json data from : {path}")
        with open (path,encoding='utf-8') as f:
            data = json.load(f)
            
    except FileNotFoundError:
        logger.error(f"Error Please Help the file to Run : {path}")
        raise
    
    except json.JSONDecodeError:
        logger.error(f"Invalid or empty JSON file: {path}")
        raise   
    
    df = pd.json_normalize(data[key], record_path=key2 , meta=['id','title'],meta_prefix='course_' )
    logger.info("Loaded %d rows from %s", len(df), path.name)
    return df
    



if __name__ == "__main__":
   print(read_json())
   print(read_complix_json())