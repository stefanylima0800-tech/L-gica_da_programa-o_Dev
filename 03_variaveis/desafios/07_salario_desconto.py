# Solicite o salário.
# Solicite o valor do desconto.
# Calcule o salário final.
# Exiba o resultado.

salario = float(input("Digite o salário: "))
desconto = float(input("Digite o valor do desconto: "))
salario_final = salario - desconto
print(f"O salário final é: R$ {salario_final:.2f}")