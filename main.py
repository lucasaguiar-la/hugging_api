from modules.phrases import get_phrase

def main():
    """
    Função principal
    """
    print("Iniciando a aplicação...")

    try:
        # Busca uma frase no banco de dados
        phrase = get_phrase()

    except Exception as e:
        print(f"Algo deu errado no fluxo principal: {e}")    

    finally:
        print("Aplicação finalizada.")

if __name__ == "__main__":
    main()
