
numeros = [3, 1, 4, 2]

trocas = 0


for i in range(len(numeros)):

    
    for j in range(len(numeros) - 1):

        
        if numeros[j] > numeros[j + 1]:

            
            numeros[j], numeros[j + 1] = numeros[j + 1], numeros[j]

            
            trocas += 1


print("Lista ordenada:", numeros)
print("Quantidade de trocas:", trocas)