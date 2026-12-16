tentativas = 0
while tentativas < 3:
    senha = input("Senha fictícia: ")
    tentativas += 1
    if senha == "1234":
        print("Acesso autorizado")
        break
    print("Senha incorreta")
else:
    print("Limite de tentativas atingido")
