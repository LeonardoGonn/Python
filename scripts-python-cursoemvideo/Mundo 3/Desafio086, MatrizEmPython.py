from color import tint

matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

for lin in range(0, 3):
    for col in range(0,3):
        matriz[lin][col] = int(input(f'{tint["branco"]}Digite um valor para [{lin}, {col}]: '))
print()
print(tint["amarelo"]+ '=-='*20)
print(tint["roxo"])
for lin in range(0, 3):
    for col in range(0, 3):
        print(f'{tint["azul"]}[{matriz[lin][col]:^5}]', end='')
    print('')


'''
elem = list()
matriz = list()
lin = col = 0

for n in range(1, 9+1):
    elem.append(int(input(f'{tint["branco"]}Digite um valor para [{lin}, {col}]')))
    if n%3 == 0:
        lin += 1
        col = 0
    else:
        col += 1
    matriz.append(elem[:])
    elem.clear()

print()
print(tint["amarelo"]+ '=-='*20)
print(tint['roxo'])

for rep, el in enumerate(matriz):
    rep += 1
    if rep%3 == 0:
        print(f'[{str(matriz[rep-1][0]):^5}]')
    else:
        print(f'[{str(matriz[rep-1][0]):^5}]', end='')
'''