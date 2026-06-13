-- StudyTrack - Schema do Banco de Dados
-- Execute este arquivo no MySQL Workbench ou via terminal para criar o banco

CREATE DATABASE IF NOT EXISTS studytrack;
USE studytrack;

-- Tabela de matérias
CREATE TABLE materias (
    id          INT(11)         NOT NULL AUTO_INCREMENT,
    nome        VARCHAR(100)    NOT NULL,
    descricao   TEXT,
    cor         VARCHAR(7)      DEFAULT '#4A90D9',
    criado_em   DATETIME        DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id)
);

-- Tabela de metas
CREATE TABLE metas (
    id              INT(11)         NOT NULL AUTO_INCREMENT,
    titulo          VARCHAR(150)    NOT NULL DEFAULT 'Minha Meta',
    descricao       VARCHAR(200),
    horas_objetivo  DECIMAL(5,1)    DEFAULT 0.0,
    horas_cumpridas DECIMAL(5,1)    DEFAULT 0.0,
    materia_id      INT(11),
    data_inicio     DATE,
    data_fim        DATE,
    concluida       TINYINT(1)      DEFAULT 0,
    criado_em       DATETIME        DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    FOREIGN KEY (materia_id) REFERENCES materias(id)
);

-- Tabela de progresso
CREATE TABLE progresso (
    id              INT(11)         NOT NULL AUTO_INCREMENT,
    data_estudo     DATE,
    horas_estudadas DECIMAL(5,2),
    materia_id      INT(11),
    anotacoes       TEXT,
    humor           ENUM('otimo','bom','regular','ruim') DEFAULT 'bom',
    criado_em       DATETIME        DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    FOREIGN KEY (materia_id) REFERENCES materias(id)
);

-- Tabela de tarefas
CREATE TABLE tarefas (
    id              INT(11)         NOT NULL AUTO_INCREMENT,
    titulo          VARCHAR(150)    NOT NULL,
    descricao       TEXT,
    status          ENUM('Pendente','Em andamento','Concluida') DEFAULT 'Pendente',
    materia_id      INT(11),
    prioridade      ENUM('baixa','media','alta') DEFAULT 'media',
    data_entrega    DATE,
    data_conclusao  DATETIME,
    criado_em       DATETIME        DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    FOREIGN KEY (materia_id) REFERENCES materias(id)
);
