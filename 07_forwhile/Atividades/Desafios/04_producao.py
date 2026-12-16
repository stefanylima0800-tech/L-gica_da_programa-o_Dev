total = 0
for dia in range(1, 6):
    quantidade = int(input(f"Produção do dia {dia}: "))
    total += quantidade
print("Total:", total)
print(f"Média: {total / 5:.2f}")
