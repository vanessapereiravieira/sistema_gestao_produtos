from db.conexao_banco import criar_conexao

conexao, cursor = criar_conexao()

def menu():
    while True:
        print("\n=== MENU PRODUTOS ===")
        print("1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Atualizar produto")
        print("4 - Deletar produto")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        # --- CADASTRAR ---
        if opcao == "1":
            nome = input("Digite o nome do produto:\n")
            descricao = input("Digite a descrição do produto:\n")
            preco = input("Digite o preço do produto:\n")
            quantidade = input("Digite a quantidade em estoque do produto:\n")
            inserirProduto(nome, descricao, preco, quantidade)
            print("Produto cadastrado com sucesso!!")

        # --- LISTAR ---
        elif opcao == "2":
            produto_lista = listarProdutos()
            for produto in produto_lista:
                print(produto)

        # --- ATUALIZAR ---
        elif opcao == "3":
            id = input("Digite o ID do produto:\n")
            nome = input("Digite o novo nome:\n")
            descricao = input("Digite a nova descrição:\n")
            preco = input("Digite o novo preço:\n")
            quantidade = input("Digite a nova quantidade:\n")
            atualizarProduto(id, nome, descricao, preco, quantidade)
            print("Produto atualizado com sucesso!!")

        # --- DELETAR ---
        elif opcao == "4":
            id = input("Digite o ID do produto:\n")
            deletarProduto(id)
            print("Produto deletado com sucesso!!")

        # --- SAIR ---
        elif opcao == "0":
            print("Saindo do Programa!!")
            break

        else:
            print("Opção inválida!")
