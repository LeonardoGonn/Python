# Imports
from color import tint

# Estética
frase = 'Seja bem-vindo a Super Progressão Aritmética V3.0!'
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
nrep = 30
ctermo = 0

# Main Loop
while not nrep == 0:
    # 1° Loop
    while not repeat == nrep:
        print(tint['amarelo'], pt, tint['roxo'], ' → ', end="")
        pt += rz
        repeat += 1
        ctermo += 1

    # Fim do 1° Loop
    print(tint['vermelho'], 'PAUSE\n')

    # Reset do Contador Repeat
    repeat = 0

    # Verificação se deseja ou não continuar
    frep = 'Quantos termos a mais deseja mostrar? (0 para parar)'
    nrep = int(input(f"{tint["branco']}{frep:^300}'))

# Apresentação de Quantia de Termos
#Nessa organização, você primeiro centraliza o texto, e depois substitui o texto normal para o colorido, pois o python já vai ter centralizado e o texto que vai colorir o código não irá mais ocupar o espaço no centralizamento da frase
print(tint['azul'])
fend = f'Progressão Finalizada com um total de {ctermo}termos mostrados.'
fend = f'{fend:^300}'
fend = fend.replace(str(ctermo), f"{tint["branco']}{ctermo} {tint['azul']}')
print(fend)


# Finalização/Estética
print('')
print(tint['roxo']+ '-=-'*100)

