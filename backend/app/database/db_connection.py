from app.utils.db_utils import load_db_config

import psycopg2

def get_connection(yaml_path):
    """
    Cria e retorna uma conexão PostgreSQL
    baseada em configurações YAML + .env
    """
    print("Conectando ao banco de dados...")

    config = load_db_config(yaml_path)

    try:
        connection = psycopg2.connect(
            host=config["host"],
            port=config["port"],
            database=config["name"],
            user=config["user"],
            password=config["password"]
        )

        print("Conexão PostgreSQL estabelecida com sucesso.")
        return connection

    except Exception as e:
        print(f"Erro ao conectar ao banco de dados: {e}")
        raise e
