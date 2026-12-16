tentativas = 0

usuario_correto = "admin"
senha_correta = "1234"

# Crie a condição de repetição.
while tentativas < 3:

    # Solicite usuário e senha.
    usuario = input("Digite o usuário: ")
    senha = input("Digite a senha: ")

    # Atualize o contador.
    tentativas += 1

    # Verifique as credenciais.
    if usuario == usuario_correto and senha == senha_correta:
        print("Acesso autorizado!")

        # Encerre quando o acesso for autorizado.
        break
    else:
        print("Usuário ou senha incorretos!")

# Informe quantas tentativas foram utilizadas.
print(f"Total de tentativas utilizadas: {tentativas}")

# Informe quando as tentativas terminarem.
if tentativas == 3 and (usuario != usuario_correto or senha != senha_correta):
    print("Limite de tentativas atingido. Acesso bloqueado!")