compras = []

# Cadastre três itens
for i in range(3):
    item = input(f"Digite o {i + 1}º item da compra: ").strip()
    compras.append(item)

# Exiba a lista de compras
print("\n===== LISTA DE COMPRAS =====")
print(compras)

# Solicite o item a remover
remover = input("\nDigite o item que deseja remover: ").strip()

# Verifique se existe
if remover in compras:
    # Realize a exclusão
    compras.remove(remover)
    print(f"\nItem '{remover}' removido com sucesso!")
else:
    print("\nEsse item não está na lista.")

# Exiba a lista atualizada
print("\n===== LISTA ATUALIZADA =====")

for item in compras:
    print(item)