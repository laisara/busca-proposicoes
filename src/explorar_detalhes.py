import json
from pathlib import Path

for arquivo in Path("data/bronze/detalhes").glob("*.json"):
    dados = json.loads(arquivo.read_text(encoding="utf-8"))["dados"]

    print("ID:", dados["id"])
    print("Tipo:", dados["descricaoTipo"])
    print("Despacho:", dados["statusProposicao"]["despacho"])
    print("-" * 60)


    