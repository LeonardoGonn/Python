# Imports
from color import tint

# Estética
frase = '$$ LOJA SUPER BARATÃO $$'
frase1 = 'Carrinho de Compras:'
print(tint['verde']+ '-'*50)
print(tint['amarelo']+ f'{frase:^50}')
print(tint['verde']+ '-'*50)
print(tint['amarelo']+ f'{frase1:^50}')
print()

# Acumuladores
cheapname = ''
rs = cont = contmil = cheap = 0
prices = []
names = []

# Loop
while True:
    # Contador
    cont += 1

    # Estética
    frase2 = f'{cont}° Produto:'
    print(tint['amarelo']+ f'{frase2:^50}')

    # Inputs
    name = str(input(f'\n{tint['branco']}Nome do Produto: '))
    rs = float(input('Preço: R$ '))
    prox = str(input(f'Deseja adicionar algo a mais em seu carrinho? [S/N] '))

    # Debug
    name = name.strip().title()
    prox = prox.replace(' ', '').title()

    if prox in ('Sim', 'Si', 'Y', 'Yes'):
        prox = 'S'
    elif prox in ('Não', 'Nao', 'Nop', 'No'):
        prox = 'N'

    if prox not in ('S', 'N'):
        print(f'{tint['vermelho']}A Opção de [S/N] se deseja continuar não é válida, Produto não contabilizado, por favor, tente novamente')
        prox = 'S'
        cont -= 1

    else:
        # Insert na Lista
        prices.append(rs)
        names.append(name)

        # Contador de Produtos 1k+
        if rs > 1000:
            contmil += 1
        # Verify Produto mais Barato
        if cont == 1 or rs < cheap:
            cheapname = name
            cheap = rs

    # Break
    if prox == 'N':
        print(tint['verde'])
        break
    else:
        #Estética
        print()
        print(tint['verde']+ '-'*50)


# Output
frase2 = ' Carrinho de Compras Finalizado '
frase2 = f'{frase2:-^50}'
frase2 = frase2.replace('Carrinho de Compras Finalizado ', f'{tint['amarelo']} Carrinho de Compras Finalizado {tint['verde']}')
print(frase2)

frase3 = f'Produtos Contabilizados: {cont}'
print(f'{tint['amarelo']}{frase3:^50}')
print()

#Convertendo Listas em Strings
nprices = ', '.join(f'R$ {price:.2f}' for price in prices)
joinnames = ', '.join(names)

# Continuação Output
print(f'{tint['verde']}Os produtos de seu carrinho foram {tint['amarelo']}{joinnames}{tint['verde']}. Custando respectivamente: {tint['amarelo']}{nprices}')
print(f'{tint['verde']}Seu carrinho de compras está custando um total de {tint['amarelo']}R$ {sum(prices):.2f}')
print(f'{tint['verde']}Seu carrinho de compras possui {tint['amarelo']}{contmil} {tint['verde']}produtos custando mais que R$ 1000.00')
print(f'O Produto mais barato foi {tint['amarelo']}{cheapname}{tint['verde']}, custando {tint['amarelo']}R$ {cheap:.2f}')
