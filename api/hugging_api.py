from openai import OpenAI
from dotenv import load_dotenv
from modules.token import get_token
from utils.chat_utils import clean_response
from config.config import (URL)

load_dotenv()

def get_ai_response(phrase):
    """
    Faz uma chamada para a API do Hugging Face.
    """
    print("Analisando frase com a IA...")

    try:
        token = get_token()

        client = OpenAI(
            base_url=URL,
            api_key=token
        )

        agent = client.chat.completions.create(
            model="HuggingFaceTB/SmolLM3-3B:hf-inference",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Você é um assistente especializado em Python e no Zen do Python."
                        "Você SEMPRE responde em pt-BR."
                        "Você nunca inventa informações ou fontes."
                        "Você é divertida e gosta do que faz."
                        "Você é extremamente didádica."
                    )
                },
                {
                    "role": "developer",
                    "content": (
                        "Siga rigorosamente o processo abaixo:"
                        "1. Explique o significado conceitual da frase."
                        "2. Explique como essa frase se aplica na prática ao desenvolvimento em Python."
                        "3. Não faça confirmações obvias."
                    )
                },
                {
                    "role": "user",
                    "content": phrase
                }
            ]
        )

        agent_awnser = agent.choices[0].message.content
        print("Frase analisada com sucesso.")

        return clean_response(agent_awnser)

    except Exception as e:
        print(f"Erro ao analisar a frase: {e}")
        raise e
