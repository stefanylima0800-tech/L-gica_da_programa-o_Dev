Nomes = [
    "Maria",
    "Paulo",
    "José"
]

Idade = [
    45,
    28,
    18
]

nm = input("Digite o nome: ")
id = int(input("Digite a idade: "))
Nomes.append(nm)
Idade.append(id)
for i in range(len(Nomes)):
    ordem = i + 1
    print(f"Nome: {Nomes[i]}\n Idade: {Idade[i]}")




