notas = []

# Receba e valide as notas
for i in range(5):
    while True:
        nota = float(input(f"Digite a {i + 1}ª nota: "))

        if 0 <= nota <= 10:
            notas.append(nota)
            break
        else:
            print("Nota inválida! Digite uma nota entre 0 e 10.")

# Ordene em ordem decrescente
notas.sort(reverse=True)

# Conte as notas maiores ou iguais a 7
aprovados = 0

for nota in notas:
    if nota >= 7:
        aprovados += 1

# Apresente o resultado
print("\n===== RESULTADO =====")
print(f"Notas em ordem decrescente: {notas}")
print(f"Quantidade de notas maiores ou iguais a 7: {aprovados}")