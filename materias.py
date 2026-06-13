from database import conectar, fechar

def adicionar_materia():
    """Adiciona uma nova matéria ao banco."""
    print("\n--- ADICIONAR MATÉRIA ---")
    nome = input("Nome da matéria: ")
    descricao = input("Descrição (opcional): ")

    conexao = conectar()
    cursor = conexao.cursor()

    sql = "INSERT INTO materias (nome, descricao) VALUES (%s, %s)"
    cursor.execute(sql, (nome, descricao))
    conexao.commit()

    print(f"\n✅ Matéria '{nome}' adicionada com sucesso!")
    fechar(conexao, cursor)

def listar_materias():
    """Lista todas as matérias cadastradas."""
    print("\n--- MINHAS MATÉRIAS ---")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT id, nome, descricao FROM materias")
    materias = cursor.fetchall()

    if not materias:
        print("Nenhuma matéria cadastrada ainda.")
    else:
        for m in materias:
            print(f"[{m[0]}] {m[1]} - {m[2] or 'Sem descrição'}")

    fechar(conexao, cursor)
    return materias