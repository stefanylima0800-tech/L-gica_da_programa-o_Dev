VALOR_HORA = 8
receita = 0

for i in range(1, 4):

    horas = float(input(f"Digite as horas do {i}º veículo: "))

    while horas <= 0:
        print("Tempo inválido! Digite um valor maior que zero.")
        horas = float(input(f"Digite novamente as horas do {i}º veículo: "))

    cobranca = horas * VALOR_HORA

    receita += cobranca

    print("Valor a pagar: R$", cobranca)

print("\n--- RELATÓRIO FINAL ---")
print("Receita total: R$", receita)