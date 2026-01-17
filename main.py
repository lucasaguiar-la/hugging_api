from modules.phrases import get_phrase
from api.hugging_api import get_ai_response

def main():
    """
    Função principal
    """
    print("Iniciando a aplicação...")

    try:
        # Busca uma frase no banco de dados
        phrase = get_phrase()

        # Analisa a frase com a IA
        awnser = get_ai_response(phrase)

        print("\nFrase gerada: ", phrase)
        print("Resposta da IA:\n", awnser)

    except Exception as e:
        print(f"Algo deu errado no fluxo principal: {e}")    

    finally:
        print("Aplicação finalizada.")

if __name__ == "__main__":
    main()
