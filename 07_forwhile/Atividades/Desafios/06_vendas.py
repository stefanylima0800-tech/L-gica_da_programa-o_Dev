faturamento = 0
vendas = 0


while True:

  
    valor = float(input("Valor da venda: R$ "))

   
    if valor == 0:
        break

    if valor < 0:
        print("Valor inválido! Venda ignorada.")
        continue

    
    faturamento += valor

    
    vendas += 1


print("\n--- RELATÓRIO FINAL ---")
print(f"Faturamento total: R$ {faturamento:.2f}")
print(f"Quantidade de vendas: {vendas}")