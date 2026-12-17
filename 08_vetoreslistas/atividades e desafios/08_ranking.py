pontos = []

for i in range(5):
    nota = float(input(f"Digite a {i + 1}ª pontuação: "))
    pontos.append(nota)

ranking = sorted(pontos, reverse=True)

print("\n=== RANKING ===")
for i, nota in enumerate(ranking, start=1):
    print(f"{i}º lugar: {nota}")

print("\nLista original:")
print(pontos)