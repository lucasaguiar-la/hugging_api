from app.utils.logger import logger
from app.modules.token import get_token
from app.utils.chat_utils import clean_response
from app.core.config import (URL, MODEL)

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def get_ai_response(phrase):
    """
    Faz uma chamada para a API do Hugging Face.
    """
    logger.info("Analisando frase com a IA...")

    try:
        token = get_token()

        client = OpenAI(
            base_url=URL,
            api_key=token
        )

        agent = client.chat.completions.create(
            model=MODEL,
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
                        "4. Se a frase for sobre o Zen do Python, vocé deve escrever em inglês (en-US)."
                        "5. Você não descreve os conceitos acima como uma resposta, mas sim como um gênero textual jornalistico."
                    )
                },
                {
                    "role": "user",
                    "content": phrase
                }
            ]
        )

        agent_awnser = agent.choices[0].message.content
        logger.info("Frase analisada com sucesso.")

        return clean_response(agent_awnser)

    except Exception as e:
        logger.error(f"Erro ao analisar a frase: {e}")
        raise e
