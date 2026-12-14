saldo = float(input("Saldo: "))
conta = float(input("Conta: "))

# Valide os valores.
if saldo < 0 or conta <= 0:
    print("Valores inválidos.")

else:
    # Verifique se existe saldo suficiente.
    if saldo >= conta:

        # Realize o pagamento somente se autorizado.
        saldo = saldo - conta
        print("Pagamento autorizado.")

    else:
        print("Pagamento rejeitado.")

    # Apresente o saldo após a tentativa de pagamento.
    print(f"Saldo atual: R$ {saldo:.2f}")