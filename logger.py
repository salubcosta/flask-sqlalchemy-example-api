import logging
import sys

"""
Documentação de logging com tutorial básico

Link:
    1 - https://docs.python.org/3/library/logging.html
    2 - https://docs.python.org/3/howto/logging.html
"""

def setup_logger():
    log_format = "[%(asctime)s] %(levelname)-4s %(funcName)s() L%(lineno)-4d %(message)s"

    logging.basicConfig(
        level=logging.INFO,    
        format=log_format,
        handlers=[
            logging.StreamHandler(sys.stdout), # Exibe no terminal
            logging.FileHandler("api_debug.log") # Salva em um arquivo local
        ]
    )

    return logging.getLogger("flask-api")

logger = setup_logger()