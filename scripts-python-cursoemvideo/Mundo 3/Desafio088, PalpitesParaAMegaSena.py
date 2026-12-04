# Imports
from color import tint
from random import randint

# Variables
allgames = list()
nums = [0, 0, 0, 0, 0, 0]

# Aesthetic
phrase = 'PALPITES PARA A MEGA SENA'
print(tint["amarelo"]+ '-'*60)
print(tint["verde"]+ f'{phrase:^60}')
print(tint["amarelo"]+ '-'*60)
print()

# Input
games = int(input(f'{tint["branco"]}Quantos jogos/palpites deseja?  '))

# Raffle
print(tint["amarelo"])
phrase2 = f' SORTEANDO {games} JOGOS '
phrase2 = f'{phrase2:-^60}'
phrase2 = phrase2.replace(f' SORTEANDO {games} JOGOS ', f'{tint["verde"]} SORTEANDO {games}{tint["verde"]} JOGOS {tint["amarelo"]}')
print(phrase2)

# Loop
for game in range(1, games+1):
    for num in range(0, 6):
        nums[num] = randint(1, 60)
    allgames.append(nums[:])
    print(f'{tint["cinza"]}Jogo {game}: {tint["azul"]}{allgames[game-1]}{tint["amarelo"]}')

# Good Luck/Ending/Aesthetic
phrase3 = ' < BOA SORTE! > '
phrase3 = f'{phrase3:-^60}'
phrase3 = phrase3.replace(' < BOA SORTE! > ', f'{tint["verde"]} < BOA SORTE! > {tint["amarelo"]}')
print(phrase3)