produtos = []

produtos.append(["Arroz", 25.50, 10])
produtos.append(["Feijão", 8.50, 20])

while True:
    print("\n===== MENU =====")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Total do estoque")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome do produto: ")
        preco = float(input("Digite o preço: "))
        estoque = int(input("Digite a quantidade em estoque: "))

        produtos.append([nome, preco, estoque])

        print("Produto cadastrado com sucesso!")

    elif opcao == "2":
        print("\n--- PRODUTOS CADASTRADOS ---")

        for produto in produtos:
            print("Nome:", produto[0])
            print("Preço: R$", produto[1])
            print("Estoque:", produto[2])
            print("-------------------")

    elif opcao == "3":
        total = 0

        for produto in produtos:
            total += produto[1] * produto[2]

        print("Valor total do estoque: R$", total)

    elif opcao == "4":
        print("Programa encerrado!")
        break

    else:
        print("Opção inválida! Tente novamente.")