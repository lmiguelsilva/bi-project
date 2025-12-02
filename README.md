# bi-project
BI Project — Olist E-commerce Data
# BI Project - Olist Dataset

## Descrição do Projeto
Este projeto tem como objetivo construir um Data Warehouse e análises para o dataset de e-commerce da Olist.  
Inclui todo o pipeline de **ETL**, desde o download dos dados até a criação de tabelas dimensionais e fact tables, pronto para consumo em ferramentas de BI como Power BI.

---

## Estrutura do Projeto

bi-project/
│
├── src/ # Código fonte
│ ├── etl_olist.py # Pipeline ETL principal
│ ├── olistdowload.py # Download dos CSVs via KaggleHub
│ ├── transformation.py # Funções de limpeza e transformação
│ ├── load.py # Funções para carregar no PostgreSQL
│ └── utils.py # Funções utilitárias (logger, engine)
│
├── data/
│ └── raw/ # CSVs brutos baixados
│
├── sql/
│ └── queries_examples.sql # Queries de exemplo para análises
│
├── README.md # Este arquivo
└── requirements.txt # Dependências Python


---

## Tecnologias Utilizadas
- **Python 3.11+**
  - pandas
  - sqlalchemy
  - kagglehub
- **PostgreSQL** (via Docker)
- **Docker** (para criar ambiente isolado do banco de dados)
- **Power BI** (para análise e dashboards)

---

## Configuração do Ambiente

1. **Clonar o repositório**
```bash
git clone https://github.com/lmiguelsilva/bi-project.git
cd bi-project

## Criar e ativar ambiente virtual

python -m venv venv
venv\Scripts\activate    # Windows
source venv/bin/activate # Linux / Mac

## Instalar dependências
pip install -r requirements.txt

## Rodar Docker com PostgreSQL
docker run --name olist_db -e POSTGRES_PASSWORD=123 -p 5432:5432 -d postgres:latest

## Rodar ETL
python src/olistdowload.py  # Baixar os dados
python src/etl_olist.py     # Processar e carregar no PostgreSQL

## Executar queries de exemplo
docker exec -it olist_db psql -U postgres -d olist_dw -f /scripts/queries_examples.sql

## Estrutura do Data Warehouse

# Dimensões:

dim_customer

dim_product

dim_seller

dim_date

# Tabela fato:

fact_orders

# Queries de exemplo

Ticket médio por semana

SLA médio por estado

Top 10 produtos com piores avaliações

# Próximos Passos

Conectar Power BI ao PostgreSQL para criar dashboards.

Criar métricas adicionais como churn, tempo médio de entrega, volume de vendas por categoria.

Automatizar ETL com agendamentos (Airflow).
