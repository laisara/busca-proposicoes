import ollama
from buscar import buscar

PERGUNTA = "O que existe sobre violência doméstica?"

trechos = buscar(PERGUNTA, 7)

contexto = "\n".join(
    f"[id {id_}] ({sigla} {numero}) {texto}"
    for id_, sigla, numero, texto, distancia in trechos
)

prompt = f"""Você responde perguntas sobre proposições da Câmara.
Use apenas as informações dos trechos abaixo.
Para cada trecho relevante, escreva uma linha curta com o que ele propõe e o id entre colchetes.
Não invente informações nem explique o que é o id.
Só diga que não encontrou se nenhum trecho tiver relação com a pergunta.

Trechos:
{contexto}

Pergunta: {PERGUNTA}

Resposta:"""

resposta = ollama.chat(
    model="llama3.2",
    messages=[{"role": "user", "content": prompt}],
)
print(resposta["message"]["content"])



