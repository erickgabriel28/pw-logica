tarefas = []
feitas = []

while True:
    print("\n===== MINHAS TAREFAS =====")
    print("1 - Adicionar Tarefa")
    print("2 - Ver tarefa")
    print("3 - Concluir tarefa")
    print("4 - Remover tarefa")
    print("5 - Sair")
    opcao = input("Escolhe: ")

    if opcao == "1":
        tarefa = input("Nova tarefa:")
        tarefas.append(tarefa)
        feitas.append(False)
        print(f"'{tarefa}' adicioada!")
    elif opcao == "2":
        if len(tarefas) == 0:
            print("Nenhuma tarefa.")
        else:
            for i in range(len(tarefas)):
                status = "[x]" if feitas[i] else "[ ]"
                print(f"{i + 1}. {status} {tarefas[i]}")
            total = len(tarefas)
            concluidas = feitas.count(True)
            print(f"\n{concluidas}/{total} concluidas")
    elif opcao == "3":
        num = int(input("Numero de tarefa: "))
        if num >= 1 and num <= len(tarefas):
            feitas[num - 1] = True
            print(f"'{tarefas[num - 1]}' concluido!")
        else:
            print("Numero invalido")
    elif opcao == "4":
        num = int(input("Numero de tarefas: "))
        if num >= 1 and num <= len(tarefas):
            removida = tarefas.pop(num - 1)
            feitas.pop(num - 1)
            print(f"'{removida}' removida!")
        else:
            print("Numero invalido!")
    elif opcao == "5":
        print("Tchau!")
        break
    else:
        print("Opção invalida!")