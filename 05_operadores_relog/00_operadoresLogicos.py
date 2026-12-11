v1 = float(input("Valor da venda realizada: "))
v2 = float(input("Valor da venda realizada 2: "))
meta = 1500
rest1 = (v1 >= meta) and (v2 >= meta)
rest2 = (v1 >= meta) or (v2 >= meta)
res3 = not (v1>=meta)
res4 = not (v2>=meta)

print(f"{v1} e {v2} sao >= a {meta}: {rest1}")
print(f"{v1} ou {v2} sao >= a {meta}: {rest2}")
print(f"{v1} nao e >= a {meta}: {res3}")
print(f"{v2} nao e >= a {meta}: {res4}")
print(f"{v1} ou {v2} nao atingiram a meta de {meta}?:")

      
