CREATE TABLE IF NOT EXISTS proposicoes (
    id                BIGINT PRIMARY KEY,
    uri               TEXT NOT NULL,
    sigla_tipo        TEXT NOT NULL,
    cod_tipo          INTEGER NOT NULL,
    numero            INTEGER NOT NULL,
    ano               INTEGER NOT NULL,
    ementa            TEXT,
    data_apresentacao TIMESTAMP NOT NULL,
    ano_referencia    INTEGER NOT NULL,
    ementa_referencia TEXT,
    origem_texto      TEXT
);


CREATE EXTENSION IF NOT EXISTS vector;

ALTER TABLE proposicoes
    ADD COLUMN IF NOT EXISTS embedding vector(384);


