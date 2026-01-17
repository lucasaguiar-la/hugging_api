from modules.token import get_token

def main():
    """
    Função principal
    """
    print("Iniciando a aplicação...")

    try:
        token = get_token()
        print(f"Token: {token}")
    
    except Exception as e:
        print(f"Algo deu errado no fluxo principal: {e}")    

if __name__ == "__main__":
    main()
