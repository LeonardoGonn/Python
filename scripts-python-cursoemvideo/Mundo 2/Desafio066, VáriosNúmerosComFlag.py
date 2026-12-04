# Imports
from color import tint

# Acumuladores
n = res = cont = 0

# Loop
while True:
    n = int(input(f"{tint["branco']}Digite um número para somar (999 para parar): '))

    if n == 999:
        break

    res += n
    cont += 1

print(f"{tint["azul']}Você digitou {tint['branco']}{cont} {tint['azul']}números, que somados resultam em {tint['branco']}{res}{tint['azul']}.')
