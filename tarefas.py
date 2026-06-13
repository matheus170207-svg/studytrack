from database import conectar, fechar
from materias import listar_materias

def adicionar_tarefa():
    """Adiciona uma nova tarefa ao banco."""
    print("\n ADICIONAR TAREFA")

    # Mostra as matérias disponíveis
    materias = listar_materias()
    if not materias:
        print("Cadastre uma matéria primeiro!")
        return

    materia_id = input("\nDigite o ID da matéria: ")
    titulo = input("Título da tarefa: ")
    descricao = input("Descrição (opcional): ")

    print("\nPrioridade:")
    print("[1] Baixa  [2] Média  [3] Alta")
    opcao = input("Escolha: ")
    prioridade = {"1": "baixa", "2": "media", "3": "alta"}.get(opcao, "media")

    data_entrega = input("Data de entrega (AAAA-MM-DD) ou Enter para pular: ")
    data_entrega = data_entrega if data_entrega else None

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """INSERT INTO tarefas (titulo, descricao, materia_id, prioridade, data_entrega)
             VALUES (%s, %s, %s, %s, %s)"""
    cursor.execute(sql, (titulo, descricao, materia_id, prioridade, data_entrega))
    conexao.commit()

    print(f"\n✅ Tarefa '{titulo}' adicionada com sucesso!")
    fechar(conexao, cursor)

def listar_tarefas():
    """Lista todas as tarefas cadastradas."""
    print("\n--- MINHAS TAREFAS ---")

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """SELECT t.id, t.titulo, t.status, t.prioridade, m.nome
             FROM tarefas t
             LEFT JOIN materias m ON t.materia_id = m.id
             ORDER BY t.prioridade DESC"""
    cursor.execute(sql)
    tarefas = cursor.fetchall()

    if not tarefas:
        print("Nenhuma tarefa cadastrada ainda.")
    else:
        for t in tarefas:
            print(f"[{t[0]}] {t[1]} | Status: {t[2]} | Prioridade: {t[3]} | Matéria: {t[4]}")

    fechar(conexao, cursor)

def concluir_tarefa():
    """Marca uma tarefa como concluída."""
    print("\n--- CONCLUIR TAREFA ---")
    listar_tarefas()

    tarefa_id = input("\nDigite o ID da tarefa concluída: ")

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """UPDATE tarefas 
             SET status = 'Concluida', data_conclusao = NOW() 
             WHERE id = %s"""
    cursor.execute(sql, (tarefa_id,))
    conexao.commit()

    print("✅ Tarefa marcada como concluída!")
    fechar(conexao, cursor)