producao = []

META = 100

for i in range(5):
    while True:
        quantidade = int(input(f"Digite a produção do {i + 1}º dia: "))

        if quantidade >= 0:
            producao.append(quantidade)
            break
        else:
            print("Quantidade inválida! Digite um valor igual ou maior que zero.")

total = sum(producao)

media = total / len(producao)

dias_meta = 0

for quantidade in producao:
    if quantidade >= META:
        dias_meta += 1

print("\n===== RELATÓRIO DE PRODUÇÃO =====")
print(f"Produção diária: {producao}")
print(f"Produção total: {total}")
print(f"Média diária: {media:.2f}")
print(f"Dias com meta atingida: {dias_meta}")
print(f"Meta diária: {META}")