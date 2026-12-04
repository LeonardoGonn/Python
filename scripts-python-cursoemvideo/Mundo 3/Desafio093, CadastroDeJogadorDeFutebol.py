# Imports
from color import tint

# Variables
player = dict()
goals = list()

# Inputs
player['Nome'] = str(input(f'{tint["branco"]}Nome do Jogador: '))
#Partidas
matchs = int(input(f'Quantas partidas {player['Nome']} jogou? '))
for rep in range(1, matchs+1):
    goal = int(input(f'   Quantos gols na partida {rep}? '))
    goals.append(goal)
player['Gols'] =  goals[:]
player['Total'] = sum(goals)

# Output
print()
print(tint["cinza"]+ '-='*30+ tint['roxo'])
print(f'{str(player):^60}')
print(tint["cinza"]+ '-='*30)
for key, value in player.items():
    print(f'   {tint["roxo"]}{key} {tint["cinza"]}é {tint["roxo"]}{value}')
print(tint["cinza"]+ '-='*30)
print(f'   O jogador {player["Nome"]} jogou {tint["roxo"]}{matchs} partidas{tint["cinza"]}.')
for match, value in enumerate(player["Gols"]):
    print(f'{tint["roxo"]}       => {tint["cinza"]}Na partida {tint["roxo"]}{match}{tint["cinza"]}, fez {tint["roxo"]}{value} {tint["cinza"]}gols.')
print(f'   Totalizando {tint["roxo"]}{player["Total"]} {tint["cinza"]}gols.')