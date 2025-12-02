"""
ETL do Projeto Escale BI - Olist Dataset
Autor: Luis Miguel da Silva Junior
Data: 2025-11-13

Este script executa:
1. Extração dos arquivos CSV da pasta data/raw
2. Transformações básicas
3. Carga das tabelas no PostgreSQL (Docker)
"""

import os
import pandas as pd
from sqlalchemy import create_engine
import logging

RAW_PATH = "data/raw"
TABLE_PREFIX = "olist_"  # Prefixo opcional para tabelas geradas


# ------------------------------------------------------------
# LOGGER CONFIG
# ------------------------------------------------------------
logging.basicConfig(
    filename='logs/etl.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("etl_logger")


# ------------------------------------------------------------
# 1. Conexão com PostgreSQL (Docker)
# ------------------------------------------------------------
def connect_db():
    try:
        engine = create_engine(
            "postgresql+psycopg2://postgres:123@localhost:5432/olist_dw"
        )
        print("✅ Conectado ao PostgreSQL (docker via localhost)")
        logger.info("Conexão estabelecida com PostgreSQL.")

        return engine

    except Exception as e:
        print("❌ ERRO ao conectar no banco:", e)
        logger.error(f"Erro ao conectar no banco: {e}")
        raise


# ------------------------------------------------------------
# 2. Extração dos CSVs
# ------------------------------------------------------------
def load_raw_csvs(path=RAW_PATH):
    print("\n📥 Lendo arquivos CSV da pasta data/raw...")
    logger.info("Iniciando leitura dos arquivos CSV.")

    csv_files = [f for f in os.listdir(path) if f.endswith(".csv")]

    if not csv_files:
        print("⚠️ Nenhum CSV encontrado em data/raw/")
        logger.warning("Nenhum arquivo CSV encontrado no diretório data/raw.")
        return {}

    dataframes = {}

    for file in csv_files:
        df_name = file.replace(".csv", "")
        full_path = os.path.join(path, file)

        print(f"\n➡️ Lendo {file} ...")
        logger.info(f"Lendo arquivo {file}")

        try:
            df = pd.read_csv(full_path)
            print(f"   ✓ Carregado: {df.shape[0]} linhas | {df.shape[1]} colunas")
            logger.info(f"Arquivo {file} carregado com sucesso ({df.shape[0]} linhas).")
        except Exception as e:
            print(f"   ❌ Erro ao ler {file}: {e}")
            logger.error(f"Erro ao ler {file}: {e}")
            continue

        dataframes[df_name] = df

    print("\n📦 Todos os CSVs foram carregados com sucesso!")
    logger.info("Leitura dos CSVs concluída.")

    return dataframes


# ------------------------------------------------------------
# 3. Transformações básicas
# ------------------------------------------------------------
def basic_transformations(df_dict):
    print("\n🔧 Executando transformações iniciais...")
    logger.info("Iniciando transformações básicas.")

    for name, df in df_dict.items():

        # Normalizar nomes das colunas
        df.columns = [c.lower().strip() for c in df.columns]

        # Converter colunas com possíveis datas
        for col in df.columns:
            if (
                "date" in col
                or "datetime" in col
                or "purchase" in col
                or "approved" in col
            ):
                try:
                    df[col] = pd.to_datetime(df[col], errors="coerce")
                except Exception:
                    pass

    print("✨ Transformações iniciais aplicadas.")
    logger.info("Transformações básicas aplicadas com sucesso.")

    return df_dict


# ------------------------------------------------------------
# 4. Carga no PostgreSQL
# ------------------------------------------------------------
def load_to_postgres(df_dict, engine):
    print("\n📤 Carregando dados no PostgreSQL...")
    logger.info("Iniciando carga das tabelas no PostgreSQL.")

    for name, df in df_dict.items():
        table_name = TABLE_PREFIX + name

        print(f"➡️ Carregando tabela {table_name} ...")
        logger.info(f"Carregando tabela {table_name}")

        try:
            df.to_sql(table_name, engine, if_exists="replace", index=False)
            print(f"   ✓ Tabela criada: {table_name} ({df.shape[0]} linhas)")
            logger.info(f"Tabela {table_name} carregada com sucesso.")
        except Exception as e:
            print(f"   ❌ Erro ao carregar tabela {table_name}: {e}")
            logger.error(f"Erro ao carregar tabela {table_name}: {e}")

    print("✅ Carga concluída com sucesso!")
    logger.info("Carga completa das tabelas no PostgreSQL.")


# ------------------------------------------------------------
# MAIN PIPELINE
# ------------------------------------------------------------
if __name__ == "__main__":
    print("\n🚀 Iniciando ETL do projeto Escale BI...\n")
    logger.info("Pipeline ETL iniciado.")

    engine = connect_db()
    raw_data = load_raw_csvs()
    transformed_data = basic_transformations(raw_data)
    load_to_postgres(transformed_data, engine)

    print("\n🎉 ETL finalizado!")
    logger.info("Pipeline ETL finalizado com sucesso.")




