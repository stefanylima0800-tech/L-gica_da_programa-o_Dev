idade = int(input("Idade: "))

if idade < 0:
    print("Idade inválida")
elif idade >= 18:
    print("Maior de idade")
else:
    print("Menor de idade")
