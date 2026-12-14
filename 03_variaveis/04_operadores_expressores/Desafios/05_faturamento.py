anterior = float(input("Faturamento anterior positivo: "))
atual = float(input("Faturamento atual: "))

diferença = atual - anterior 
variacao = diferença / anterior 

print(f"Diferença: {diferença:.2%}")
print(f"variacao: {variacao:.2%}")