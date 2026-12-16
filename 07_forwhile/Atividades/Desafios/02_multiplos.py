numero = int(input("Número: "))

if numero <= 0:
    print("Valor inválido! Digite um número maior que zero.")
else:
    for i in range(1, 6):
        
        multiplo = numero * i
        print(numero, "x", i, "=", multiplo)