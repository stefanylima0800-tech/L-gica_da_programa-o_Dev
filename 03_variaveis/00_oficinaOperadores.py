linha ="="*40
cabeçario = linha + "\n" + "CONTROLE DE ESTOQUE" + "\n"
produto = "Computador i8 18gb Ram, SSD 1TB, placa de vídeo RTX 4090"
valor = 4500.00
Quantidade = 3

exibir = cabeçario + produto
valortotal = valor * Quantidade

print(exibir)
print(f"Value: R${valor:.2f}")
print(f"Quantidade: {Quantidade}")
print(f"Valor Total: R${valortotal:.2f}")
print(linha)