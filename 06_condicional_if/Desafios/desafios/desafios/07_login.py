usuario = input("Usuário: ").strip().lower()
senha = input("Senha fictícia: ")

# Verifique as credenciais administrativas.
if usuario == "admin" and senha == "1234":
    acesso = "Acesso administrativo"

# Verifique as credenciais do aluno.
elif usuario == "aluno" and senha == "5678":
    acesso = "Acesso de aluno"

# Trate os demais casos.
else:
    acesso = "Acesso negado"

# Apresente o nível de acesso.
print(acesso)