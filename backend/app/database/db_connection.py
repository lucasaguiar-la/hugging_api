from app.utils.db_utils import load_db_config
from app.utils.logger import logger

import psycopg2

def get_connection(yaml_path):
    """
    Cria e retorna uma conexão PostgreSQL
    baseada em configurações YAML + .env
    """
    logger.info("Conectando ao banco de dados...")

    config = load_db_config(yaml_path)

    try:
        connection = psycopg2.connect(
            host=config["host"],
            port=config["port"],
            database=config["name"],
            user=config["user"],
            password=config["password"]
        )

        logger.info("Conexão PostgreSQL estabelecida com sucesso.")
        return connection

    except Exception as e:
        logger.error(f"Erro ao conectar ao banco de dados: {e}")
        raise e
