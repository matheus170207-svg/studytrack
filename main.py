from materias import adicionar_materia, listar_materias
from tarefas import adicionar_tarefa, listar_tarefas, concluir_tarefa
from metas import adicionar_meta, listar_metas
from progresso import registrar_progresso, ver_progresso

def menu():
    while True:
        print("\n STUDYTRACK")
        print("[1] Gerenciar Matérias")
        print("[2] Gerenciar Tarefas")
        print("[3] Gerenciar Metas")
        print("[4] Registrar Progresso")
        print("[0] Sair")
       

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("\n[1] Adicionar matéria")
            print("[2] Listar matérias")
            sub = input("Escolha: ")
            if sub == "1":
                adicionar_materia()
            elif sub == "2":
                listar_materias()

        elif opcao == "2":
            print("\n[1] Adicionar tarefa")
            print("[2] Listar tarefas")
            print("[3] Concluir tarefa")
            sub = input("Escolha: ")
            if sub == "1":
                adicionar_tarefa()
            elif sub == "2":
                listar_tarefas()
            elif sub == "3":
                concluir_tarefa()

        elif opcao == "3":
            print("\n[1] Adicionar meta")
            print("[2] Listar metas")
            sub = input("Escolha: ")
            if sub == "1":
                adicionar_meta()
            elif sub == "2":
                listar_metas()

        elif opcao == "4":
            print("\n[1] Registrar progresso de hoje")
            print("[2] Ver histórico de progresso")
            sub = input("Escolha: ")
            if sub == "1":
                registrar_progresso()
            elif sub == "2":
                ver_progresso()

        elif opcao == "0":
            print("\nAté logo! Continue estudando!")
            break

        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()