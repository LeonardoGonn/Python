# Imports
from color import tint
from time import sleep as wait
from random import randint
from operator import itemgetter

# Variables
players = dict()

# Roll
for rep in range(1,4+1):
    players[f"jogador{rep}"] = randint(1,6)

# Output & Ranking
print(f'{tint["cinza"]}Valores sorteados:')
for key, value in players.items():
    print(f'{tint["roxo"]}{key} {tint["cinza"]}tirou {tint["branco"]}{value} {tint["cinza"]}no dado.')
    wait(1)

print()
print(tint["cinza"], '-='*30)
print()

ranking = sorted(players.items(), key=itemgetter(1), reverse=True)

print(tint["roxo"], ' == RANKING DOS JOGADORES ==')
for index, value in enumerate(ranking):
    print(f'{tint["amarelo"]}{index+1}° lugar: {tint["branco"]}{value[0]} {tint["roxo"]}com {tint["branco"]}{value[1]}.')
    wait(1)
