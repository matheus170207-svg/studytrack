from database import conectar, fechar
from materias import listar_materias

def adicionar_meta():
    """Adiciona uma nova meta de estudo."""
    print("\n--- ADICIONAR META ---")

    materias = listar_materias()
    if not materias:
        print("Cadastre uma matéria primeiro!")
        return

    materia_id = input("\nDigite o ID da matéria: ")
    titulo = input("Título da meta: ")
    descricao = input("Descrição (opcional): ")
    horas_objetivo = input("Quantas horas deseja estudar? ")
    data_inicio = input("Data de início (AAAA-MM-DD): ")
    data_fim = input("Data de conclusão (AAAA-MM-DD): ")

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """INSERT INTO metas (titulo, descricao, materia_id, horas_objetivo, data_inicio, data_fim)
             VALUES (%s, %s, %s, %s, %s, %s)"""
    cursor.execute(sql, (titulo, descricao, materia_id, horas_objetivo, data_inicio, data_fim))
    conexao.commit()

    print(f"\n✅ Meta '{titulo}' adicionada com sucesso!")
    fechar(conexao, cursor)

def listar_metas():
    """Lista todas as metas cadastradas."""
    print("\n--- MINHAS METAS ---")

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """SELECT me.id, me.titulo, me.horas_objetivo, me.horas_cumpridas, 
                    me.data_fim, me.concluida, ma.nome
             FROM metas me
             LEFT JOIN materias ma ON me.materia_id = ma.id"""
    cursor.execute(sql)
    metas = cursor.fetchall()

    if not metas:
        print("Nenhuma meta cadastrada ainda.")
    else:
        for m in metas:
            status = "✅ Concluída" if m[5] else " Em andamento"
            print(f"[{m[0]}] {m[1]} | {m[3]}/{m[2]}h | Prazo: {m[4]} | {status} | Matéria: {m[6]}")

    fechar(conexao, cursor)