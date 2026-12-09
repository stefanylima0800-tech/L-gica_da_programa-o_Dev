# Solicite a distância percorrida.
# Solicite os litros consumidos.
# Calcule o consumo médio.
# Exiba o resultado.

distancia = float(input("Digite a distância percorrida (em km): "))
litros_consumidos = float(input("Digite a quantidade de litros consumidos: "))
consumo_medio = distancia / litros_consumidos
print(f"O consumo médio é: {consumo_medio:.2f} km/l")
