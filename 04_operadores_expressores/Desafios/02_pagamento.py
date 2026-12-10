DESCONTO_AVISTA = 10
TAXA_PARCELAMENTO = 6

valor = float(input("Valor da compra: ").replace(",", "."))
parcelas = int(input("Número positivo de parcelas: "))

desconto = valor * DESCONTO_AVISTA / 100
valor_avista = valor - desconto
acrescimo = valor * TAXA_PARCELAMENTO / 100
total_parcelado = valor + acrescimo
valor_parcela = total_parcelado / parcelas

print("Opção 1: Pagamento a vista")
print(f"Desconto: R$ {desconto:.2f}".replace(".", ","))
print(f"Valor final: R$ {valor_avista:.2f}".replace(".", ","))

print("Opção 2: Pagamento parcelado")
print(f"Acrescimos: R$ {acrescimo:.2f}".replace(".", ","))
print(f"Total parcelado: R$ {total_parcelado:.2f}".replace(".", ","))
print(f"{parcelas}x de R$ {valor_parcela:.2f}".replace(".", ","))