from color import tint

# Estética
frase = 'Seja bem-vindo. Este programa irá mostrar os 15 primeiros termos da Progressão Aritmética desejada.'
print(tint['roxo']+ '-=-'*50+ tint['amarelo'])
print(f'{frase:^150}')
print(tint['roxo']+ '-=-'*50+ tint['branco'])

# Inputs
fpt = 'Insira o primeiro termo da progressão aritmética:'
pt = int(input(f'{fpt:^150}'))
frz = 'Insira a razão da progressão aritmética:'
rz = int(input(f'{frz:^150}'))

# Espaço por Estética
print('\n')

# Faz a estrutura de repetição
for c in range(1, 15+1, 1):
    print(tint['amarelo'], pt, tint['roxo'], ' → ', end="")
    pt += rz

# Finaliza
print(tint['vermelho'], 'Fim\n')
print(tint['roxo']+ '-=-'*50)
