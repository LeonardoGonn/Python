# Import
from color import tint

# Variables
matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
pairsum = 0

# Loop
for lin in range(0, 3):
    for col in range(0, 3):
        matriz[lin][col] = int(input(f'{tint["branco"]}Digite um valor para [{lin}, {col}]: '))

# Aesthetic
print()
print(tint["branco"], '=-'*20)
print()

# Matriz & Analisys
for lin in range(0,3):
    print(tint['azul'])
    for col in range(0,3):
        print(f'[{matriz[lin][col]:^5}]', end='')
        if matriz[lin][col] % 2 == 0:
            pairsum += matriz[lin][col]


# Aesthetic
print()
print()
print(tint["branco"], '=-'*20)
print()

# Analisys
print(f'{tint["branco"]}A soma dos valores pares é {tint["azul"]}{pairsum}')
print(f'{tint["branco"]}A soma dos valores da terceira coluna é {tint["azul"]}{matriz[0][2]+matriz[1][2]+matriz[2][2]}')
print(f'{tint["branco"]}O maior valor da segunda linha é {tint["azul"]}{sorted(matriz[1])[-1]}')
