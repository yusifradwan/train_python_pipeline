import pandas as pd 
from pathlib import Path 
from src.logger import Setup_logging
logger = Setup_logging()

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_DIR = BASE_DIR / "data"
CSV_PATH = DATA_DIR / "students.csv"

def read_csv(path=CSV_PATH,sep=',',chunksize=20):
    total=0
    cont = 0
    try:
        
        df = pd.read_csv(path,sep=sep,chunksize=chunksize,dtype={"student_code": "string"})
        logger.info(f"Start Extraction Data From CSV Files : {path.name} ")
        logger.info(f"SEP : {sep}")
        
        for chunk in df :
            logger.info("Load Data By Chunk")
            total+=len(chunk)
            cont+=1
            logger.info(f"We Loaded {len(chunk) } {total} Row {cont} number of chunk")  
            yield chunk      
        logger.info(f"Finsh Data In {path.name}")

            
    except FileNotFoundError:
        logger.error(f"Error Please Help the file to Run : {path}")
    
    except pd.errors.EmptyDataError:
        logger.error(f"This file Is Empity : {path.name}")
if __name__ == "__main__":
    for chunk in read_csv():     # لازم for
        print(chunk.head())
    