from database import conectar, fechar
from materias import listar_materias

def registrar_progresso():
    """Registra o progresso de estudo do dia."""
    print("\n--- REGISTRAR PROGRESSO ---")

    materias = listar_materias()
    if not materias:
        print("Cadastre uma matéria primeiro!")
        return

    materia_id = input("\nDigite o ID da matéria estudada: ")
    horas = input("Quantas horas você estudou hoje? ")
    anotacoes = input("Anotações do dia (opcional): ")

    print("\nComo foi seu humor hoje?")
    print("[1] Ótimo  [2] Bom  [3] Neutro  [4] Ruim")
    opcao = input("Escolha: ")
    humor = {"1": "otimo", "2": "bom", "3": "neutro", "4": "ruim"}.get(opcao, "bom")

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """INSERT INTO progresso (materia_id, data_estudo, horas_estudadas, anotacoes, humor)
             VALUES (%s, CURDATE(), %s, %s, %s)"""
    cursor.execute(sql, (materia_id, horas, anotacoes, humor))
    conexao.commit()

    print("\n✅ Progresso registrado com sucesso!")
    fechar(conexao, cursor)

def ver_progresso():
    """Exibe o histórico de progresso."""
    print("\n--- MEU PROGRESSO ---")

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """SELECT p.data_estudo, m.nome, p.horas_estudadas, p.humor, p.anotacoes
             FROM progresso p
             LEFT JOIN materias m ON p.materia_id = m.id
             ORDER BY p.data_estudo DESC"""
    cursor.execute(sql)
    registros = cursor.fetchall()

    if not registros:
        print("Nenhum progresso registrado ainda.")
    else:
        for r in registros:
            print(f" {r[0]} | {r[1]} | {r[2]}h | Humor: {r[3]}")
            if r[4]:
                print(f"    {r[4]}")

    fechar(conexao, cursor)