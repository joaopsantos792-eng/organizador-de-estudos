#listas das funções 
materias = []
tarefas = []
descricao_tarefas = []
status_tarefas = []
materias_da_tarefa = []

#funcao para cadastrar materias
def cadastrar_materia():
    materia = input("\nDigite o nome da matéria a ser cadastrada: ")
    #adiciona a materia digitada pelo usuário na lista de materias
    materias.append(materia)
    print("MATERIA CADASTRADA COM SUCESSO!")

#funcao para cadastrar tarefas
def cadastrar_tarefa():
    print("1- Cadastrar tarefa")
    print("2- ver lista de tarefas")
    resp_tarefa = input("Digite a opção desejada: ")

    if resp_tarefa == "1":
        tarefa_cad = input("\nDigite o titulo da tarefa em caixa alta ex: (CALCULO_MATEMATICO): ")
        #adiciona a tarefa digitada pelo usuário na lista de tarefas
        tarefas.append(tarefa_cad)
        print("De qual materia essa tarefa é?")
        #lista as materias cadastradas para o usuário escolher a matéria da tarefa
        for i in range(len(materias)):
            print(materias[i])
        
        materia_tarefa = input(": ")
        #adiciona a matéria da tarefa digitada pelo usuário na lista de materias da tarefa
        materias_da_tarefa.append(materia_tarefa)

        descricao = input("Digite oque você deve fazer na tarefa: ")
        #adiciona a descrição da tarefa digitada pelo usuário na lista de descrição das tarefas
        descricao_tarefas.append(descricao)
        
        #por padrão, toda tarefa cadastrada tem o status "Pendente", e esse status é adicionado na lista de status das tarefas
        status_tarefas.append("Pendente")
        print("TAREFA CADASTRADA COM SUCESSO!")

    elif resp_tarefa == "2":
        #lista as tarefas cadastradas
        for i in range(len(tarefas)):
            print("\n======================================================")
            #mostrar o titulo da tarefa e ao lado a materia correpondente aa ela
            print(f"\n{i}-{tarefas[i]}: {materias_da_tarefa[i]}")
            #mostrar a descrição da tarefa
            print(f"\n{descricao_tarefas[i]}")
            #mostrar o status da tarefa
            print(f"\nSTATUS: {status_tarefas[i]}")

            #mostra as opções de gerenciamento das tarefas cadastradas do usuario
            print("\nOPÇÕES DE GERENCIAMENTO DA TAREFA")
            print("1- Marcar como concluída")
            print("2- Ver a proxima tarefa")
            print("0- Voltar para o menu principal")
            resp_gerenciamento = input(": ")

            if resp_gerenciamento == "1":
                print(f"Tarefa {i}-{tarefas[i]} marcada como concluída!")
                #muda o status da tarefa para "Concluída" na lista de status das tarefas
                status_tarefas[i] = "Concluída"

            elif resp_gerenciamento == "2":
                #continua para a próxima tarefa sem realizar nenhuma ação na tarefa atual
                continue

            elif resp_gerenciamento == "0":
                #volta para o menu principal sem realizar nenhuma ação na tarefa atual
                break
    else:
        print("Opção inválida. Por favor, escolha uma opção válida.")

