saldo = 500

while True:
    print("\n1 - Consultar saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("0 - Sair")

    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("Opção inválida")
        continue

    if opcao == 0:
        break

    if opcao == 1:
        print(f"Saldo: R$ {saldo:.2f}")

    elif opcao == 2:
        try:
            valor = float(input("Informe o valor do depósito: "))
        except ValueError:
            print("Valor inválido")
            continue

        if valor <= 0:
            print("Valor inválido")
        else:
            saldo += valor

    elif opcao == 3:
        try:
            valor = float(input("Informe o valor do saque: "))
        except ValueError:
            print("Valor inválido")
            continue

        if valor <= 0:
            print("Valor inválido")
        elif valor > saldo:
            print("Saldo insuficiente")
        else:
            saldo -= valor

    else:
        print("Opção inválida")

print(f"Saldo final: R$ {saldo:.2f}")
