
saldo = 1000.0
total_depositos = 0
total_pagamentos = 0

while True:
    print("\n===== MENU PRINCIPAL =====")
    print("1 - Depósito")
    print("2 - Pagamento")
    print("3 - Consulta de saldo")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        valor = float(input("Digite o valor do depósito: R$ "))

        if valor > 0:
            saldo += valor
            total_depositos += valor
            print("Depósito realizado com sucesso!")
        else:
            print("Erro: o valor do depósito deve ser positivo.")


    elif opcao == "2":
        valor = float(input("Digite o valor do pagamento: R$ "))

        if valor > 0 and valor <= saldo:
            saldo -= valor
            total_pagamentos += valor
            print("Pagamento realizado com sucesso!")
        elif valor <= 0:
            print("Erro: o valor do pagamento deve ser positivo.")
        else:
            print("Erro: saldo insuficiente.")

    
    elif opcao == "3":
        print("\n===== CONSULTA DE SALDO =====")
        print(f"Saldo atual: R$ {saldo:.2f}")

    
    elif opcao == "4":
        print("\nEncerrando o sistema...")
        break

    
    else:
        print("Opção inválida! Tente novamente.")


print("\n===== RELATÓRIO FINANCEIRO =====")
print(f"Saldo final: R$ {saldo:.2f}")
print(f"Total de depósitos: R$ {total_depositos:.2f}")
print(f"Total de pagamentos: R$ {total_pagamentos:.2f}")
print("Sistema encerrado.")
