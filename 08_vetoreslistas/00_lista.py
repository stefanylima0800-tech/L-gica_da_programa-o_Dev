# nome "Paula lins"
# Cadastro de pessoas
nome = [
    "Paula Lins",
    "João Paulo",
    "Carlos Eduardo"
]

idade = [46, 29, 55]

profissao = [
    "Nutricionista",
    "Analista de dados",
    "Instrutor"
]

linha = "*" * 60
contador = 0

while True:
    entrada = input(
        "Digite uma posição (-3, -2, -1, 0, 1, 2) ou T para sair: "
    ).strip().upper()

    # Opção para encerrar
    if entrada == "T":
        print("Programa encerrado!")
        break

    # Verifica se foi digitado um número
    if not entrada.lstrip("-").isdigit():
        print("Opção inválida! Digite um número ou T.")
        continue

    posicao = int(entrada)

    # Validação das posições
    if posicao not in range(-3, 3):
        print("Posição inválida! Escolha entre -3 e 2.")
        continue

    print(f"\nNome: {nome[posicao]}")
    print(f"Idade: {idade[posicao]}")
    print(f"Profissão: {profissao[posicao]}")
    print(linha)

    contador += 1

    if contador == 3:
        print("As três consultas foram realizadas!")
        break


