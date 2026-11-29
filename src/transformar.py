import json
from pathlib import Path
import pandas as pd

# 1. Ler a bronze
itens = []
for arquivo in Path("data/bronze").glob("*.json"):
    itens.extend(json.loads(arquivo.read_text(encoding="utf-8"))["dados"])
df = pd.DataFrame(itens)

# 2. Remover IDs repetidos
df = df.drop_duplicates(subset="id")

# 3. Converter a data
df["dataApresentacao"] = pd.to_datetime(df["dataApresentacao"])

# 4. Criar ano_referencia
df["ano_referencia"] = df["ano"].mask(df["ano"] == 0, df["dataApresentacao"].dt.year)

# 5. Ementa vazia vira nulo
df["ementa"] = df["ementa"].str.strip()
df["ementa"] = df["ementa"].mask(df["ementa"] == "")

# 5b. Criar ementa_referencia e origem_texto
despachos = {}
for arquivo in Path("data/bronze/detalhes").glob("*.json"):
    ...
for arquivo in Path("data/bronze/detalhes").glob("*.json"):
    dados = json.loads(arquivo.read_text(encoding="utf-8"))["dados"]
    despacho = dados["statusProposicao"]["despacho"]
    if despacho:
        despachos[dados["id"]] = despacho.replace(', que "[EMENTA!]"', "")

df["ementa_referencia"] = df["ementa"].fillna(df["id"].map(despachos))

tem_ementa = df["ementa"].notna()
usou_detalhe = df["ementa"].isna() & df["ementa_referencia"].notna()

df["origem_texto"] = None
df.loc[tem_ementa, "origem_texto"] = "ementa"
df.loc[usou_detalhe, "origem_texto"] = "detalhe_api"

# 6. Gravar a silver
pasta = Path("data/silver")
pasta.mkdir(parents=True, exist_ok=True)
df.to_parquet(pasta / "proposicoes.parquet", index=False)

# 7. Conferir
silver = pd.read_parquet(pasta / "proposicoes.parquet")
silver.info()
print("Ementas nulas:", silver["ementa"].isna().sum())
print(silver["ano_referencia"].value_counts())


print(silver["origem_texto"].value_counts(dropna=False))
print("Sem texto:", silver["ementa_referencia"].isna().sum())



