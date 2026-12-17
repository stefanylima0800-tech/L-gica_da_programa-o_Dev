
nomes = []
estoques = []
precos = []

faturamento = 0

while True:

    print("\n==================================")
    print("     SISTEMA DA DISTRIBUIDORA")
    print("==================================")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Consultar produto")
    print("4 - Registrar entrada")
    print("5 - Registrar venda")
    print("6 - Relatório financeiro")
    print("0 - Encerrar")
    print("==================================")

    opcao = input("Escolha uma opção: ")

    
    if opcao == "1":

        nome = input("Nome do produto: ").strip()

        if nome == "":
            print("Erro: o nome não pode ficar vazio.")

        elif nome in nomes:
            print("Erro: produto já cadastrado.")

        else:
            preco = float(input("Preço do produto: "))
            estoque = int(input("Estoque inicial: "))

            if preco <= 0:
                print("Erro: o preço deve ser maior que zero.")

            elif estoque < 0:
                print("Erro: o estoque não pode ser negativo.")

            else:
                nomes.append(nome)
                estoques.append(estoque)
                precos.append(preco)

                print("Produto cadastrado com sucesso!")

  
    elif opcao == "2":

        if len(nomes) == 0:
            print("Nenhum produto cadastrado.")

        else:
            print("\n=== LISTA DE PRODUTOS ===")

            for i in range(len(nomes)):
                print("Nome:", nomes[i])
                print("Estoque:", estoques[i])
                print("Preço: R$", precos[i])
                print("-------------------------")

    
    elif opcao == "3":

        nome = input("Digite o nome do produto: ").strip()

        if nome in nomes:
            indice = nomes.index(nome)

            print("\nProduto encontrado!")
            print("Nome:", nomes[indice])
            print("Estoque:", estoques[indice])
            print("Preço: R$", precos[indice])

        else:
            print("Produto não encontrado.")

   
    elif opcao == "4":

        nome = input("Nome do produto: ").strip()

        if nome in nomes:
            indice = nomes.index(nome)

            quantidade = int(input("Quantidade de entrada: "))

            if quantidade <= 0:
                print("Erro: quantidade deve ser maior que zero.")

            else:
                estoques[indice] += quantidade
                print("Entrada registrada com sucesso!")
                print("Estoque atualizado:", estoques[indice])

        else:
            print("Produto não encontrado.")

    
    elif opcao == "5":

        nome = input("Nome do produto: ").strip()

        if nome in nomes:
            indice = nomes.index(nome)

            quantidade = int(input("Quantidade vendida: "))

            if quantidade <= 0:
                print("Erro: quantidade deve ser maior que zero.")

            elif quantidade > estoques[indice]:
                print("Erro: estoque insuficiente.")

            else:
                total = quantidade * precos[indice]

                estoques[indice] -= quantidade
                faturamento += total

                print("\nVenda realizada com sucesso!")
                print("Produto:", nomes[indice])
                print("Quantidade:", quantidade)
                print("Valor da venda: R$", total)
                print("Estoque restante:", estoques[indice])

        else:
            print("Produto não encontrado.")

    
    elif opcao == "6":

        print("\n==================================")
        print("       RELATÓRIO FINANCEIRO")
        print("==================================")
        print("Faturamento acumulado: R$", faturamento)
        print("Quantidade de produtos cadastrados:", len(nomes))

        print("\n=== ESTOQUE ATUAL ===")

        for i in range(len(nomes)):
            print(nomes[i], "- Estoque:", estoques[i])

        print("==================================")

    
    elif opcao == "0":

        print("Sistema encerrado!")
        break

    else:
        print("Opção inválida! Tente novamente.")
