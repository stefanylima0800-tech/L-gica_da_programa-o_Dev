temperatura = float(input("Temperatura: "))

if temperatura < 15:
    classificacao = "Frio"

elif temperatura <= 30:
    classificacao = "Agradável"

else:
    classificacao = "Quente"

print("Classificação:", classificacao)