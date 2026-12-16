
estoque = 50
PRECO = 20

faturamento = 0
unidades_vendidas = 0


while True:

    
    print("\n===================================")
    print("SISTEMA DE GESTÃO DA DISTRIBUIDORA")
    print("===================================")
    print("1 - Registrar entrada")
    print("2 - Registrar venda")
    print("3 - Consultar relatório")
    print("0 - Encerrar")
    print("===================================")

    
    opcao = input("Escolha uma opção: ")

    
    if opcao == "1":
        quantidade = int(input("Digite a quantidade de entrada: "))

        if quantidade > 0:
            estoque += quantidade
            print("Entrada registrada com sucesso!")
            print(f"Estoque atual: {estoque} unidades.")
        else:
            print("Erro: a quantidade deve ser maior que zero.")

    
    elif opcao == "2":
        quantidade = int(input("Digite a quantidade para venda: "))

        if quantidade <= 0:
            print("Erro: a quantidade deve ser maior que zero.")

        elif quantidade > estoque:
            print("Erro: estoque insuficiente.")

        else:
            valor_venda = quantidade * PRECO

            estoque -= quantidade
            faturamento += valor_venda
            unidades_vendidas += quantidade

            print("Venda realizada com sucesso!")
            print(f"Quantidade vendida: {quantidade}")
            print(f"Valor da venda: R$ {valor_venda:.2f}")
            print(f"Estoque atual: {estoque} unidades.")

    
    elif opcao == "3":
        print("\n========== RELATÓRIO ==========")
        print(f"Estoque atual: {estoque} unidades")
        print(f"Preço unitário: R$ {PRECO:.2f}")
        print(f"Unidades vendidas: {unidades_vendidas}")
        print(f"Faturamento acumulado: R$ {faturamento:.2f}")
        print("===============================")

    
    elif opcao == "0":
        print("\nEncerrando o sistema...")
        break

    
    else:
        print("Opção inválida! Tente novamente.")


print("\n===================================")
print("          RELATÓRIO FINAL")
print("===================================")
print(f"Estoque final: {estoque} unidades")
print(f"Unidades vendidas: {unidades_vendidas}")
print(f"Faturamento total: R$ {faturamento:.2f}")
print("===================================")
print("Sistema encerrado!")
