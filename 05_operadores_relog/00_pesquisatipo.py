pesquisa = input("Digite a senha:")
res1 = pesquisa.isdigit()
res2 = pesquisa.isalpha()
res3 = pesquisa.isalnum() and not (res1 or res2)
print(f"A senha {pesquisa} digitada.")
print(f"Possue apenas numeros?: {res1}")
print(f"Possue apenas letras?: {res2}")
print(f"Possue letras e numeros?: {res3}")

