frase = "Era uma vez uma rã ranzinza e o sapo"
pesquisa = input("Digite uma pesquisa: ")
res1 = frase.find(pesquisa)
res2 = pesquisa in frase
print(f"Frase: {frase}")
print(f"Encontrou ({pesquisa}) na frase?: {res1}")
print(f"Encontrou ({pesquisa}) na frase?: {res2}")