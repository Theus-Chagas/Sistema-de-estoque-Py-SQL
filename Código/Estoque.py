import pyodbc

def menu():
    print("\n======SISTEMA DE ESTOQUE======")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Editar produto")
    print("4 - Excluir produto")
    print("5 - Sair")

while True:
    menu()
    opcao = input("Escolha uma opção do sistema: ")

    if opcao == "1":
        print("Cadastrar produto")
    elif opcao == "2":
        print("Listagem dos produtos")
    elif opcao == "3":
        print("Editar produto")
    elif opcao == "4":
        print("Excluir produto")
    elif opcao == "5":
        print("Saindo do Sistema...")
        break
    else:
        print("Opção inválida! Escolha um opção.")