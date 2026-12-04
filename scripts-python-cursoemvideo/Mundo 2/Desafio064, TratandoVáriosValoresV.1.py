# Imports
from color import tint

# Acumuladores
n = 0
nlist = []

# Loop
while not n == 999:
    #Inputs
    n = int(input(tint['branco']+ 'Digite um número para somar [999 para parar]: '))

    #Condicional
    if not n == 999:
        #Insere n na lista
        nlist.insert(1, n)
    #Aumentando o número de operações feitas

# Soma Tudo
res = sum(nlist)
nums = len(nlist)

# Print
print(f"{tint["roxo']}Você digitou {tint['amarelo']}{nums} {tint['roxo']}números e a soma entre eles é igual a {tint['amarelo']}{res}{tint['roxo']}.')
