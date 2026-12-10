RESERVA = 10

largura = float(input("Largura: "))
comprimento = float(input("Comprimento: "))
preco_m2 = float(input("Preço por metro quadrado: "))

area_sala = largura * comprimento
area_reserva = area_sala * RESERVA / 100
area_total = area_sala + area_reserva
custo_total = area_total * preco_m2

print(f"Area da sala: {area_sala:.2f}")
print(f"Area total com reserva: {area_reserva:.2f}")
print(f"Area total de material: {area_total:.2f}")
print(f"Custo total da construção: R$ {custo_total:.2f}")
