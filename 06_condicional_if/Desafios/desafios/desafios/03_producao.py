meta = int(input("Meta: "))
producao = int(input("Produção: "))

if meta <= 0 or producao < 0:
    print("Valores inválidos.")

else:
    percentual = (producao / meta) * 100

    if producao < meta:
        classificacao = "Abaixo da meta"
    elif producao == meta:
        classificacao = "Meta atingida"
    else:
        classificacao = "Acima da meta"

    print(f"Percentual de atingimento: {percentual:.2f}%")
    print(f"Classificação: {classificacao}")