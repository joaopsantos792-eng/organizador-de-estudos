from funcoes import *

#variaveis e semelhantes
lista_opcoes = ["1", "2", "3", "4", "0"]
resp = "1"
materias = []

while resp != "0":
    print("\n======================================================")
    print("ORGANIZADOR DE ESTUDOS")
    print("1- Cadastrar materias de estudo")
    print("2- Cadastrar tarefas de estudo")
    print("3- Definir quanto tempo pretende estudar cada uma")
    print("4- Ver uma lista de tudo que você tem para estudar")
    print("5- Marcar o que já concluí")
    print("0 - Sair")
    print("\n======================================================")
    resp = input("Digite a opção desejada: ")
    print("======================================================")

    if resp == "1":
        materia = cadastrar_materia()
        materias.append(materia)
        print(f"\n{materia} cadastrada com sucesso!")

    elif resp == "2":
        print("Opção 2 selecionada")

    elif resp == "3":
        print("Opção 3 selecionada")

    elif resp == "4":
        print("Opção 4 selecionada")

    elif resp == "0":
        print("Obrigado por utilizar meu organizador de estudos. Até a próxima!")
        break

    else:     
        print("\n======================================================")
        print("OPÇÃO INVÁLIDA. POR FAVOR, ESCOLHA UMA OPÇÃO VÁLIDA.")
        print("======================================================")