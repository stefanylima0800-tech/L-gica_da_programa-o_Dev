# UTILIZAREMOS MAIS DE UM ARGUMENTO
print("A SOMA DE 2 + 2 =", 2 + 2) #A soma de 2 + 2 = 4
print("SALDO INICIAL:",2500,"VALORSAQUE:",250,"SALDO ATUAL:",2500-250)
 #SALDO INICIAL: 2500 valorsaque: 500 saldo final: 2000
 #USANDO FORMAT PARA CASAS DECIMAIS
print("SALDO INICIAL: R$ {:.2f}".format(2500))
print("VALOR DO SAQUE: R$ {:.2f}".format(250))
print("SALDO ATUAL: R$ {:.2f}".format(2500 - 250))
#FORMAT(250,".2f") = 250.00
print("#"*40)
print("sem casas decimais:",(200))
print("com 2 casas decimais:", format(200,".2f"))
print("com 3 casas decimais:", format(300, ".3f"))
print("com 4 casas decimais:", format(300, ".4f"))
#QUEBRA DE LINHA use \n
print("hoje\nnao\né\num\nbom\ndia")      

