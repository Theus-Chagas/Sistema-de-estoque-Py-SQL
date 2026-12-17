import pyodbc
import os
from dotenv import load_dotenv
from decimal import Decimal, InvalidOperation

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# Conexão com o banco de dados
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
    produto =  input("Escreva o nome do produto: ").strip()
    if produto == "":
        print("Nome do produto inválido! Digite um nome válido.")
        return
    try:
        preço = Decimal(input("Digite o preço do produto: "))
    except InvalidOperation:
        print("Preço inválido! Digite um número válido.")
        return
    if preço <= 0:
        print("Preço inválido! Digite um número positivo.")
        return
    try:
        quantidade = int(input("Digite a quantidade do produto: "))
    except ValueError:
        print("Quantidade inválida! Digite um número válido.")
        return
    if quantidade <= 0:
        print("Quantidade inválida! Digite um número positivo.")
        return
#função para inserir os dados do produto no banco de dados
    cursor = conexao.cursor()
    try:
        cursor.execute("""insert into Produtos (Produto, Preço, Quantidade) values (?, ?, ?)""", (produto, preço, quantidade))
        conexao.commit()
        print("======Produto cadastrado com sucesso!======")
    except Exception as e:
        print(f"Erro ao cadastrar produto: {e}")
    finally:
        cursor.close()

#função para listar os produtos cadastrados no banco de dados
def listar_produto():
    cursor = conexao.cursor()
    try:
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
    try:
        input_id = input("Digite o ID do produto que deseja editar: ")
        cursor.execute("select * from Produtos where idProduto = ?", (input_id,))
        produto = cursor.fetchone()
        if produto:
            print(f"ID: {produto.idProduto}, Produto: {produto.Produto}, Preço: R${produto.Preço}, Quantidade: {produto.Quantidade}")
            novo_produto = input("Digite o novo nome do produto: ").strip()
            if novo_produto == "":
                print("Nome do produto inválido! Digite um nome válido.")
                return
            try:
                novo_preço = Decimal(input("Digite o novo preço do produto: "))
            except InvalidOperation:
                print("Preço inválido! Digite um número válido.")
                return
            if novo_preço <= 0:
                    print("Preço inválido! Digite um número positivo.")
                    return
            try:
                nova_quantidade = int(input("Digite a nova quantidade do produto: "))
            except ValueError:
                print("Quantidade inválida! Digite um número válido.")
                return
            if nova_quantidade <= 0:
                print("Quantidade inválida! Digite um número positivo.")
                return
            cursor.execute("update Produtos set Produto = ?, Preço = ?, Quantidade = ? where idProduto = ?", (novo_produto, novo_preço, nova_quantidade, input_id))
            conexao.commit()
            print("====Produto atualizado com sucesso!====")
            return
        else:
            print("Produto não encontrado.")
    except Exception as e:
        print(f"Erro ao editar produto: {e}")
    finally:  #Uso do finally para garantir que o cursor seja fechado mesmo que ocorra algo
        cursor.close()

#função para excluir um produto do banco de dados
def excluir_produto():
    cursor = conexao.cursor()
    print("======Excluir produto======")
    try:
        input_id = input("Digite o ID do produto que deseja excluir: ")
        cursor.execute("select * from Produtos where idProduto = ?", (input_id,))
        produto = cursor.fetchone()
        if produto:
            print(f"ID: {produto.idProduto}, Produto: {produto.Produto}, Preço R${produto.Preço}, Quantidade: {produto.Quantidade}")
            conf = input("Tem certeza que deseja excluir este produto? (s/n): ").strip().lower()
            if conf == "s":
                cursor.execute("delete from Produtos where idProduto = ?", (input_id,))
                conexao.commit()
                print("====Produto excluído com sucesso!====")
            elif conf == "n":
                print("Exclusão não foi realizada.")
            else:
                print("Opção inválida. Exclusão não foi realizada.")
        else:
            print("Produto não encontrado.")
    except Exception as e:
        print(f"Erro ao excluir produto: {e}")
    finally:  #Uso do finally para garantir que o cursor seja fechado mesmo que ocorra algo
        cursor.close()

#loop principal do sistema de estoque
try:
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
            break
        else:
            print("Opção inválida! Escolha um opção.")
finally:  #Uso do finally para garantir que a conexão seja fechada mesmo que ocorra algo
    conexao.close()