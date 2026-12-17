precos = []

# Receba quatro preços válidos
for i in range(4):
    while True:
        preco = float(input(f"Digite o {i + 1}º preço: "))

        if preco > 0:
            precos.append(preco)
            break
        else:
            print("Preço inválido! Digite um valor maior que zero.")

# Identifique os valores mínimo e máximo
menor = min(precos)
maior = max(precos)

# Calcule a média
media = sum(precos) / len(precos)

# Ordene os preços
precos.sort()

# Apresente o relatório
print("\n===== RELATÓRIO DE PREÇOS =====")
print(f"Preços em ordem crescente: {precos}")
print(f"Menor preço: R$ {menor:.2f}")
print(f"Maior preço: R$ {maior:.2f}")
print(f"Média dos preços: R$ {media:.2f}")