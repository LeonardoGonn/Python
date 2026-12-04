from random import randint as escolha
from time import sleep as wait
from color import tint
from sys import exit as stop

thinknumber = escolha(0, 5)

print(tint['amarelo']+'-=-' * 20)

print(tint['roxo']+ 'Vou pensar em um número entre 0 e 5. tente adivinhar qual é!')
print('Pensando...')

wait(3)

print('Pronto! pensei em um número, agora tente adivinhar!')

print(tint['amarelo']+ '-=-' * 20)

choicenumber = int(input('O Número que você escolheu é:'))

print(tint['branco']+'PROCESSANDO...')
wait(3)

if choicenumber < 0 or choicenumber > 5:
    print(f'{tint["vermelho"]}O número escolhido tem que estar entre 0 e 5.')
    stop()

if choicenumber == thinknumber:
    print(f'{tint["verde"]}Parabens! Realmente era o número {thinknumber} em que eu estava pensando!')
else:
    print(f'{tint["vermelho"]}Você errou! o número que eu estava pensando era {thinknumber}!')
