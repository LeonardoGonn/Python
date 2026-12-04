from random import choice as choose
from color import tint

# Acumuladores
pessoas = []

# Variáveis
npessoas = int(input(tint['branco']+ 'Número de pessoas:'))

# Loop
for cont in range(1, npessoas+1):
    pessoa = str(input(f'Insira o nome da {cont}° pessoa:'))
    pessoas.insert(1, pessoa)


escolha = choose(pessoas)

print(f'{tint['roxo']}O Nome da pessoas escolhida é: {tint['amarelo']}{escolha} {tint['roxo']}!')