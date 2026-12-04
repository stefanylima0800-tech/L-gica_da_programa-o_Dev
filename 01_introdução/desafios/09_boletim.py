print("=" * 30)
print("BOLETIM ESCOLAR\n")
print("=" * 30)
print("Nome do aluno: João da Silva")
print("Disciplina 1: Matemática\n Nota: 8.5")
print("Disciplina 2: Português\n Nota: 7.0")
print("Disciplina 3: Ciências\n Nota: 9.5")
print("=" * 30)

Total_de_disciplinas = 3
media = (8.5 + 7.0 + 9.5) / Total_de_disciplinas

print(f"Média final: {media:.2f}")
if media >= 7.0:
    print("Status: Aprovado")   
elif media >= 5.0:
    print("Status: Recuperação")
else:
    print("Status: Reprovado")
print("=" * 30)
print("Obrigado por utilizar nosso sistema de boletim escolar!")    