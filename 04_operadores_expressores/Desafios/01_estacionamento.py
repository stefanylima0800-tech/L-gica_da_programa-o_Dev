VALOR_HORA = 8
TAXA_FIXA = 5

horas = float(input("Horas utilizadas: "))
valor_horas = horas * VALOR_HORA
total = valor_horas + TAXA_FIXA

print("-" * 40)
print("relatorio de cobrança")
print("-" * 40)
print(f"Horas utilizadas: {horas}")
print(f"Valor das horas: R$ {valor_horas:.2f}")
print(f"Taxa fixa: R$ {TAXA_FIXA:.2f}")
print(f"Total a pagar: R$ {total:.2f}")
print("-" * 40)