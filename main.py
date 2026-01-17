from fastapi import FastAPI
from modules.phrases import get_phrase
from api.hugging_api import get_ai_response

app = FastAPI(title="Zen do Python todo dia")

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
