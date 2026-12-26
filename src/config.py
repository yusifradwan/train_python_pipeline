import json
import os 
from pathlib import Path
from dotenv import load_dotenv
BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / '.env')

def get_token():
    token = os.getenv('API_TOKEN')
    if not token:
        raise ValueError("GITHUB_TOKEN not found in .env file")
    return token
