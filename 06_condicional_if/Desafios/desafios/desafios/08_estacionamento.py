horas = int(input("Horas: "))
mensalista = input("Mensalista (s/n): ").strip().lower()

# Valide as informações.
if horas < 0 or (mensalista != "s" and mensalista != "n"):
    print("Informações inválidas.")

else:
    # Verifique se o cliente é mensalista.
    if mensalista == "s":
        total = 0
    else:
        # Calcule a cobrança normal.
        total = horas * 5

        # Verifique se o valor ultrapassou o limite.
        if total > 50:
            total = 50

    # Apresente o total a pagar.
    print(f"Total a pagar: R$ {total:.2f}")