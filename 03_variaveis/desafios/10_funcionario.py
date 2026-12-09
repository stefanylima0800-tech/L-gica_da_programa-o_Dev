# Solicite as informações do funcionário.
# Exiba a ficha organizada.

nome = input("Digite o nome do funcionário: ")
salario = float(input("Digite o salário do funcionário: "))
print(f"Nome: {nome}")
print(f"Salário: R$ {salario:.2f}")
percentual_aumento = float(input("Digite o percentual de aumento (em %): "))
aumento = salario * (percentual_aumento / 100)
print(f"Aumento: R$ {aumento:.2f}")