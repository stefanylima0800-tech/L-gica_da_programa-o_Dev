notas = []

for i in range(4):

    nota = float(input(f"Nota {i+1}: "))

    while not 0 <= nota <= 10:

        nota = float(input("Nota válida: "))

    notas.append(nota)

print(f"Média: {sum(notas)/len(notas):.2f}")

print("Maior:", max(notas))
print("Menor:", min(notas))
