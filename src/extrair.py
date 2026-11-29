from pathlib import Path
import requests

URL = "https://dadosabertos.camara.leg.br/api/v2/proposicoes"
PASTA = Path("data/bronze")
PASTA.mkdir(parents=True, exist_ok=True)


for pagina in range(1,6):
    parametros = {"pagina": pagina, "itens": 100, "ordem": "DESC", "ordenarPor": "id"}

    resposta = requests.get(URL, params=parametros, timeout=30)
    resposta.raise_for_status()

    arquivo = PASTA / f"pagina_{pagina}.json"
    arquivo.write_bytes(resposta.content)

    print(arquivo, len(resposta.json()["dados"]))


