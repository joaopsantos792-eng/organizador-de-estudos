#puxa do arquivo funcoes.py as funções necessárias para o programa
from funcoes import *

resp = ""
#mostra o menu enquanto o usuário não digitar "0" para sair do programa
while resp != "0":
    print("\n======================================================")
    print("ORGANIZADOR DE ESTUDOS")
    print("1- Cadastrar matérias de estudo")
    print("2- Cadastrar tarefas de estudo/Ver tarefas")
    print("0 - Sair")
    print("\n======================================================")
    resp = input("Digite a opção desejada: ")
    print("======================================================")

#realiza a função escolhida pelo usuário, ou mostra uma mensagem de erro caso a opção seja inválida
    if resp == "1":
        cadastrar_materia()

    elif resp == "2":
        cadastrar_tarefa()

    elif resp == "0":
        print("Obrigado por utilizar meu organizador de estudos. Até a próxima!")
        break

    else:     
        print("\n======================================================")
        print("OPÇÃO INVÁLIDA. POR FAVOR, ESCOLHA UMA OPÇÃO VÁLIDA.")
        print("======================================================")