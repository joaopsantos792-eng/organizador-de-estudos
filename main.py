from funcoes import *

#variaveis e semelhantes
lista_opcoes = ["1", "2", "3", "4", "0"]
resp = "1"


while resp != "0":
    print("\nORGANIZADOR DE ESTUDOS")
    print("1- Cadastrar matérias ou tarefas de estudo")
    print("2- Definir quanto tempo pretende estudar cada uma")
    print("3- Ver uma lista de tudo que você tem para estudar")
    print("4- Marcar o que já concluí")
    print("0 - Sair")
    resp = input("Digite a opção desejada: ")

    if resp == "1":
        print("Opção 1 selecionada")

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