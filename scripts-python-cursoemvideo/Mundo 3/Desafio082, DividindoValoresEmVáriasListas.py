from color import tint

answer = 'S'
lista = []
pares = []
impares = []

while not answer in 'NãoNaoNonãonaono':
    val = int(input(f'{tint["branco"]}Insira um valor: '))
    lista.append(val)
    if val % 2 == 0:
        pares.append(val)
    else:
        impares.append(val)
    answer = str(input(f'{tint["branco"]}Deseja continuar? [S/N] '))

print('')
print(f'{tint["cinza"]}A lista completa é {tint["roxo"]}{lista}')
print(f'{tint["cinza"]}A lista de pares é {tint["verde"]}{pares}')
print(f'{tint["cinza"]}A lista de ímpares é {tint["vermelho"]}{impares}')