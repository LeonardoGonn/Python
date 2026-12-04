from color import tint

lista = []
maxkey = minkey = []

for rep in range(1, 5+1):
    lista.append(int(input(f'{tint["branco"]}Insira o {rep}°/5 valor: ')))

print('')
print(f'Os valores digitados foram {lista}')
print(f'{tint['cinza']}o maior valor inserido foi {tint["verde"]}{max(lista)}{tint["cinza"]} e sua respectiva posição foi {tint["verde"]}', end='')

for key, value in enumerate(lista):
    if value == max(lista): print(key, end='...')

print(f'\n{tint["cinza"]}o menor valor inserido foi {tint["verde"]}{min(lista)}{tint["cinza"]} e sua respectiva posição foi {tint["verde"]}', end='')

for key,value in enumerate(lista):
    if value == min(lista): print(key, end='...')