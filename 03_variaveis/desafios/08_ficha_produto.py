# Solicite nome, preço e quantidade do produto.
# Exiba as informações usando f-strings.

nome = input("Digite o nome do produto: ")
preco = float(input("Digite o preço do produto: "))
quantidade = int(input("Digite a quantidade do produto: "))

print(f"Produto: {nome}")
print(f"Preço: R$ {preco:.2f}")
print(f"Quantidade: {quantidade}")
