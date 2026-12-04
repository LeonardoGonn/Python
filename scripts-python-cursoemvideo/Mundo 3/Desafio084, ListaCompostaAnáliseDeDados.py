from color import tint

answer = 'S'
pessoas = list()
dados = list()
maior = menor = 0

while not answer in 'NãoNaonãonaoNonoNn':
    dados.append(str(input(tint["branco"]+ 'Nome: ')))
    dados.append(float(input('Peso: ')))

    print()

    answer =  str(input('Deseja continuar? [S/N] ')).capitalize()
    if len(pessoas) == 0:
        maior = menor = dados[1]
    elif dados[1] > maior:
        maior = dados[1]

    elif dados[1] < menor:
        menor = dados[1]

    print()

    pessoas.append(dados[:])

    dados.clear()

print(tint["amarelo"]+ '=-='*25)

print()

print(f'{tint["cinza"]}Ao todo, você cadastrou {tint["azul"]}{len(pessoas)} {tint["cinza"]}pessoas.')
print(f'O maior peso foi de {tint["azul"]}{maior:.1f}Kg{tint["cinza"]}. Peso de {tint["azul"]}', end='')
for pessoa in pessoas:
    if pessoa[1] == maior:
        print(f'[{pessoa[0]}] ', end='')

print()

print(f'{tint["cinza"]}O menor peso foi de {tint["azul"]}{menor:.1f}Kg{tint["cinza"]}. Peso de {tint["azul"]}', end='')
for pessoa in pessoas:
    if pessoa[1] == menor:
        print(f'[{pessoa[0]}] ', end='')