usuario = input("Usuário: ").strip().lower()
senha = input("Senha fictícia: ")
ativo = input("Ativo (s/n): ").strip().lower()

if usuario == "admin" and senha == "1234":

    if ativo == "s":
        print("Acesso autorizado")
    else:
        print("Acesso bloqueado")

else:
    print("Credenciais inválidas")
