# Busca semântica em proposições da Câmara dos Deputados

Projeto de portfólio em engenharia de dados: coleta proposições da API de Dados Abertos da Câmara, organiza em camadas, carrega no PostgreSQL e permite **buscar por significado** (embeddings + pgvector), com respostas geradas por um modelo local (RAG) que cita o id das proposições.

## Fluxo

```text
API da Câmara → bronze (JSON) → silver (Parquet, pandas)
→ PostgreSQL (upsert) → embeddings no pgvector
→ pergunta vira vetor → 7 trechos mais próximos
→ Ollama (llama3.2) responde citando os ids
```

## Tecnologias

Python, pandas, Parquet, PostgreSQL, pgvector, sentence-transformers (`paraphrase-multilingual-MiniLM-L12-v2`, 384 dimensões), Ollama (llama3.2), Docker Compose, Git.

## Como rodar

1. Crie o `.env` a partir do `.env.example` e defina `POSTGRES_PASSWORD`.
2. Suba o banco: `docker compose up -d`
3. Crie o ambiente e instale (Python 3.12): `python -m pip install -r requirements.txt`
4. Instale o [Ollama](https://ollama.com) e rode `ollama pull llama3.2`
5. Execute em ordem:

```text
python src/extrair.py
python src/extrair_detalhes.py
python src/transformar.py
python src/carregar.py
python src/vetorizar.py
python src/buscar.py "proteção às mulheres"
python src/responder.py
```

As consultas SQL estão em `sql/analises.sql`.

## Decisões de tratamento

- **`ano_referencia`**: 291 de 500 registros vêm com `ano = 0`; a coluna usa o ano da data de apresentação nesses casos, mantendo o `ano` original. É uma regra própria deste projeto.
- **`ementa_referencia`**: 9 registros (tipo DOC) vêm sem ementa; usa-se o despacho do detalhe da API, sem o marcador `[EMENTA!]`. A coluna `origem_texto` indica a origem (`ementa` ou `detalhe_api`).
- **Idempotência**: a carga usa upsert pelo `id`; reexecutar não duplica (500 linhas após duas cargas).
- **Embeddings**: só são gerados para linhas sem vetor; se a ementa muda, o vetor antigo é apagado e refeito.

## Exemplos

- **Acerto:** "agressão dentro de casa" retornou proposições sobre violência doméstica sem usar essas palavras.
- **Falha:** "proteção às mulheres" trouxe, na 5ª posição, uma proposição sobre agentes de saúde (a busca sempre devolve os mais próximos, mesmo sem relevância).
- **França:** "Qual a capital da França?" retornou apenas resultados fracos, com distância a partir de 0,69 (contra 0,27 a 0,40 nas buscas relevantes).
- **Escolha de k:** com 3 perguntas testadas, k = 7 trouxe trechos relevantes que k = 5 perdia; de 8 a 10 apareceram itens incertos. Amostra pequena.

## Limitações

- Amostra de 500 proposições (as mais recentes), não a base completa.
- O modelo llama3.2 (3B) às vezes omite trechos ou se contradiz; as respostas devem ser conferidas pelos ids.
- Nos 9 registros sem ementa, o texto usado é limitado (tipo, número e autor).
- Não há avaliação formal da busca nem limite de distância para recusar perguntas sem resposta.
- Camada gold não implementada.

## Próximos passos

Carga incremental, validação de dados, avaliação da busca, orquestração e nuvem.

## Fonte dos dados e uso de IA

Dados públicos: [API de Dados Abertos da Câmara](https://dadosabertos.camara.leg.br/api/v2/proposicoes). Este projeto foi construído com ajuda de IA (Claude) em formato de aprendizado, com revisão e testes da autora.
