
linhas = "-" * 60

while True:
    print(linhas)
    print("MENU DE OPÇÕES")
    print("1 - Opção 1")
    print("2 - Opção 2")
    print("3 - Opção 3")
    print("0 - Sair")
    print(linhas)

    try:
        opcao = int(input("Digite um código (1, 2, 3 ou 0): "))

        if opcao == 0:
            print("\nVocê escolheu sair do sistema!")
            break

        elif opcao in (1, 2, 3):
            print(f"\nVocê digitou a opção {opcao}.")

        else:
            print(f"\nOpção {opcao} inválida!")

        print(linhas)
        continuar = input("Deseja realizar outra operação? (S/N): ").strip().upper()

        if continuar == "N":
            print("\nDeseja realmente sair do sistema?")

            confirmar = input("Confirma a saída? (S/N): ").strip().upper()

            if confirmar == "S":
                print("Sistema encerrado. Até logo!")
                break
            else:
                print("Retornando ao menu...")

        elif continuar == "S":
            print("Retornando ao menu...")

        else:
            print("Resposta inválida. Retornando ao menu...")

    except ValueError:
        print("\nEntrada inválida! Digite apenas números inteiros.")

print(linhas)
print("PROGRAMA FINALIZADO")
print(linhas)
