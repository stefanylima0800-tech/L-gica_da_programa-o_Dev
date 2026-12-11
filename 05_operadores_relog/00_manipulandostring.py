string = "Stefany Lima"
contar = len(string) #len contar caracteres 
posicaoini = string[0]
posicaofin = string[-1]
partestring = string[0:3]
maiuscula = string.upper()
minuscula = string.lower()
busca = input("Pesquisar na string por: ")
resultado = busca in string 
print(f"A string: {string} possue {contar} letras")
print(f"A letra inicial: {posicaoini}")
print(f"A ultima letra: {posicaofin}")
print(f"As tres primeiros letras: {partestring}")
print(f"A busca por {busca} é: {resultado}")