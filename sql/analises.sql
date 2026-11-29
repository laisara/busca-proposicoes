-- 1. Proposicoes por tipo
SELECT sigla_tipo, COUNT(*) AS total
FROM proposicoes
GROUP BY sigla_tipo
ORDER BY total DESC;

-- 2. Participacao de cada tipo no total
SELECT sigla_tipo, COUNT(*) AS total,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS percentual
FROM proposicoes
GROUP BY sigla_tipo
ORDER BY total DESC
LIMIT 5;

-- 3. Proposicao mais recente de cada tipo
WITH numeradas AS (
    SELECT sigla_tipo, id, data_apresentacao,
           ROW_NUMBER() OVER (
               PARTITION BY sigla_tipo
               ORDER BY data_apresentacao DESC, id DESC
           ) AS posicao
    FROM proposicoes
)
SELECT sigla_tipo, id, data_apresentacao
FROM numeradas
WHERE posicao = 1
ORDER BY data_apresentacao DESC
LIMIT 5;


-- 4. Modelagem: tabela de tipos e JOIN
CREATE TABLE IF NOT EXISTS tipos_proposicao (
    cod_tipo   INTEGER PRIMARY KEY,
    sigla_tipo TEXT NOT NULL
);

INSERT INTO tipos_proposicao
SELECT DISTINCT cod_tipo, sigla_tipo FROM proposicoes
ON CONFLICT (cod_tipo) DO NOTHING;

SELECT t.sigla_tipo,
       COUNT(p.id) AS total,
       COUNT(p.ementa) AS com_ementa
FROM tipos_proposicao t
LEFT JOIN proposicoes p ON p.cod_tipo = t.cod_tipo
GROUP BY t.sigla_tipo
ORDER BY COUNT(p.id) - COUNT(p.ementa) DESC
LIMIT 5;



