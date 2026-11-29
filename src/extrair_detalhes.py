from pathlib import Path
import pandas as pd
import requests

PASTA = Path("data/bronze/detalhes")
PASTA.mkdir(parents=True, exist_ok=True)

silver = pd.read_parquet("data/silver/proposicoes.parquet")
sem_ementa = silver[silver["ementa"].isna()]  # só as linhas com ementa nula
print("Sem ementa:", len(sem_ementa))


for linha in sem_ementa.itertuples():
    resposta = requests.get(linha.uri, timeout=30)
    resposta.raise_for_status()

    arquivo = PASTA / f"{linha.id}.json"
    arquivo.write_bytes(resposta.content)
    print(arquivo)


    