# Solicite o nome de dois produtos.
# Solicite o preço de cada um.
# Some os valores.
# Exiba o total.

produto1 = input("Digite o nome do primeiro produto: ")
preco1 = float(input("Digite o preço do primeiro produto: "))
produto2 = input("Digite o nome do segundo produto: ")
preco2 = float(input("Digite o preço do segundo produto: "))
total = preco1 + preco2
print(f"O total da compra é: R$ {total:.2f}")   
