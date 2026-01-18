from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from modules.phrases import get_phrase
from api.hugging_api import get_ai_response

app = FastAPI(title="Zen do Python todo dia")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:3001",
        "http://localhost:3001"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/phrase")
def generate_content():
    try:
        phrase = get_phrase()
        answer = get_ai_response(phrase)

        return {
            "phrase": phrase,
            "answer": answer
        }

    except Exception as e:
        return {
            "error": str(e)
        }

    finally:
        print("Aplicação finalizada.")
