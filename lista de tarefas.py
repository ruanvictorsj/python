def principal():
    tarefas = []

    while True:
        print("\n===== Lista de Tarefas =====")
        print("1. Adicionar Tarefa")
        print("2. Mostrar tarefas")
        print("3. Marcar tarefa como concluída")
        print("4. Sair")

        escolha = input("Digite sua opção: ")

        if escolha == '1':
            print()
            n_tarefas = int(input("Quantas tarefas você deseja adicionar? "))

            for i in range(n_tarefas):
                tarefa = input("Digite a tarefa: ")
                tarefas.append({"tarefa": tarefa, "feito": False})
                print("Tarefa adicionada!")

        elif escolha == '2':
            print("\nTarefas:")

            if len(tarefas) == 0:
                print("Nenhuma tarefa cadastrada.")
            else:
                for indice, tarefa in enumerate(tarefas):
                    status = "Feito" if tarefa["feito"] else "Ainda não concluída"
                    print(f"{indice + 1}. {tarefa['tarefa']} - {status}")

        elif escolha == '3':
            indice_da_tarefa = int(
                input("Digite o número da tarefa para marcá-la como concluída: ")
            ) - 1

            if 0 <= indice_da_tarefa < len(tarefas):
                tarefas[indice_da_tarefa]["feito"] = True
                print("Tarefa marcada como concluída!")
            else:
                print("Número de tarefa inválido.")

        elif escolha == '4':
            print("Saindo da lista de tarefas.")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    principal()