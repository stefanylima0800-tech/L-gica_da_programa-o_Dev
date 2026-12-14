largura = float(input("Largura: "))
comprimento = float(input("Comprimento: "))

# Verifique se as dimensões são positivas.
if largura <= 0 or comprimento <= 0:
    print("Dimensões inválidas.")

else:
    # Calcule a área.
    area = largura * comprimento

    # Determine a classificação.
    if area < 100:
        classificacao = "Terreno pequeno"
    elif area <= 300:
        classificacao = "Terreno médio"
    else:
        classificacao = "Terreno grande"

    # Apresente os resultados.
    print(f"Área: {area:.2f} m²")
    print(f"Classificação: {classificacao}")