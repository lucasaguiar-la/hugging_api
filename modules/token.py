import os
from dotenv import load_dotenv

load_dotenv()

def get_token():
    return str(os.getenv("HF_TOKEN"))
