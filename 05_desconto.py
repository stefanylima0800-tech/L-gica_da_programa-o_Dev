total = float(input("Valor da compra: "))

if total < 0:
    print("Valor inválido")

else:

    if total >= 500:
        taxa = 15

    elif total >= 200:
        taxa = 10

    else:
        taxa = 0

    desconto = total * taxa / 100

    print(f"Desconto: {taxa}%")
    print(f"Total: R$ {total - desconto:.2f}")
