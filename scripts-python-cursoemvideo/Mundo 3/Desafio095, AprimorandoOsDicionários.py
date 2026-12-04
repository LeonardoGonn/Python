# Imports
from color import tint

# Variables
player = dict()
goals = list()
answer = 'S'
players = list()
matchs = 999
who = 998

while True:
    #Inputs
    player['Nome'] = str(input(f'{tint["branco"]}Nome do Jogador: '))
    #Matchs
    matchs = int(input(f'Quantas partidas {player['Nome']} jogou? '))
    for rep in range(1, matchs+1):
        goal = int(input(f'   Quantos gols na partida {rep}? '))
        goals.append(goal)
    player['Gols'] =  goals[:]
    player['Total'] = sum(goals)
    #Append
    players.append(player.copy())
    #Continue
    answer = str(input(f'{tint["branco"]}Deseja continuar? [S/N]'))
    if answer in "NnNãoNaoNo":
        break
    player.clear()
    goals.clear()

# Output
#Players Chart
print()
print(tint["cinza"]+ '-='*30+ tint['roxo'])
print(f'{"cod":<3} {"nome":<15} {"gols":<15} {"total":<5}')
print(tint["cinza"]+ '-'*45)
for index, person in enumerate(players):
    print(f'{tint["roxo"]}{index:<3} {person["Nome"]:<15} {str(person["Gols"]):<16} {person["Total"]}')
print(tint["cinza"]+ '-'*45)
#Consult
while True:
    #Input
    who = int(input(f'{tint["branco"]}Insira o código/índice do jogador que deseja consultar/ver os dados. (999 para encerrar)'))
    #Break
    if who == 999:
        break
    elif who < len(players):
        #Output
        print(f'{tint["roxo"]}{"--":^4}LEVANTAMENTO DO JOGADOR {players[who]["Nome"]}:')
        for index, gol in enumerate(players[who]["Gols"]):
            print(f'{" "*6}No jogo {index+1} fez {gol} gols.')
        print(tint["cinza"]+ "-"*45)
    else:
        print(f'{tint["vermelho"]} ERRO! Não existe jogador com o código/index {who}! Tente novamente.')

print(tint["azul"], "-- PROGRAME ENCERRRADO, VOLTE SEMPRE! --")