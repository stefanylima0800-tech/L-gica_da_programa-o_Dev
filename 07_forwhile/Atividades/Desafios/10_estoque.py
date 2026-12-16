produto = "Mouse USB"
estoque = 20
MINIMO = 5
ativo = True
vendas = 0
while True:
    print("1 - Entrada | 2 - Venda | 3 - Consultar | 0 - Sair")
    opcao = input("Opção: ")
    if opcao == "0":
        break
    elif opcao in ("1", "2"):
        quantidade = int(input("Quantidade: "))
        if quantidade <= 0:
            print("Quantidade inválida")
        elif opcao == "1":
            estoque += quantidade
        elif not ativo:
            print("Produto inativo")
        elif quantidade > estoque:
            print("Estoque insuficiente")
        else:
            estoque -= quantidade
            vendas += quantidade
    elif opcao != "3":
        print("Opção inválida")
        continue
    print(f"{produto}: {estoque} unidades")
    if estoque <= MINIMO:
        print("Alerta de reposição")
print("Unidades vendidas:", vendas)
print("Estoque final:", estoque)
