total = float(input("Total: "))
opcao = input("1 - Pix; 2 - Cartão: ")

# Valide o valor da compra.
if total < 0:
    print("Valor da compra inválido.")

else:
    # Identifique a forma de pagamento.
    if opcao == "1":
        # Calcule o desconto correspondente.
        desconto = total * 0.10

        # Calcule o total a pagar.
        total_pagar = total - desconto

        print("Pagamento via Pix.")

    elif opcao == "2":
        # Preserve o valor original para cartão.
        desconto = 0
        total_pagar = total

        print("Pagamento via Cartão.")

    else:
        # Trate opções inválidas.
        print("Opção de pagamento inválida.")

    # Apresente o resultado da operação válida.
    if opcao == "1" or opcao == "2":
        print(f"Valor da compra: R$ {total:.2f}")
        print(f"Desconto: R$ {desconto:.2f}")
        print(f"Total a pagar: R$ {total_pagar:.2f}")