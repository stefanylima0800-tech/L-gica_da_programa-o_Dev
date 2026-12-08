nome = "Stefany Lima"
idade = 21
naturalidade = "fortaleza"
estado = "Ceará"
salario = 1500.00
status = "ativo"
linha = "="*40

print(linha)
print(f"Nome: {nome}: {type(nome)}")
print(f"Idade: {idade}: {type(idade)}")
print(f"Naturalidade: {naturalidade}: {type(naturalidade)}")
print(f"Estado: {estado}: {type(estado)}")
print(f"Salário: {salario}: {type(salario)}")
print(f"Status: {status}: {type(status)}")
print(linha)

if idade >= 18:
    print("Você é maior de idade")
else:
    print("Você é menor de idade")

print(linha)
