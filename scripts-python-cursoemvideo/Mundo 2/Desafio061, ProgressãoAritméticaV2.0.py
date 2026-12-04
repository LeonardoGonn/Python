# Imports
from color import tint

# Estética
frase = 'Seja bem-vindo. Este programa irá mostrar os 32 primeiros termos da Progressão Aritmética desejada.'
print(tint['roxo']+ '-=-'*100+ tint['amarelo'])
print(f'{frase:^300}')
print(tint['roxo']+ '-=-'*100+ tint['branco'])

# Inputs
fpt = 'Insira o primeiro termo da PA (Progressão Aritmética):'
pt = int(input(f'{fpt:^300}'))
frz = 'Insira a razão da sua PA (Progressão Aritmética):'
rz = int(input(f'{frz:^300}'))

# Estética
print('')

# Acumuladores
repeat = 0

# Loop
while not repeat == 32:
    print(tint['amarelo'], pt, tint['roxo'], ' → ', end="")
    pt += rz
    repeat += 1

# Finaliza
print(tint['vermelho'], 'Fim\n')
print(tint['roxo']+ '-=-'*100)
