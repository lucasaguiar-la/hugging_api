from app.modules.phrases import get_phrase
from app.api.llm_api import get_ai_response

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Zen do Python todo dia")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:3001",
        "http://localhost:3001",
        "http://192.168.15:3001"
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
        logger.error(f"Erro ao gerar a frase: {e}")
        return {
            "error": str(e)
        }

    finally:
        print("Aplicação finalizada.")
