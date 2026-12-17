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
    "TrustServerCertificate=yes;"
)

conexao = pyodbc.connect(dados_conexao)

#função para exibir o menu inicial do sistema de estoque
def menu():
    print("\n======SISTEMA DE ESTOQUE======")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Editar produto")
    print("4 - Excluir produto")
    print("5 - Sair")

#função para cadastrar um produto no banco de dados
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
    try:
        quantidade = int(input("Digite a quantidade do produto: "))
    except ValueError:
        print("Quantidade inválida! Digite um número válido.")
        return
    if quantidade < 0:
        print("Quantidade inválida! Digite um número positivo.")
        return
#função para inserir os dados do produto no banco de dados
    cursor = conexao.cursor()
    cursor.execute("""insert into Produtos (Produto, Preço, Quantidade) values (?, ?, ?)""", (produto, preço, quantidade))
    conexao.commit()
    cursor.close()
    print("======Produto cadastrado com sucesso!======")

#função para listar os produtos cadastrados no banco de dados
def listar_produto():
    try:
        cursor = conexao.cursor()
        cursor.execute("select * from Produtos")
        produtos = cursor.fetchall()
        print("======Lista de produtos======")
        for produto in produtos:
            print(f"ID: {produto.idProduto}, Produto: {produto.Produto}, Preço: R${produto.Preço}, Quantidade: {produto.Quantidade}")
    except Exception as e:
        print(f"Erro ao listar produtos: {e}")
    finally:
        cursor.close()

#função para editar os dados de um produto no banco de dados
def editar_produto():
    cursor = conexao.cursor()
    print("======Editar produto======")
    input_id = input("Digite o ID do produto que deseja editar: ")
    cursor.execute("select * from Produtos where idProduto = ?", (input_id,))
    produto = cursor.fetchone()
    try:
        if produto:
            print(f"ID: {produto.idProduto}, Produto: {produto.Produto}, Preço: R${produto.Preço}, Quantidade: {produto.Quantidade}")
            novo_produto = input("Digite o novo nome do produto: ")
            try:
                novo_preço = Decimal(input("Digite o novo preço do produto: "))
            except InvalidOperation:
                print("Preço inválido! Digite um número válido.")
                return
            if novo_preço < 0:
                    print("Preço inválido! Digite um número positivo.")
                    return
            try:
                nova_quantidade = int(input("Digite a nova quantidade do produto: "))
            except ValueError:
                print("Quantidade inválida! Digite um número válido.")
                return
            if nova_quantidade < 0:
                print("Quantidade inválida! Digite um número positivo.")
                return
            cursor.execute("update Produtos set Produto = ?, Preço = ?, Quantidade = ? where idProduto = ?", (novo_produto, novo_preço, nova_quantidade, input_id))
            conexao.commit()
            print("Produto atualizado com sucesso!")
            return
        else:
            print("Produto não encontrado.")
    finally:  #Uso do finally para garantir que o cursor seja fechado mesmo que ocorra algo
        cursor.close()

#função para excluir um produto do banco de dados
def excluir_produto():
    cursor = conexao.cursor()
    print("======Excluir produto======")
    input_id = input("Digite o ID do produto que deseja excluir: ")
    cursor.execute("select * from Produtos where idProduto = ?", (input_id,))
    produto = cursor.fetchone()
    try:
        if produto:
            print(f"ID: {produto.idProduto}, Produto: {produto.Produto}, Preço R${produto.Preço}, Quantidade: {produto.Quantidade}")
            conf = input("Tem certeza que deseja excluir este produto? (s/n): ")
            if conf.lower() == "s":
                cursor.execute("delete from Produtos where idProduto = ?", (input_id,))
                conexao.commit()
                print("Produto excluído com sucesso!")
            else:
                print("Exclusão não concluída.")
        else:
            print("Produto não encontrado.")
    finally:  #Uso do finally para garantir que o cursor seja fechado mesmo que ocorra algo
        cursor.close()

#loop principal do sistema de estoque
while True:
    menu()
    opcao = input("Escolha uma opção do sistema: ")

    if opcao == "1":
        cadastrar_produto()
    elif opcao == "2":
        listar_produto()
    elif opcao == "3":
        editar_produto()
    elif opcao == "4":
        excluir_produto()
    elif opcao == "5":
        print("Saindo do Sistema...")
        conexao.close()
        break
    else:
        print("Opção inválida! Escolha um opção.")