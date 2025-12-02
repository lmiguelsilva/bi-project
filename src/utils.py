import logging
from sqlalchemy import create_engine

def get_engine():
    """Cria engine de conexão com PostgreSQL."""
    return create_engine("postgresql://postgres:123@localhost:5432/escale_olist")

def get_logger():
    """Configura logger para salvar execução do ETL."""
    logging.basicConfig(
        filename='logs/etl.log',
        level=logging.INFO,
        FORMAT = '%(asctime)s - %(levelname)s - %(message)s'
    )
    return logging.getLogger()

