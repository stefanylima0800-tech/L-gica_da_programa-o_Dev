
# ==================================
# SISTEMA DE GERENCIAMENTO DE ESTOQUE
# ==================================

produtos = ["Notebook", "Mouse", "Teclado", "Monitor"]
precos = [3500.00, 80.00, 150.00, 1200.00]
estoque = [10, 25, 15, 8]
categorias = ["Informática", "Acessórios", "Periféricos", "Informática"]

linha = "=" * 45


# CONSULTAR PRODUTO

def consultar():

    codigo = input("Digite o código do produto: ")

    if not codigo.isdigit() or int(codigo) >= len(produtos):
        print("Código inválido!")
        return

    i = int(codigo)

    print(linha)
    print("DETALHES DO PRODUTO")
    print(f"Produto: {produtos[i]}")
    print(f"Categoria: {categorias[i]}")
    print(f"Preço: R$ {precos[i]:.2f}")
    print(f"Estoque: {estoque[i]} unidades")

    if estoque[i] == 0:
        print("Situação: ESGOTADO")
    elif estoque[i] <= 5:
        print("Situação: ESTOQUE BAIXO")
    else:
        print("Situação: ESTOQUE NORMAL")

    print(linha)


# LISTAR TODOS OS PRODUTOS

def listar():

    print("\nLISTA DE PRODUTOS")
    print(linha)

    for i in range(len(produtos)):
        print(f"Código: {i}")
        print(f"Produto: {produtos[i]}")
        print(f"Categoria: {categorias[i]}")
        print(f"Preço: R$ {precos[i]:.2f}")
        print(f"Estoque: {estoque[i]} unidades")
        print("-" * 35)


# RELATÓRIO DO ESTOQUE

def relatorio():

    total = sum(estoque)
    valor = 0

    for i in range(len(produtos)):
        valor += precos[i] * estoque[i]

    print("\nRELATÓRIO DO ESTOQUE")
    print(linha)
    print(f"Produtos cadastrados: {len(produtos)}")
    print(f"Quantidade total: {total} unidades")
    print(f"Valor total: R$ {valor:.2f}")
    print(linha)


# ATUALIZAR ESTOQUE

def atualizar():

    codigo = input("Digite o código do produto: ")

    if not codigo.isdigit() or int(codigo) >= len(produtos):
        print("Código inválido!")
        return

    i = int(codigo)

    quantidade = input("Quantidade a adicionar: ")

    if not quantidade.isdigit() or int(quantidade) <= 0:
        print("Quantidade inválida!")
        return

    estoque[i] += int(quantidade)

    print("Estoque atualizado com sucesso!")
    print(f"Novo estoque: {estoque[i]} unidades")


# PRODUTOS COM ESTOQUE BAIXO

def estoque_baixo():

    print("\nPRODUTOS COM ESTOQUE BAIXO")
    print(linha)

    encontrou = False

    for i in range(len(produtos)):

        if estoque[i] <= 5:
            encontrou = True
            print(f"Produto: {produtos[i]}")
            print(f"Estoque: {estoque[i]} unidades")

    if not encontrou:
        print("Nenhum produto com estoque baixo.")

    print(linha)


# MENU PRINCIPAL

while True:

    print("\n" + linha)
    print("SISTEMA DE GERENCIAMENTO")
    print(linha)

    print("1 - Consultar produto")
    print("2 - Listar produtos")
    print("3 - Relatório do estoque")
    print("4 - Atualizar estoque")
    print("5 - Produtos com estoque baixo")
    print("T - Encerrar sistema")

    print(linha)

    opcao = input("Escolha uma opção: ").strip().upper()

    if opcao == "1":
        consultar()

    elif opcao == "2":
        listar()

    elif opcao == "3":
        relatorio()

    elif opcao == "4":
        atualizar()

    elif opcao == "5":
        estoque_baixo()

    elif opcao == "T":
        print("Sistema encerrado. Até logo!")
        break

    else:
        print("Opção inválida!")

