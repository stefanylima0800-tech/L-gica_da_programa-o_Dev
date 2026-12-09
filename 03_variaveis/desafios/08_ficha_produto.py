# Solicite nome, preço e quantidade do produto.
# Exiba as informações usando f-strings.
# Calcule o valor total do produto (preço * quantidade) e exiba o resultado.

nome = input("Digite o nome do produto: ")
preco = float(input("Digite o preço do produto: "))
quantidade = int(input("Digite a quantidade do produto: "))
valor_total = preco * quantidade

print(f"Produto: {nome}")
print(f"Preço: R$ {preco:.2f}")
print(f"Quantidade: {quantidade}")
print(f"Valor Total: R$ {valor_total:.2f}")
