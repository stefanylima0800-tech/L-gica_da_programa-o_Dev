meta = int(input("Meta positiva de produção: "))
manha = int(input("Produção da manhã: "))
tarde = int(input("Produção da tarde: "))
noite = int(input("Produção da noite: "))

producao_total = manha + tarde + noite
diferença = meta - producao_total
percentual = producao_total / meta * 100

print(f"Produção total: {producao_total}")
print(f"Diferença para a meta: {diferença}")
print(f"Percentual de atingimento: {percentual}")