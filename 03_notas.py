media = float(input("Digite a média: "))
frequencia = float(input("Digite a frequência: "))

if media < 0 or media > 10 or frequencia < 0 or frequencia > 100:
    print("Dados inválidos")
elif frequencia < 75:
    print("Reprovado por frequência")
elif media >= 7:
    print("Aprovado")
elif media >= 5:
    print("Recuperação")
else:
    print("Reprovado por nota")
