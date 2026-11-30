import os
import sys
import psycopg
from dotenv import load_dotenv
from pgvector.psycopg import register_vector
from sentence_transformers import SentenceTransformer

load_dotenv()
modelo = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

def buscar(pergunta, quantidade=5):
    # mesmo modelo usado nos documentos
    vetor = modelo.encode(pergunta, normalize_embeddings=True)

    with psycopg.connect(
        host="127.0.0.1", port=5433, dbname="camara", user="postgres",
        password=os.environ["POSTGRES_PASSWORD"],
    ) as conexao:
        register_vector(conexao)
        return conexao.execute("""
            SELECT id, sigla_tipo, numero, ementa_referencia,
                   embedding <=> %s AS distancia
            FROM proposicoes
            WHERE embedding IS NOT NULL
            ORDER BY distancia
            LIMIT %s
        """, (vetor, quantidade)).fetchall()

if __name__ == "__main__":
    for id_, sigla, numero, texto, distancia in buscar(sys.argv[1]):
        print(f"{distancia:.3f} | {sigla} {numero} | id {id_}")
        print(f"   {texto[:200]}\n")



        