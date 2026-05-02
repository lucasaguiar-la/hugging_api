from dotenv import load_dotenv

import os

load_dotenv()

def get_token():
    return str(os.getenv("HF_TOKEN"))
