import os
from dotenv import load_dotenv

load_dotenv()

def get_config():
    return {
        "DB_OUTPUT": os.getenv("DATA_OUTPUT_DIR", "output"),
        "MIN_EMPLOYEES": int(os.getenv("MIN_EMPLOYEES", 5000)),
        "MAX_EMPLOYEES": int(os.getenv("MAX_EMPLOYEES", 10000)),
        "START_DATE": os.getenv("START_DATE", "2025-07-01"),
        "END_DATE": os.getenv("END_DATE", "2026-01-06"),
    }
