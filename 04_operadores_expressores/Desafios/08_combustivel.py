distancia = float(input("Distância positiva em km: "))
litros = float(input("Litros consumidos: "))
preco_litro = float(input("Preço por litro: "))

consumo_medio = distancia / litros
custo_total = litros * preco_litro
custo_km = custo_total / distancia

print(f"Consumo medio: {consumo_medio:.2f} Km/L")
print(f"Custo total: {custo_total:.2f}")
print(F"Custo em KM: {custo_km:.2f}")