from modules.token import get_token
from database.db_connection import get_connection

def main():
    """
    Função principal
    """
    print("Iniciando a aplicação...")

    cursor = None
    conn = None

    try:
        conn = get_connection("config/database.yaml")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM phrases;")
        print(cursor.fetchall())
    
    except Exception as e:
        print(f"Algo deu errado no fluxo principal: {e}")    

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

        print("Aplicação finalizada.")

if __name__ == "__main__":
    main()
