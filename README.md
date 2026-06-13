StudyTrack — Organizador de Estudos

Sistema de gerenciamento de estudos desenvolvido em Python com banco de dados MySQL. Permite organizar matérias, tarefas, metas e acompanhar o progresso diário de forma simples e eficiente.

Funcionalidades

 Matérias — Cadastre e organize suas disciplinas
 Tarefas — Gerencie tarefas com prioridade e prazo
 Metas — Defina metas de horas de estudo por período
Progresso — Registre e acompanhe seu progresso diário


Tecnologias Utilizadas

Python 3.14
MySQL
mysql-connector-python
MySQL Workbench
VS Code

 Banco de Dados

O projeto utiliza 4 tabelas relacionadas:


materias
   id, nome, descricao, cor, criado_em

tarefas
    id, titulo, descricao, status, prioridade
   data_entrega, data_conclusao, criado_em
   materia_id (FK → materias)

metas
     id, titulo, descricao, horas_objetivo, horas_cumpridas
     data_inicio, data_fim, concluida, criado_em
     materia_id (FK → materias)

progresso
     id, data_estudo, horas_estudadas, anotacoes, humor
     materia_id (FK → materias)


Instalação

1. Clone o repositório:
bash
git clone https://github.com/seu-usuario/studytrack.git
cd studytrack

2. Instale a dependência:
bash
pip install mysql-connector-python

3. Configure o banco de dados:

Abra o MySQL Workbench e execute o arquivo script.sql para criar o banco e as tabelas.

4. Configure a conexão em database.py:
python
conexao = mysql.connector.connect(
    host="localhost",
    port=3306,
    user= "usuario",
    password="senha",
    database="studytrack",
    use_pure=True
)


5. Execute o projeto:
bash
python main.py


Aprendizados

Este projeto foi desenvolvido como parte do meu aprendizado em:
- Conexão de aplicações Python com banco de dados relacional
- Modelagem de banco de dados com chaves estrangeiras (Foreign Keys)
- Organização de código em módulos Python
- Boas práticas de desenvolvimento (separação de responsabilidades)



 Autor

 Por: Matheus Leite de Jesus

[![LinkedIn](https://img.shields.io/badge/LinkedIn-blue?style=flat&logo=linkedin)](www.linkedin.com/in/matheus-leite-74772a279)
[![GitHub](https://img.shields.io/badge/GitHub-black?style=flat&logo=github)](https://github.com/matheus170207-svg)
