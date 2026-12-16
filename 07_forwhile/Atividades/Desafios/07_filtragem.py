total = 0
for i in range(1, 6):
    valor = float(input(f"Venda {i}: "))
    if valor <= 0:
        print("Registro ignorado")
        continue
    total += valor
print(f"Total válido: R$ {total:.2f}")
