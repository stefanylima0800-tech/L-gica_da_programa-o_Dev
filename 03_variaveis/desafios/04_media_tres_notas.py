# Solicite o nome do aluno.
# Solicite três notas.
# Calcule a média.
# Exiba o boletim.
 
nome = input("Digite o nome do aluno: ")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
media = (nota1 + nota2 + nota3) / 3

print(f"\nBOLETIM DE {nome.upper()}")
print(f"Primeira nota: {nota1}")
print(f"Segunda nota: {nota2}")
print(f"Terceira nota: {nota3}")
print(f"Média: {media:.2f}")
