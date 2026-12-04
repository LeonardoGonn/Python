from color import tint
from random import randint

tupla = (randint(1,10), randint(1, 10), randint(1,10), randint(1,10), randint(1,10))

print(f'{tint['branco']}Os valores sorteados foram: {tint['azul']}', end='')
for i in range(0, 5):
    print(tupla[i], end=' ')

print(f'\n{tint['branco']}O maior valor sorteado foi {tint['azul']}{max(tupla)}\n{tint['branco']}O menor valor sorteado foi {tint['azul']}{min(tupla)}')
