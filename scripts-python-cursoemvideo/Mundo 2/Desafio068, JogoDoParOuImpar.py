# Imports
from color import tint
from random import randint
from time import sleep as wait

# Estética
frase = 'Game: Par ou Ímpar!'
print(tint['roxo'], '=-='*30, tint['amarelo'])
print(f'{frase:^90}', tint['roxo'])
print(tint['roxo'], '=-='*30)

# Acumuladores
val = bot = count = 0
PI = outpi = ''
win = True

# Loop
while True:
    #ResetWin
    win = False

    #InputsVerify
    while True:
        #Inputs
        PI = str(input(tint['branco']+ 'Par ou Ìmpar? [P/I] '))
        val = int(input('Insira o valor que irá jogar (0-20): '))

        #AntiBug
        PI.split()
        ''.join(PI).title()

        if PI == 'Ímpar' or PI == 'Impar':
            PI = 'I'
        elif PI == 'Par':
            PI = 'P'

        #Break
        if PI in 'PI' and 0 <= val <= 20:
            break

        print(f"{tint["vermelho']}Uma das opções inseridas, seja de número ou de Par ou Ímpar não foi válida, por favor, tente novamente.')

    #Máquina
    bot = randint(0, 20)

    #Win
        #Player Escolheu Ímpar
    if PI == 'I':
        if (val + bot) % 2 == 1:
            win = True
            outpi = 'Ímpar'
            count += 1
        else:
            outpi = 'Par'
        #Player Escolheu Par
    elif PI == 'P':
        if (val + bot) % 2 == 0:
            win = True
            outpi = 'Par'
            count += 1
        else:
            outpi = 'Ímpar'

    #Estética
    print(tint['roxo'], '-'*60)
    print(f"{tint["azul']}A Máquina lançou {tint['branco']}{bot} {tint['azul']}e você {tint['branco']}{val}{tint['azul']}, somando {tint['branco']}{val+bot}{tint['azul']}, que é um número {tint['branco']}{outpi}{tint['azul']}!')
    print(tint['roxo'], '-'*60)

    #Break
    if not win:
        break

    #Estética
    print(f"{tint["amarelo']}Parabens, você ganhou!')
    print(f'Vamos jogar novamente! Iniciando outra rodada...')
    print(tint['roxo'], '-'*60)
    wait(2)

# Perdeu
print(f"{tint["vermelho']}VOCÊ PERDEU!')
print(f"GAME OVER! Você venceu {tint["branco']}{count}{tint['vermelho']} vezes.')
