total_km = 0
total_litros = 0

viagens = 0

while viagens < 3:

    distancia = float(input("Distância percorrida (km): "))
    litros = float(input("Litros consumidos: "))

    if distancia <= 0 or litros <= 0:
        print("Valores inválidos! Digite novamente.")
        continue

    total_km += distancia
    total_litros += litros

    viagens += 1


consumo = total_km / total_litros


print("\n--- RELATÓRIO DE CONSUMO ---")
print(f"Distância total: {total_km:.2f} km")
print(f"Combustível total: {total_litros:.2f} litros")
print(f"Consumo global: {consumo:.2f} km/L")