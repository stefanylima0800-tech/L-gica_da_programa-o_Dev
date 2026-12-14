v1 = float(input("Digite um valor: "))
qtd = int(input("Digite a quantidade: "))
divisao = v1 / qtd

print(f"A divisao entre {v1} e {qtd:.2f} é: ")
print(F"Resultado com 2f: {divisao:.2f}")
print(F"Resultado com round: {round(divisao,2)}")