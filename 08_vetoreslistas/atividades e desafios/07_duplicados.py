produtos = []

# Crie uma repetição contínua
while True:

    # Receba o nome do produto
    nome = input("\nDigite o nome do produto (ou 'sair' para encerrar): ").strip()

    # Verifique a opção de encerramento
    if nome.lower() == "sair":
        break

    # Valide o nome
    if nome == "" or not nome.isalpha():
        print("Nome inválido! Digite apenas letras.")
        continue

    # Verifique se o produto já existe
    if nome.lower() in [produto.lower() for produto in produtos]:
        print("Esse produto já está cadastrado!")
        continue

    # Cadastre somente produtos válidos
    produtos.append(nome)
    print("Produto cadastrado com sucesso!")

# Apresente a lista final
print("\n===== LISTA FINAL DE PRODUTOS =====")

if len(produtos) > 0:
    for i, produto in enumerate(produtos, start=1):
        print(f"{i}. {produto}")
else:
    print("Nenhum produto foi cadastrado.")

print(f"\nTotal de produtos cadastrados: {len(produtos)}")