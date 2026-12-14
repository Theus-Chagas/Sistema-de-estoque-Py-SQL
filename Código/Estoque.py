import pyodbc
import os
from dotenv import load_dotenv
from decimal import Decimal, InvalidOperation

load_dotenv()

driver = os.getenv("DB_DRIVER")
servidor = os.getenv("DB_SERVER")
banco = os.getenv("DB_DATABASE")

dados_conexao = (
    f"DRIVER={{{driver}}};"
    f"SERVER={servidor};"
    f"DATABASE={banco};"
    "Trusted_Connection=yes;"
    "TrustServerCer tificate=yes;"
)

conexao = pyodbc.connect(dados_conexao)

def menu():
    print("\n======SISTEMA DE ESTOQUE======")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Editar produto")
    print("4 - Excluir produto")
    print("5 - Sair")

def cadastrar_produto():
    print("======Cadastro de produto======")
    produto =  input("Escreva o nome do produto: ")
    try:
        preço = Decimal(input("Digite o preço do produto: "))
    except InvalidOperation:
        print("Preço inválido! Digite um número válido.")
        return
    if preço < 0:
        print("Preço inválido! Digite um número positivo.")
        return
    quantidade = int(input("Digite a quantidade do produto: "))
    if quantidade < 0:
        print("Quantidade inválida! Digite um número positivo.")
        return

    cursor = conexao.cursor()
    cursor.execute("""insert into Produtos (Produto, Preço, Quantidade) values (?, ?, ?)""", (produto, preço, quantidade))
    conexao.commit()

    print("======Produto cadastrado com sucesso!======")

while True:
    menu()
    opcao = input("Escolha uma opção do sistema: ")

    if opcao == "1":
        cadastrar_produto()
    elif opcao == "2":
        print("======Listagem dos produtos======")
    elif opcao == "3":
        print("======Editar produto======")
    elif opcao == "4":
        print("======Excluir produto======")
    elif opcao == "5":
        print("Saindo do Sistema...")
        break
    else:
        print("Opção inválida! Escolha um opção.")