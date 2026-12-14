print("-"*60)
print("MENU DE OPÇÕES")
print("1.Para Somar \n2.Para Subtrair. \n3.Multiplicar \n4.Divisão")
print("0.Para sair")
print("="*40)
v1 = float(input("valor1: "))
v2 = float(input("valor2: "))
opcao = int(input("Digite uma opção: "))

if opcao == 1:
    print("Resultado:", v1 + v2)
elif opcao == 2:
    print("Resultado:", v1 - v2)
elif opcao == 3:
    print("Resultado:", v1 * v2)
elif opcao == 4:
    if v2 != 0:
        print("Resultado:", v1 / v2)
    else:
        print("Erro: divisão por zero")
elif opcao == 0:
    print("Programa encerrado")
else:
    print("Opção inválida")