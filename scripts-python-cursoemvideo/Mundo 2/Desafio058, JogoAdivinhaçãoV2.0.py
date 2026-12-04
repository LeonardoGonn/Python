from color import tint
from random import randint
from time import sleep

# Sorteio
randomnumber = randint(0, 10)

# Estética
frase = 'JOGO DA ADIVINHAÇÃO V2.0'
print(tint['roxo']+ '=-='*50)
print(tint['amarelo']+ f'{frase:^150}')
print(tint['roxo']+ '=-='*50)
print('')

print(f"{tint["azul']}Computador:{tint['branco']} Vou pensar em um número de 0 a 10, tente adivinhar qual número estou pensando!')
print(f"{tint["branco']}Pensando...')
sleep(3)
print(f"{tint["azul']}Computador:{tint['branco']} Pronto, pensei! agora tente adivinhar qual é!')

# Input Primário
playernumber = int(input(f"{tint["roxo']}Você:{tint['branco']} Eu escolho o número: (Insira um número de 0 a 10) '))

# Verificação se o número é válido
while not 0 <= playernumber <= 10:
    playernumber = int(input(f"{tint["amarelo']}Número inserido não é válido, por favor, insira novamente um número entre 0 e 10: '))

# Dica?
querdica = str(input(f"{tint["azulclaro']}Irá querer dica? ("y" para sim/"n" para não)')).strip().lower()

while querdica not in 'yn':
    querdica = str(input(f"{tint["vermelho']}"{querdica}" não é uma opção válida, por favor, insira "y" ou "n":'))

# Acumuladores
t = 0
dica = ''

# Repetição Condicional
while playernumber != randomnumber:
    t += 1

    # Quente ou Frio
    if querdica:
        if randomnumber < playernumber:
            dica = f"{tint["azulclaro']}Dica: {tint['branco']}O Número escolhido pelo computador é {tint['vermelho']}menor{tint['branco']} que o escolhido por você.'
        elif randomnumber > playernumber:
            dica = f"{tint["azulclaro']}Dica: {tint['branco']}O Número escolhido pelo computador é {tint['verde']}maior{tint['branco']} que o escolhido por você.'
        print(dica)

    playernumber = int(input(f"{tint["vermelho']}(Tentativas: {t}) Você errou, por favor, tente novamente: '))


    # Validação se o número inserido na tentativa é válido
    while not 0 <= playernumber <= 10:
        playernumber = int(input(f"{tint["amarelo']}Número inserido não é válido, por favor, insira novamente um número entre 0 e 10: '))

print(f"{tint["azul']}Computador: {tint['branco']}Parabéns! O Número que eu estava pensando era realmente o {randomnumber}! Você levou {t} tentativas para descobrir!')

# Estética
print(tint['roxo']+ '=-='*50)
