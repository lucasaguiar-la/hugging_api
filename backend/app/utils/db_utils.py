from app.utils.logger import logger
from app.database.queries import (USED_PHRASES)

import os
import yaml
from dotenv import load_dotenv
from string import Template

def load_db_config(yaml_path):
    """
    Carrega o arquivo YAML e substitui placeholders
    com variáveis de ambiente (.env).
    """
    logger.info("Carregando o arquivo YAML...")

    load_dotenv()

    try:
        with open(yaml_path, "r") as file:
            raw_yaml = file.read()

        # Substitui ${VAR} pelos valores do .env
        template = Template(raw_yaml)
        resolved_yaml = template.substitute(os.environ)

        logger.info("Arquivo YAML carregado com sucesso.")
        return yaml.safe_load(resolved_yaml)["database"]

    except Exception as e:
        logger.error(f"Erro ao carregar o arquivo YAML: {e}")
        raise e

def change_use(phrase, conn, cursor):
    """
    Alterna a coluna de 'uso' da frase para True (caso sorteada)
    """
    try:
        query = USED_PHRASES(phrase)
        cursor.execute(query)
        conn.commit()

    except Exception as e:
        logger.error(f"Erro ao alterar coluna da frase: {e}")
