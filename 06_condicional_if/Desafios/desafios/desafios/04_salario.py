vendas = float(input("Vendas: "))

SALARIO_FIXO = 1600

# Valide o valor das vendas.
if vendas < 0:
    print("Valor das vendas inválido.")

else:
    # Determine a taxa de comissão.
    if vendas <= 10000:
        taxa = 0.05
    elif vendas <= 20000:
        taxa = 0.10
    else:
        taxa = 0.15

    # Calcule o valor da comissão.
    comissao = vendas * taxa

    # Calcule a remuneração total.
    remuneracao = SALARIO_FIXO + comissao

    # Apresente o relatório.
    print(f"Salário fixo: R$ {SALARIO_FIXO:.2f}")
    print(f"Vendas: R$ {vendas:.2f}")
    print(f"Taxa de comissão: {taxa * 100:.2f}%")
    print(f"Comissão: R$ {comissao:.2f}")
    print(f"Remuneração total: R$ {remuneracao:.2f}")