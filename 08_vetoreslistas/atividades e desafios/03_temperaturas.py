temperaturas = []

# Receba as sete temperaturas
for i in range(7):
    temperatura = float(input(f"Digite a {i + 1}ª temperatura: "))
    temperaturas.append(temperatura)

# Calcule a média
media = sum(temperaturas) / len(temperaturas)

# Identifique a maior e a menor temperatura
maior = max(temperaturas)
menor = min(temperaturas)

# Conte os valores acima da média
acima_media = 0

for temperatura in temperaturas:
    if temperatura > media:
        acima_media += 1

# Apresente os indicadores
print("\n===== INDICADORES =====")
print(f"Temperaturas: {temperaturas}")
print(f"Média: {media:.2f}°C")
print(f"Maior temperatura: {maior}°C")
print(f"Menor temperatura: {menor}°C")
print(f"Temperaturas acima da média: {acima_media}")