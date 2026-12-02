import os
import pandas as pd
import psycopg
from dotenv import load_dotenv

load_dotenv()  # lê o .env

df = pd.read_parquet("data/silver/proposicoes.parquet")

# nomes iguais aos da tabela
df = df.rename(columns={
    "siglaTipo": "sigla_tipo",
    "codTipo": "cod_tipo",
    "dataApresentacao": "data_apresentacao",
})

# nulo do pandas (NaN) vira None, que o banco entende como NULL
df = df.astype(object).where(df.notna(), None)
registros = df.to_dict("records")  # uma lista, um dicionário por linha

SQL = """
INSERT INTO proposicoes (id, uri, sigla_tipo, cod_tipo, numero, ano, ementa,
    data_apresentacao, ano_referencia, ementa_referencia, origem_texto)
VALUES (%(id)s, %(uri)s, %(sigla_tipo)s, %(cod_tipo)s, %(numero)s, %(ano)s,
    %(ementa)s, %(data_apresentacao)s, %(ano_referencia)s,
    %(ementa_referencia)s, %(origem_texto)s)
ON CONFLICT (id) DO UPDATE SET
    uri = EXCLUDED.uri,
    sigla_tipo = EXCLUDED.sigla_tipo,
    cod_tipo = EXCLUDED.cod_tipo,
    numero = EXCLUDED.numero,
    ano = EXCLUDED.ano,
    ementa = EXCLUDED.ementa,
    data_apresentacao = EXCLUDED.data_apresentacao,
    ano_referencia = EXCLUDED.ano_referencia,
    embedding = CASE
        WHEN proposicoes.ementa_referencia IS DISTINCT FROM EXCLUDED.ementa_referencia
        THEN NULL ELSE proposicoes.embedding END,
    ementa_referencia = EXCLUDED.ementa_referencia,
    origem_texto = EXCLUDED.origem_texto
"""

with psycopg.connect(
    host="127.0.0.1",
    port=5433,
    dbname="camara",
    user="postgres",
    password=os.environ["POSTGRES_PASSWORD"],
) as conexao:
    with conexao.cursor() as cursor:
        cursor.executemany(SQL, registros)  # um upsert por registro
        cursor.execute("SELECT COUNT(*), COUNT(ementa) FROM proposicoes")
        print(cursor.fetchone())


        