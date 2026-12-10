CAPACIDADE = 24

quantidade = int(input("Quantidade de produtos: "))
caixas_completas = quantidade // CAPACIDADE
produtos_restantes = quantidade % CAPACIDADE
print(f"Caixas completas: {caixas_completas}")
print(f"Produtos restantes: {produtos_restantes}")

