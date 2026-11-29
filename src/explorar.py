import json
from pathlib import Path
import pandas as pd

itens = []
for arquivo in Path("data/bronze").glob("*.json"):
    conteudo = json.loads(arquivo.read_text(encoding="utf-8"))
    itens.extend(conteudo["dados"])

df = pd.DataFrame(itens)

df.info()
print("Ementas vazias:", df["ementa"].fillna("").str.strip().eq("").sum())
print("IDs duplicados:", df["id"].duplicated().sum())
print(df["ano"].value_counts())

zero = df[df["ano"] == 0]
print(zero["siglaTipo"].value_counts().head(10))
print(zero[["siglaTipo", "numero", "dataApresentacao", "ementa"]].head(5).to_string())
print(df[df["ementa"].str.strip() == ""]["siglaTipo"].value_counts())


import requests

docs = df[df["siglaTipo"] == "DOC"]
print(docs[["id", "numero", "ano", "dataApresentacao", "uri"]].to_string())

detalhe = requests.get(docs.iloc[0]["uri"], timeout=30)
detalhe.raise_for_status()

for campo, valor in detalhe.json()["dados"].items():
    print(campo, "->", valor)


    