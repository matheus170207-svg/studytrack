import mysql.connector

def conectar():
    """Cria e retorna a conexão com o banco de dados."""
    conexao = mysql.connector.connect(
        host="localhost",
        port=3308,
        user="studyuser",
        password="12345678",
        database="studytrack",
        use_pure=True
    )
    return conexao

def fechar(conexao, cursor):
    """Fecha o cursor e a conexão com segurança."""
    cursor.close()
    conexao.close()