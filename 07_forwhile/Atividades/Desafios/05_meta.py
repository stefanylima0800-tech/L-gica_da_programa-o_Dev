meta = int(input("Meta: "))

producao = 0
lotes = 0

while meta <= 0:
    print("Meta inválida! Digite um valor positivo.")
    meta = int(input("Meta: "))


while producao < meta:

    quantidade = int(input("Quantidade do lote: "))

    if quantidade <= 0:
        print("Quantidade inválida! Tente novamente.")
        continue

    producao += quantidade

    lotes += 1

print("\n--- RELATÓRIO DE PRODUÇÃO ---")
print(f"Meta: {meta}")
print(f"Produção total: {producao}")
print(f"Quantidade de lotes válidos: {lotes}")
print("Meta alcançada!")