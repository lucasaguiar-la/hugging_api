from app.utils.logger import logger
from app.database.db_connection import get_connection
from app.utils.db_utils import change_use
from app.database.queries import (RANDOM_PHRASE)
from app.core.config import (YAML_PATH)

def get_phrase():
    """
    Função que retorna uma frase do banco de dados.
    """
    logger.info("Gerando frase...")

    try:
        conn = get_connection(YAML_PATH)
        cursor = conn.cursor()

        # Gera uma frase aleatória
        query = RANDOM_PHRASE()
        cursor.execute(query)
        phrase = cursor.fetchone()

        # Atualiza o uso da frase
        change_use(phrase, conn, cursor)

        return str(phrase[0])

    except Exception as e:
        logger.error(f"Erro ao gerar a frase: {e}")
        raise e

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
