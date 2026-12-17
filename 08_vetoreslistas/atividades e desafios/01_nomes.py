nomes = []

# Receba e valide cinco nomes
for i in range(5):
    while True:
        nome = input(f"Digite o nome do {i + 1}º convidado: ").strip()

        if nome != "" and nome.isalpha():
            nomes.append(nome)
            break
        else:
            print("Nome inválido! Digite apenas letras.")

# Apresente a listagem numerada
print("\n===== LISTA DE CONVIDADOS =====")

for i, nome in enumerate(nomes, start=1):
    print(f"{i}. {nome}")

# Exiba a quantidade de convidados
print(f"\nQuantidade de convidados: {len(nomes)}")
