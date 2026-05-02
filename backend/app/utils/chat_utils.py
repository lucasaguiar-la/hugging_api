import re

def clean_response(text: str) -> str:
    """
    Remove os blocos <think>...</think>
    vindas da resposta do agente.
    """
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
    return text.strip()
