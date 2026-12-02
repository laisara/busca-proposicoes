import os
import psycopg
from dotenv import load_dotenv
from pgvector.psycopg import register_vector
from sentence_transformers import SentenceTransformer

load_dotenv()
modelo = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

with psycopg.connect(
    host="127.0.0.1", port=5433, dbname="camara", user="postgres",
    password=os.environ["POSTGRES_PASSWORD"],
) as conexao:
    register_vector(conexao)  # ensina o psycopg a enviar vetores

    # só o que tem texto e ainda não tem vetor
    linhas = conexao.execute("""
        SELECT id, ementa_referencia FROM proposicoes
        WHERE ementa_referencia IS NOT NULL AND embedding IS NULL
    """).fetchall()
    print("Para vetorizar:", len(linhas))

    if linhas:
        textos = [texto for _, texto in linhas]
        vetores = modelo.encode(textos, normalize_embeddings=True,
                                show_progress_bar=True)

        atualizacoes = [(vetor, id_) for (id_, _), vetor in zip(linhas, vetores)]
        with conexao.cursor() as cursor:
            cursor.executemany(
                "UPDATE proposicoes SET embedding = %s WHERE id = %s",
                atualizacoes,
            )

    total = conexao.execute("SELECT COUNT(embedding) FROM proposicoes").fetchone()
    print("Com embedding:", total[0])




    