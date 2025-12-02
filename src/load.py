from sqlalchemy import create_engine
import pandas as pd

def load_to_postgres(df: pd.DataFrame, table_name: str, engine):
    """Carrega dataframe no PostgreSQL."""
    df.to_sql(
        table_name,
        engine,
        if_exists='replace',
        index=False
    )
    print(f"✔️ Dados carregados na tabela: {table_name}")

