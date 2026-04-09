#puxa do arquivo funcoes.py as funções necessárias para o programa
from funcoes import *

#variaveis e semelhantes
lista_opcoes = ["1", "2", "3", "0"]
resp = "1"

#mostra o menu enquanto o usuário não digitar "0" para sair do programa
while resp != "0":
    print("\n======================================================")
    print("ORGANIZADOR DE ESTUDOS")
    print("1- Cadastrar matérias de estudo")
    print("2- Cadastrar tarefas de estudo")
    print("3- Ver uma lista de tudo que você tem para estudar")
    print("0 - Sair")
    print("\n======================================================")
    resp = input("Digite a opção desejada: ")
    print("======================================================")

#realiza a função escolhida pelo usuário, ou mostra uma mensagem de erro caso a opção seja inválida
    if resp == "1":
        cadastrar_materia()

    elif resp == "2":
        cadastrar_tarefa()

    elif resp == "3":
        print("Opção 3 selecionada")

    elif resp == "0":
        print("Obrigado por utilizar meu organizador de estudos. Até a próxima!")
        break

    else:     
        print("\n======================================================")
        print("OPÇÃO INVÁLIDA. POR FAVOR, ESCOLHA UMA OPÇÃO VÁLIDA.")
        print("======================================================")